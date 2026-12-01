from fastapi import FastAPI

app = FastAPI(
    title="NBR Awards API",
    description="Backend API for NBR Awards voting",
    version="0.1.0",
)

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "nbr-awards-api"}
