from pydantic import ValidationError

from app.schemas.claim import ClaimInput, ExtractedFacts
from app.services.extraction_errors import ExtractionError


def validate_claim_input(raw_claim: dict) -> ClaimInput:
    return ClaimInput.model_validate(raw_claim)


def validate_extracted_facts(
    raw_facts: dict,
    expected_claim_id: str
) -> ExtractedFacts:
    try:
        facts = ExtractedFacts.model_validate(raw_facts)
    except ValidationError as exc:
        raise ExtractionError(
            "Extracted facts did not match the required schema."
        ) from exc

    if facts.claim_id != expected_claim_id:
        raise ExtractionError(
            "Extracted claim ID does not match the submitted claim."
        )

    return facts
