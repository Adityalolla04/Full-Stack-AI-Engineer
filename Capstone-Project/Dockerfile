FROM python:3.12-slim
WORKDIR /srv
COPY requirements.txt requirements-claude.txt ./
RUN pip install --no-cache-dir -r requirements-claude.txt
COPY app ./app
COPY customers ./customers
COPY evals ./evals
RUN useradd --create-home appuser && mkdir data && chown appuser data
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=10s --timeout=3s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2)"
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
