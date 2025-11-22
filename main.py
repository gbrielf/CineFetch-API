import os
import logging
import asyncio
import httpx
import re
from typing import Optional, Dict, List
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

OMDB_API_KEY = os.getenv("OMDB_API_KEY")
WATCHMODE_API_KEY = os.getenv("WM_API_KEY") 

if not OMDB_API_KEY:
    logger.error("ERRO: OMDB_API_KEY não encontrada no .env")
if not WATCHMODE_API_KEY:
    logger.error("ERRO: WM_API_KEY não encontrada no .env")

OMDB_API_URL = "http://www.omdbapi.com/"
WATCHMODE_BASE_URL = "https://api.watchmode.com/v1/title" 

#___________________ Modelos FilmAPI ___________________ 

class StreamingServiceItem(BaseModel):
    service_name: str
    url: str
    type: str  # 'sub' (assinatura), 'rent' (aluguel), 'buy' (compra)
    price: Optional[str] = None
    quality: Optional[str] = None

class StreamingInfo(BaseModel):
    available: bool = False
    services: List[StreamingServiceItem] = []
    error: Optional[str] = None

class MovieResponse(BaseModel):
    id: str
    titulo: str
    ano: str
    poster_url: Optional[str]
    sinopse: Optional[str]
    streaming_disponivel: StreamingInfo
    _links: Dict[str, Dict[str, str]]

#______________________________________________ 

app = FastAPI(title="FilmAPI (Watchmode)", version="5.0.0")

# Configure as origens permitidas
origins = [
    "http://localhost:5173",  # Porta padrão do Vite React
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#______________________________________________ 

@app.get("/filmes/{busca}", response_model=MovieResponse, tags=["Gateway"])
async def get_filme_completo(
    busca: str, 
    country: str = Query("BR", min_length=2, max_length=2, description="Sigla do país")
):
    """
    Aceita ID (tt...) OU Nome do filme (ex: Matrix).
    Se for nome, busca no OMDb primeiro.
    """
    
    # Variáveis para armazenar os resultados finais
    data_omdb = {}
    stream_info = StreamingInfo()
    
    # Verifica se a entrada é um ID (começa com tt e tem números)
    is_id = re.match(r"^tt\d+$", busca)
    imdb_id = None

    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            # --- CENÁRIO 1: É UM ID (Otimizado/Paralelo) ---
            if is_id:
                imdb_id = busca
                logger.info(f"Busca por ID: {imdb_id}")
                
                # Prepara as duas chamadas
                url_wm = f"{WATCHMODE_BASE_URL}/{imdb_id}/sources/"
                params_wm = {"apiKey": WATCHMODE_API_KEY, "regions": country.upper()}
                params_omdb = {"i": imdb_id, "apikey": OMDB_API_KEY}

                # Dispara juntas
                respostas = await asyncio.gather(
                    client.get(OMDB_API_URL, params=params_omdb),
                    client.get(url_wm, params=params_wm),
                    return_exceptions=True
                )
                res_omdb, res_wm = respostas

                # Processa OMDb (que veio do paralelo)
                if isinstance(res_omdb, Exception) or res_omdb.status_code != 200:
                    raise HTTPException(status_code=503, detail="Erro OMDb")
                data_omdb = res_omdb.json()

            # --- CENÁRIO 2: É UM NOME (Sequencial) ---
            else:
                logger.info(f"Busca por NOME: {busca}")
                
                # Passo A: Busca no OMDb pelo título (?t=)
                params_omdb = {"t": busca, "apikey": OMDB_API_KEY}
                res_omdb = await client.get(OMDB_API_URL, params=params_omdb)
                
                if res_omdb.status_code != 200:
                     raise HTTPException(status_code=503, detail="Erro OMDb")
                
                data_omdb = res_omdb.json()
                
                # Verifica se achou o filme
                if data_omdb.get("Response") == "False":
                    raise HTTPException(status_code=404, detail=f"Filme '{busca}' não encontrado.")
                
                # Extrai o ID que descobrimos
                imdb_id = data_omdb.get("imdbID")
                
                # Passo B: Agora que temos o ID, buscamos no Watchmode
                url_wm = f"{WATCHMODE_BASE_URL}/{imdb_id}/sources/"
                params_wm = {"apiKey": WATCHMODE_API_KEY, "regions": country.upper()}
                res_wm = await client.get(url_wm, params=params_wm)

            # --- PROCESSAMENTO COMUM (Watchmode) ---
            # A essa altura, já temos data_omdb preenchido e a resposta do Watchmode (res_wm)
            
            if isinstance(res_wm, Exception):
                stream_info.error = "Erro conexão streaming"
            elif res_wm.status_code == 404:
                stream_info.error = "Não catalogado no streaming"
            elif res_wm.status_code == 200:
                sources = res_wm.json()
                if isinstance(sources, list) and len(sources) > 0:
                    stream_info.available = True
                    seen = set()
                    for src in sources:
                        key = f"{src.get('name')}-{src.get('type')}"
                        if key not in seen:
                            stream_info.services.append(StreamingServiceItem(
                                service_name=src.get("name"),
                                url=src.get("web_url", ""),
                                type=src.get("type"),
                                price=str(src.get("price")) if src.get("price") else None,
                                quality=src.get("format")
                            ))
                            seen.add(key)
                else:
                    stream_info.error = f"Sem streaming em {country.upper()}"

            # Retorno Final
            return MovieResponse(
                id=data_omdb.get("imdbID"),
                titulo=data_omdb.get("Title"),
                ano=data_omdb.get("Year"),
                poster_url=None if data_omdb.get("Poster") == "N/A" else data_omdb.get("Poster"),
                sinopse=None if data_omdb.get("Plot") == "N/A" else data_omdb.get("Plot"),
                streaming_disponivel=stream_info,
                _links={
                    "self": {"href": f"/filmes/{imdb_id}?country={country}", "method": "GET"}
                }
            )

        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Erro Fatal: {e}")
            raise HTTPException(status_code=500, detail="Erro interno")