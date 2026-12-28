FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
COPY trustguard ./trustguard
COPY web ./web
COPY manifests ./manifests
EXPOSE 8765
CMD ["python","-m","trustguard.server","--host","0.0.0.0","--port","8765"]
