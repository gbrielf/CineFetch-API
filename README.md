# 🎬 CineFetch API

Movie data aggregation API Gateway from multiple external sources.

## 🚀 Features

- **Multi-API Integration**: Combines OMDb (movie details) and Watchmode (streaming availability)
- **Flexible Search**: Accepts search by **movie name** or **IMDb ID**
- **Smart Processing**: Parallel for IDs, sequential for names
- **Country-Specific Results**: Streaming availability by country/region
- **Error Handling**: Graceful degradation when services fail
- **CORS Configured**: Ready for React frontend integration

## 📋 Prerequisites

- Python 3.9+
- pip
- API Keys:
  - OMDb API Key
  - Watchmode API Key

## ⚙️ Installation

```bash
# Clone repository
git clone https://github.com/gbrielf/CineFetch-API.git
cd CineFetch-API

# Create virtual environment
python -m venv .venv

# Activate virtual environment (Windows)
.venv\Scripts\activate

# Upgrade pip
python.exe -m pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
cp .env.example .env
# Edit .env with your API keys
```

## 🌐 Usage

```bash
# Start development server
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

### API URLs

- **API**: http://127.0.0.1:8000
- **Documentation**: http://127.0.0.1:8000/docs
- **Redoc**: http://127.0.0.1:8000/redoc

### Endpoints

### Search Movie (Name or IMDb ID)
```http
GET /filmes/{search}?country={country_code}
```

**Parameters:**
- `search` (path): **Movie name** (e.g. "Matrix") or **IMDb ID** (e.g. "tt0133093")  
- `country` (query): Country code (BR, US, UK, etc.) - Default: BR

**Examples:**
```bash
# Search by name (recommended)
curl "http://127.0.0.1:8000/filmes/matrix?country=BR"

# Search by IMDb ID
curl "http://127.0.0.1:8000/filmes/tt0133093?country=BR"
```

## 🧪 Testing

```bash
curl http://127.0.0.1:8000/filmes/matrix?country=BR
```

## 🛠️ Tech Stack

- **FastAPI** - Modern web framework
- **Uvicorn** - ASGI server
- **httpx** - Async HTTP client
- **Pydantic** - Data validation
- **python-dotenv** - Environment variables management

## 📝 License

MIT License

---

# 🎬 CineFetch API (Português)

Gateway de API para agregação de dados de filmes de múltiplas fontes externas.

## 🚀 Recursos

- **Integração Multi-API**: Combina OMDb (detalhes do filme) e Watchmode (disponibilidade em streaming)
- **Busca Flexível**: Aceita busca por **nome do filme** ou **IMDb ID**
- **Processamento Inteligente**: Paralelo para IDs, sequencial para nomes
- **Resultados por País**: Disponibilidade de streaming por país/região
- **Tratamento de Erros**: Degradação elegante quando serviços falham
- **CORS Configurado**: Pronto para integração com frontend React

## 📋 Pré-requisitos

- Python 3.9+
- pip
- Chaves de API:
  - Chave API OMDb
  - Chave API Watchmode

## ⚙️ Instalação

```bash
# Clonar repositório
git clone https://github.com/gbrielf/CineFetch-API.git
cd CineFetch-API

# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente virtual (Windows)
.venv\Scripts\activate

# Atualizar pip
python.exe -m pip install --upgrade pip

# Instalar dependências
pip install -r requirements.txt

# Configurar variáveis de ambiente
cp .env.example .env
# Edite o .env com suas chaves de API
```

## 🌐 Uso

```bash
# Iniciar servidor de desenvolvimento
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

### URLs da API

- **API**: http://127.0.0.1:8000
- **Documentação**: http://127.0.0.1:8000/docs
- **Redoc**: http://127.0.0.1:8000/redoc

### Endpoints

### Buscar Filme (Nome ou IMDb ID)
```http
GET /filmes/{busca}?country={country_code}
```

**Parâmetros:**
- `busca` (path): **Nome do filme** (ex: "Matrix") ou **IMDb ID** (ex: "tt0133093")  
- `country` (query): Código do país (BR, US, UK, etc.) - Padrão: BR

**Exemplos:**
```bash
# Busca por nome (recomendado)
curl "http://127.0.0.1:8000/filmes/matrix?country=BR"

# Busca por IMDb ID
curl "http://127.0.0.1:8000/filmes/tt0133093?country=BR"
```

## 🧪 Teste

```bash
curl http://127.0.0.1:8000/filmes/matrix?country=BR
```

## 🛠️ Stack Tecnológica

- **FastAPI** - Framework web moderno
- **Uvicorn** - Servidor ASGI
- **httpx** - Cliente HTTP assíncrono
- **Pydantic** - Validação de dados
- **python-dotenv** - Gerenciamento de variáveis de ambiente

## 📝 Licença

MIT License