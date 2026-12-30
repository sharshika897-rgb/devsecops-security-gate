from fastapi import FastAPI

app = FastAPI(title="Security Gate API")

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
