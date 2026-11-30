from fastapi import FastAPI

app = FastAPI(title="API Python simple", version="1.0.0")


@app.get("/")
def read_root():
    return {"message": "Bienvenue sur l'API Python"}


@app.get("/health")
def read_health():
    return {"status": "ok"}
