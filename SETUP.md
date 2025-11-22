# 🚀 Setup Rápido da API

## 📋 Instalação

```bash
# 1. Criar ambiente virtual
python -m venv .venv

# 2. Ativar ambiente virtual
.venv\Scripts\activate

# 3. Atualizar pip
python.exe -m pip install --upgrade pip

# 4. Instalar dependências
pip install -r requirements.txt

# 5. Iniciar servidor
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

## 🌐 URLs da API

- **API**: http://127.0.0.1:8000
- **Documentação**: http://127.0.0.1:8000/docs
- **Redoc**: http://127.0.0.1:8000/redoc

## 🧪 Teste Rápido

```bash
# Buscar filme
curl http://127.0.0.1:8000/filmes/matrix
```

## 🔧 Comandos Alternativos

Se `uvicorn` não funcionar:

```bash
# Opção 1
python -m uvicorn main:app --reload

# Opção 2
python main.py

# Opção 3
fastapi dev main.py
```