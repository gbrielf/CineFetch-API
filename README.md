# 🎬 CineGateway API - Movie API Gateway

A comprehensive API Gateway that aggregates movie information from multiple external APIs and provides unified responses to clients.

## 🚀 Overview

This project demonstrates how to build a robust API Gateway using FastAPI that:
- Consumes multiple external APIs (OMDb and Watchmode)
- Aggregates data from different sources
- Provides a unified response format
- Implements HATEOAS principles
- Handles errors gracefully
- Supports parallel API calls for better performance

## 📋 Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [API Endpoints](#api-endpoints)
- [Usage Examples](#usage-examples)
- [Error Handling](#error-handling)
- [Best Practices](#best-practices)
- [Deployment](#deployment)
- [Contributing](#contributing)

## ✨ Features

- **Multi-API Integration**: Combines OMDb (movie details) and Watchmode (streaming availability)
- **Parallel Processing**: Concurrent API calls for optimal performance
- **Country-specific Results**: Streaming availability by country/region
- **HATEOAS Implementation**: Self-describing API with navigation links
- **Comprehensive Error Handling**: Graceful degradation when services fail
- **Input Validation**: IMDb ID format validation and country code validation
- **Structured Responses**: Consistent JSON response format
- **CORS Support**: Cross-origin requests enabled
- **Async/Await**: Non-blocking operations for scalability

## 🏗️ Architecture

```
Client Request → FastAPI Gateway → [OMDb API, Watchmode API] → Aggregated Response
```

### Data Flow:
1. Client sends request with IMDb ID and country code
2. Gateway validates input parameters
3. Parallel requests sent to OMDb and Watchmode APIs
4. Responses are processed and aggregated
5. Unified response returned to client with streaming options

## 📚 Prerequisites

- Python 3.8+
- pip (Python package manager)
- API Keys:
  - [OMDb API Key](http://www.omdbapi.com/apikey.aspx) (Free tier available)
  - [Watchmode API Key](https://api.watchmode.com/) (Free tier available)

## 🛠️ Installation

### Step 1: Clone the Repository
```bash
git clone <your-repository-url>
cd fastapi-gateway
```

### Step 2: Create Virtual Environment
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install fastapi uvicorn httpx python-dotenv pydantic
```

Or using requirements.txt:
```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

### Step 1: Create Environment File
Create a `.env` file in the project root:

```env
# API Keys
OMDB_API_KEY=your_omdb_api_key_here
WM_API_KEY=your_watchmode_api_key_here

# Optional Configuration
DEBUG=true
```

### Step 2: API Key Setup

#### OMDb API Key:
1. Visit [OMDb API](http://www.omdbapi.com/apikey.aspx)
2. Choose free or paid tier
3. Verify your email
4. Copy your API key to `.env`

#### Watchmode API Key:
1. Visit [Watchmode API](https://api.watchmode.com/)
2. Sign up for free account
3. Get your API key from dashboard
4. Copy your API key to `.env`

### Step 3: Verify Configuration
```python
# Test your setup
python -c "
import os
from dotenv import load_dotenv
load_dotenv()
print('OMDb Key:', os.getenv('OMDB_API_KEY')[:10] + '...')
print('Watchmode Key:', os.getenv('WM_API_KEY')[:10] + '...')
"
```

## 🚀 Running the Application

### Development Mode
```bash
# Activate virtual environment
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# Start the server
uvicorn main:app --reload

# Server will start at: http://127.0.0.1:8000
```

### Production Mode
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 📡 API Endpoints

### Get Movie Details with Streaming Info
```http
GET /filmes/{imdb_id}?country={country_code}
```

**Parameters:**
- `imdb_id` (path): IMDb ID (format: tt1234567)
- `country` (query): Country code (BR, US, UK, etc.) - Default: BR

**Example:**
```bash
curl "http://127.0.0.1:8000/filmes/tt0068646?country=BR"
```

**Response:**
```json
{
  "id": "tt0068646",
  "titulo": "The Godfather",
  "ano": "1972",
  "poster_url": "https://m.media-amazon.com/images/...",
  "sinopse": "The aging patriarch of an organized crime dynasty...",
  "streaming_disponivel": {
    "available": true,
    "services": [
      {
        "service_name": "Netflix",
        "url": "https://netflix.com/...",
        "type": "sub",
        "price": null,
        "quality": "HD"
      }
    ],
    "error": null
  },
  "_links": {
    "self": {
      "href": "/filmes/tt0068646?country=BR",
      "method": "GET"
    }
  }
}
```

### API Documentation
- **Swagger UI**: `http://127.0.0.1:8000/docs`
- **ReDoc**: `http://127.0.0.1:8000/redoc`

## 💡 Usage Examples

### Basic Movie Search
```python
import requests

# Get movie with streaming info
response = requests.get("http://127.0.0.1:8000/filmes/tt0111161?country=US")
movie = response.json()

print(f"Title: {movie['titulo']}")
print(f"Year: {movie['ano']}")
print(f"Available on {len(movie['streaming_disponivel']['services'])} platforms")
```

### Error Handling Example
```python
try:
    response = requests.get("http://127.0.0.1:8000/filmes/invalid_id")
    response.raise_for_status()
    data = response.json()
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e.response.status_code}")
    print(f"Details: {e.response.json()['detail']}")
```

## 🛡️ Error Handling

The API implements comprehensive error handling:

### HTTP Status Codes
- `200`: Success
- `400`: Bad Request (invalid IMDb ID format)
- `404`: Movie not found
- `500`: Internal server error
- `503`: External service unavailable

### Error Response Format
```json
{
  "detail": "Error description",
  "status_code": 404
}
```

### Graceful Degradation
- If OMDb fails: Returns 503 error (critical service)
- If Watchmode fails: Returns movie info with streaming error message
- Partial failures are handled gracefully

## 🎯 Best Practices Implemented

### 1. Environment Variables
- API keys stored in `.env` file
- Never commit sensitive data to version control

### 2. Input Validation
```python
if not re.match(r"^tt\d+$", imdb_id):
    raise HTTPException(status_code=400, detail="Invalid IMDb ID format")
```

### 3. Async/Await Pattern
```python
async with httpx.AsyncClient(timeout=10.0) as client:
    tasks = [
        client.get(omdb_url, params=omdb_params),
        client.get(watchmode_url, params=watchmode_params)
    ]
    responses = await asyncio.gather(*tasks, return_exceptions=True)
```

### 4. Structured Logging
```python
logger.info(f"Processing request for {imdb_id} in {country}")
logger.error(f"External API error: {error}")
```

### 5. HATEOAS Implementation
```python
"_links": {
    "self": {"href": f"/filmes/{imdb_id}?country={country}", "method": "GET"}
}
```

## 🔧 Extending the Gateway

### Adding New APIs
1. **Create new models** in the models section
2. **Add API configuration** (URL, headers, keys)
3. **Implement API call** in the main endpoint
4. **Process response** and integrate with existing data
5. **Update response model** if needed

### Example: Adding TMDB API
```python
# 1. Add configuration
TMDB_API_KEY = os.getenv("TMDB_API_KEY")
TMDB_BASE_URL = "https://api.themoviedb.org/3"

# 2. Add to parallel requests
task_tmdb = client.get(f"{TMDB_BASE_URL}/movie/{tmdb_id}", 
                       params={"api_key": TMDB_API_KEY})

# 3. Process response
tmdb_response = await task_tmdb
tmdb_data = tmdb_response.json()
```

## 🚀 Deployment

### Docker Deployment
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Environment Variables for Production
```env
OMDB_API_KEY=production_key
WM_API_KEY=production_key
DEBUG=false
HOST=0.0.0.0
PORT=8000
```

## 📊 Performance Considerations

- **Parallel API Calls**: Reduces response time by ~50%
- **Timeout Configuration**: Prevents hanging requests
- **Connection Pooling**: Reuses HTTP connections
- **Async Operations**: Handles multiple concurrent requests

## 🔍 Testing

### Manual Testing
```bash
# Test valid movie
curl "http://127.0.0.1:8000/filmes/tt0111161?country=US"

# Test invalid ID
curl "http://127.0.0.1:8000/filmes/invalid"

# Test different countries
curl "http://127.0.0.1:8000/filmes/tt0068646?country=BR"
```

### Load Testing with Apache Bench
```bash
ab -n 100 -c 10 "http://127.0.0.1:8000/filmes/tt0111161?country=US"
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-api`)
3. Commit your changes (`git commit -am 'Add new API integration'`)
4. Push to the branch (`git push origin feature/new-api`)
5. Create a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

# 🎬 CineGateway API - Gateway de APIs de Filmes

Um Gateway de APIs abrangente que agrega informações de filmes de múltiplas APIs externas e fornece respostas unificadas para clientes.

## 🚀 Visão Geral

Este projeto demonstra como construir um Gateway de APIs robusto usando FastAPI que:
- Consome múltiplas APIs externas (OMDb e Watchmode)
- Agrega dados de diferentes fontes
- Fornece um formato de resposta unificado
- Implementa princípios HATEOAS
- Trata erros de forma elegante
- Suporta chamadas paralelas de API para melhor performance

## 📋 Índice

- [Funcionalidades](#funcionalidades)
- [Arquitetura](#arquitetura)
- [Pré-requisitos](#pré-requisitos)
- [Instalação](#instalação)
- [Configuração](#configuração)
- [Endpoints da API](#endpoints-da-api)
- [Exemplos de Uso](#exemplos-de-uso)
- [Tratamento de Erros](#tratamento-de-erros)
- [Melhores Práticas](#melhores-práticas)
- [Deploy](#deploy)

## ✨ Funcionalidades

- **Integração Multi-API**: Combina OMDb (detalhes do filme) e Watchmode (disponibilidade streaming)
- **Processamento Paralelo**: Chamadas simultâneas de API para performance otimizada
- **Resultados por País**: Disponibilidade de streaming por país/região
- **Implementação HATEOAS**: API autodescritiva com links de navegação
- **Tratamento Abrangente de Erros**: Degradação elegante quando serviços falham
- **Validação de Entrada**: Validação de formato IMDb ID e código do país
- **Respostas Estruturadas**: Formato consistente de resposta JSON
- **Suporte CORS**: Requisições cross-origin habilitadas
- **Async/Await**: Operações não-bloqueantes para escalabilidade

## 🏗️ Arquitetura

```
Requisição Cliente → Gateway FastAPI → [API OMDb, API Watchmode] → Resposta Agregada
```

### Fluxo de Dados:
1. Cliente envia requisição com ID IMDb e código do país
2. Gateway valida parâmetros de entrada
3. Requisições paralelas enviadas para APIs OMDb e Watchmode
4. Respostas são processadas e agregadas
5. Resposta unificada retornada ao cliente com opções de streaming

## 📚 Pré-requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)
- Chaves de API:
  - [Chave API OMDb](http://www.omdbapi.com/apikey.aspx) (Tier gratuito disponível)
  - [Chave API Watchmode](https://api.watchmode.com/) (Tier gratuito disponível)

## 🛠️ Instalação

### Passo 1: Clonar o Repositório
```bash
git clone <url-do-seu-repositorio>
cd fastapi-gateway
```

### Passo 2: Criar Ambiente Virtual
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

### Passo 3: Instalar Dependências
```bash
pip install fastapi uvicorn httpx python-dotenv pydantic
```

Ou usando requirements.txt:
```bash
pip install -r requirements.txt
```

### Passo 1: Configuração das Chaves de API

#### Chave API OMDb:
1. Visite [OMDb API](http://www.omdbapi.com/apikey.aspx)
2. Escolha tier gratuito ou pago
3. Verifique seu email
4. Copie sua chave de API para `.env`

#### Chave API Watchmode:
1. Visite [Watchmode API](https://api.watchmode.com/)
2. Cadastre-se para conta gratuita
3. Obtenha sua chave de API do dashboard
4. Copie sua chave de API para `.env`

### Passo 2: Verificar Configuração
```python
# Teste sua configuração
python -c "
import os
from dotenv import load_dotenv
load_dotenv()
print('Chave OMDb:', os.getenv('OMDB_API_KEY')[:10] + '...')
print('Chave Watchmode:', os.getenv('WM_API_KEY')[:10] + '...')
"
```

## 🚀 Executando a Aplicação

### Modo Desenvolvimento
```bash
# Ativar ambiente virtual
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# Iniciar o servidor
uvicorn main:app --reload

# Servidor iniciará em: http://127.0.0.1:8000
```

### Modo Produção
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 📡 Endpoints da API

### Obter Detalhes do Filme com Info de Streaming
```http
GET /filmes/{imdb_id}?country={codigo_pais}
```

**Parâmetros:**
- `imdb_id` (path): ID IMDb (formato: tt1234567)
- `country` (query): Código do país (BR, US, UK, etc.) - Padrão: BR

**Exemplo:**
```bash
curl "http://127.0.0.1:8000/filmes/tt0068646?country=BR"
```

**Resposta:**
```json
{
  "id": "tt0068646",
  "titulo": "The Godfather",
  "ano": "1972",
  "poster_url": "https://m.media-amazon.com/images/...",
  "sinopse": "The aging patriarch of an organized crime dynasty...",
  "streaming_disponivel": {
    "available": true,
    "services": [
      {
        "service_name": "Netflix",
        "url": "https://netflix.com/...",
        "type": "sub",
        "price": null,
        "quality": "HD"
      }
    ],
    "error": null
  },
  "_links": {
    "self": {
      "href": "/filmes/tt0068646?country=BR",
      "method": "GET"
    }
  }
}
```

### Documentação da API
- **Swagger UI**: `http://127.0.0.1:8000/docs`
- **ReDoc**: `http://127.0.0.1:8000/redoc`

## 💡 Exemplos de Uso

### Busca Básica de Filme
```python
import requests

# Obter filme com info de streaming
response = requests.get("http://127.0.0.1:8000/filmes/tt0111161?country=US")
movie = response.json()

print(f"Título: {movie['titulo']}")
print(f"Ano: {movie['ano']}")
print(f"Disponível em {len(movie['streaming_disponivel']['services'])} plataformas")
```

### Exemplo de Tratamento de Erro
```python
try:
    response = requests.get("http://127.0.0.1:8000/filmes/id_invalido")
    response.raise_for_status()
    data = response.json()
except requests.exceptions.HTTPError as e:
    print(f"Erro HTTP: {e.response.status_code}")
    print(f"Detalhes: {e.response.json()['detail']}")
```

## 🛡️ Tratamento de Erros

A API implementa tratamento abrangente de erros:

### Códigos de Status HTTP
- `200`: Sucesso
- `400`: Requisição Inválida (formato IMDb ID inválido)
- `404`: Filme não encontrado
- `500`: Erro interno do servidor
- `503`: Serviço externo indisponível

### Formato de Resposta de Erro
```json
{
  "detail": "Descrição do erro",
  "status_code": 404
}
```

### Degradação Elegante
- Se OMDb falhar: Retorna erro 503 (serviço crítico)
- Se Watchmode falhar: Retorna info do filme com mensagem de erro de streaming
- Falhas parciais são tratadas elegantemente

## 🎯 Melhores Práticas Implementadas

### 1. Variáveis de Ambiente
- Chaves de API armazenadas em arquivo `.env`
- Nunca comitar dados sensíveis no controle de versão

### 2. Validação de Entrada
```python
if not re.match(r"^tt\d+$", imdb_id):
    raise HTTPException(status_code=400, detail="Formato IMDb ID inválido")
```

### 3. Padrão Async/Await
```python
async with httpx.AsyncClient(timeout=10.0) as client:
    tasks = [
        client.get(omdb_url, params=omdb_params),
        client.get(watchmode_url, params=watchmode_params)
    ]
    responses = await asyncio.gather(*tasks, return_exceptions=True)
```

### 4. Logging Estruturado
```python
logger.info(f"Processando requisição para {imdb_id} em {country}")
logger.error(f"Erro API externa: {error}")
```

### 5. Implementação HATEOAS
```python
"_links": {
    "self": {"href": f"/filmes/{imdb_id}?country={country}", "method": "GET"}
}
```

## 🔧 Estendendo o Gateway

### Adicionando Novas APIs
1. **Criar novos modelos** na seção de modelos
2. **Adicionar configuração da API** (URL, headers, chaves)
3. **Implementar chamada da API** no endpoint principal
4. **Processar resposta** e integrar com dados existentes
5. **Atualizar modelo de resposta** se necessário

### Exemplo: Adicionando API TMDB
```python
# 1. Adicionar configuração
TMDB_API_KEY = os.getenv("TMDB_API_KEY")
TMDB_BASE_URL = "https://api.themoviedb.org/3"

# 2. Adicionar às requisições paralelas
task_tmdb = client.get(f"{TMDB_BASE_URL}/movie/{tmdb_id}", 
                       params={"api_key": TMDB_API_KEY})

# 3. Processar resposta
tmdb_response = await task_tmdb
tmdb_data = tmdb_response.json()
```

## 🚀 Deploy

### Deploy com Docker
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Variáveis de Ambiente para Produção
```env
OMDB_API_KEY=chave_producao
WM_API_KEY=chave_producao
DEBUG=false
HOST=0.0.0.0
PORT=8000
```

## 📊 Considerações de Performance

- **Chamadas Paralelas de API**: Reduz tempo de resposta em ~50%
- **Configuração de Timeout**: Previne requisições travadas
- **Pool de Conexões**: Reutiliza conexões HTTP
- **Operações Assíncronas**: Lida com múltiplas requisições simultâneas

## 🔍 Testando

### Teste Manual
```bash
# Testar filme válido
curl "http://127.0.0.1:8000/filmes/tt0111161?country=US"

# Testar ID inválido
curl "http://127.0.0.1:8000/filmes/invalido"

# Testar diferentes países
curl "http://127.0.0.1:8000/filmes/tt0068646?country=BR"
```

### Teste de Carga com Apache Bench
```bash
ab -n 100 -c 10 "http://127.0.0.1:8000/filmes/tt0111161?country=US"
```

## 🤝 Contribuindo

1. Faça fork do repositório
2. Crie uma branch de feature (`git checkout -b feature/nova-api`)
3. Faça commit das suas mudanças (`git commit -am 'Adicionar integração nova API'`)
4. Faça push para a branch (`git push origin feature/nova-api`)
5. Crie um Pull Request

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.
