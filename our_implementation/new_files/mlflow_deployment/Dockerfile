FROM python:3.11-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY scripts/ ./scripts/
COPY seed/ ./seed/
COPY readonly_gateway.py start.sh ./

RUN sed -i 's/\r$//' /app/start.sh && \
    chmod +x /app/start.sh && \
    python /app/scripts/verify_database.py --seed /app/seed/mlflow-deployment.db --verify-only

EXPOSE 5001

HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
  CMD python -c "import os, urllib.request; p = os.getenv('PORT', '5001'); r = urllib.request.urlopen(f'http://127.0.0.1:{p}/health', timeout=5); exit(0 if r.status == 200 else 1)"

CMD ["/app/start.sh"]
