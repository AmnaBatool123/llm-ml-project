import logging
import time
from fastapi import FastAPI, Request

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("llm-ml-api")

app = FastAPI(title="LLM Integration Class Project")

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    duration_ms = (time.perf_counter() - start) * 1000
    logger.info("%s %s -> %s (%.2f ms)", request.method, request.url.path, response.status_code, duration_ms)
    return response

@app.get("/health")
def health():
    logger.info("Health check requested")
    return {"status": "ok"}

@app.post("/predict")
def predict(text: str):
    logger.info("Prediction requested | input_length=%d", len(text))
    return {"input": text, "prediction": "positive", "log": "request_logged"}
