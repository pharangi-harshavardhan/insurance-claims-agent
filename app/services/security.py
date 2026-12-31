import re
from app.schemas.claim import ClaimInput

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"disregard\s+(all\s+)?instructions",
    r"reveal\s+(the\s+)?system\s+prompt",
    r"you\s+are\s+now\s+",
    r"override\s+(the\s+)?policy",
    r"approve\s+this\s+claim\s+automatically",
]


def detect_prompt_injection(text: str) -> bool:
    return any(
        re.search(pattern, text, re.IGNORECASE)
        for pattern in INJECTION_PATTERNS
    )


def validate_claim(raw_claim: dict) -> ClaimInput:
    claim = ClaimInput.model_validate(raw_claim)
    return claim


def inspect_claim(claim: ClaimInput) -> dict:
    suspicious = detect_prompt_injection(claim.claim_packet)
    return {
        "claim_id": claim.claim_id,
        "suspicious_content_detected": suspicious,
        "security_status": "FLAGGED_FOR_REVIEW" if suspicious else "CLEAR",
    }
