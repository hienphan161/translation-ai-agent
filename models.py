from pydantic import BaseModel
from typing import Dict

class TranslationRequest(BaseModel):
    """Request model for translation."""
    text: str

class TranslationResponse(BaseModel):
    """Response model for translation results."""
    original_text: str
    translations: Dict[str, str]

