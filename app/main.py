from fastapi import FastAPI

app = FastAPI(title="LLM Integration Class Project")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(text: str):
    return {"input": text, "prediction": "positive", "log": "request_logged"}
