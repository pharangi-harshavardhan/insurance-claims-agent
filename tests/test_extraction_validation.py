import pytest

from app.schemas.claim import ClaimInput
from app.services.extraction_errors import ExtractionError
from app.services.validation import (
    validate_claim_input,
    validate_extracted_facts,
)


def test_valid_claim_input():
    claim = validate_claim_input({
        "claim_id": "CL-1001",
        "claim_packet": "A sudden pipe burst damaged my kitchen."
    })
    assert claim.claim_id == "CL-1001"


def test_invalid_claim_input():
    with pytest.raises(ValueError):
        validate_claim_input({
            "claim_id": "",
            "claim_packet": "short"
        })


def test_valid_extracted_facts():
    facts = validate_extracted_facts(
        {
            "claim_id": "CL-1001",
            "claimed_amount": 2000,
            "injury_reported": False
        },
        expected_claim_id="CL-1001"
    )
    assert facts.claim_id == "CL-1001"


def test_malformed_extracted_facts():
    with pytest.raises(ExtractionError):
        validate_extracted_facts(
            {"claimed_amount": 2000},
            expected_claim_id="CL-1001"
        )


def test_mismatched_claim_id():
    with pytest.raises(ExtractionError):
        validate_extracted_facts(
            {"claim_id": "CL-9999"},
            expected_claim_id="CL-1001"
        )
