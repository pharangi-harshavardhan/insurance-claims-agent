import asyncio

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.claims import router as claims_router
from app.services.extraction_errors import ExtractionError

app = FastAPI(
    title="SafeHome Insurance Claims Triage Agent",
    version="1.0.0",
    description="API for secure insurance claim intake and triage."
)


@app.exception_handler(ExtractionError)
async def extraction_error_handler(
    request: Request,
    exc: ExtractionError
):
    return JSONResponse(
        status_code=502,
        content={
            "error_code": "EXTRACTION_FAILED",
            "message": "We could not reliably extract the claim information. Please try again later.",
            "retryable": False
        }
    )


@app.exception_handler(TimeoutError)
@app.exception_handler(asyncio.TimeoutError)
async def timeout_error_handler(
    request: Request,
    exc: Exception
):
    return JSONResponse(
        status_code=504,
        content={
            "error_code": "PROCESSING_TIMEOUT",
            "message": "Claim processing took too long. Please try again later.",
            "retryable": True
        }
    )


app.include_router(claims_router)


@app.get("/health")
def health():
    return {"status": "healthy"}
