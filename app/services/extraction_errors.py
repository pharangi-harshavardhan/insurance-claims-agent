class ExtractionError(Exception):
    """Raised when claim fact extraction fails after the allowed retries."""

    def __init__(self, message: str = "Claim extraction failed"):
        self.message = message
        super().__init__(self.message)
