from pydantic import BaseModel, Field, ConfigDict
from datetime import date
from typing import Optional


class ClaimInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    claim_id: str = Field(min_length=1, max_length=50)
    claim_packet: str = Field(min_length=20, max_length=50000)


class ExtractedFacts(BaseModel):
    claim_id: str
    customer_name: Optional[str] = None
    policy_number: Optional[str] = None
    policy_status: Optional[str] = None
    policy_start_date: Optional[date] = None
    policy_end_date: Optional[date] = None
    incident_date: Optional[date] = None
    filing_date: Optional[date] = None
    incident_type: Optional[str] = None
    incident_description: Optional[str] = None
    claimed_amount: Optional[float] = None
    property_unoccupied_days: Optional[int] = None
    flood_addon: Optional[bool] = None
    scheduled_items_addon: Optional[bool] = None
    injury_reported: bool = False
    legal_or_publicity_threat: bool = False
    previous_claims_12_months: int = 0
    police_report_number: Optional[str] = None
    stolen_items: list[dict] = Field(default_factory=list)
    plumber_report_present: bool = False
    fire_report_present: bool = False
    storm_photos_present: bool = False
    contractor_estimate_present: bool = False
    attachments: list[str] = Field(default_factory=list)
    missing_information: list[str] = Field(default_factory=list)
    suspicious_content_detected: bool = False


class RuleCheck(BaseModel):
    rule_id: str
    passed: bool
    explanation: str


class PolicyEvaluation(BaseModel):
    covered_event: Optional[bool] = None
    excluded: bool = False
    active_policy: Optional[bool] = None
    within_reporting_window: Optional[bool] = None
    payable_amount: Optional[float] = None
    mandatory_escalation_reasons: list[str] = Field(default_factory=list)
    missing_documents: list[str] = Field(default_factory=list)
    rule_checks: list[RuleCheck] = Field(default_factory=list)


class DecisionResult(BaseModel):
    claim_id: str
    decision: str
    reason: str
    payable_amount: Optional[float] = None
    requires_human_review: bool = False
    escalation_reasons: list[str] = Field(default_factory=list)


class ResponseOutput(BaseModel):
    customer_email_subject: str
    customer_email_body: str
    adjuster_note: Optional[str] = None


class FinalClaimOutput(BaseModel):
    claim_id: str
    extracted_facts: ExtractedFacts
    policy_evaluation: PolicyEvaluation
    decision: DecisionResult
    communications: ResponseOutput
