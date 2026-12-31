from fastapi import FastAPI
from app.api.claims import router as claims_router

app = FastAPI(
    title="SafeHome Insurance Claims Triage Agent",
    version="1.0.0",
    description="API for secure insurance claim intake and triage."
)

app.include_router(claims_router)


@app.get("/health")
def health():
    return {"status": "healthy"}
