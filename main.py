from fastapi import FastAPI

app = FastAPI(
    title="INMET Radiossondagem API"
)

@app.get("/")
def home():
    return {
        "status": "online",
        "service": "INMET Radiossondagem"
    }

@app.get("/health")
def health():
    return {"status": "ok"}
