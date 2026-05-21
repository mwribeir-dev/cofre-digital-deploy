# Base: Python 3.11 versão enxuta
FROM python:3.11-slim

# Cria um usuário seguro (não root)
RUN useradd --create-home appuser

WORKDIR /app

# Instala dependências
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código
COPY app/ .

# Usa o usuário seguro
USER appuser

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]