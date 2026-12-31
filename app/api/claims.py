from fastapi import APIRouter, HTTPException
from pydantic import ValidationError

from app.schemas.claim import ClaimInput
from app.services.security import inspect_claim, validate_claim

router = APIRouter(prefix="/claims", tags=["Claims"])


@router.post("/analyze")
def analyze_claim(payload: dict):
    try:
        claim = validate_claim(payload)
        security = inspect_claim(claim)

        return {
            "status": "accepted",
            "claim_id": claim.claim_id,
            "security": security,
            "message": "Claim received and validated. Processing pipeline pending integration."
        }
    except ValidationError as exc:
        raise HTTPException(status_code=422, detail=exc.errors())


