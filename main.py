from fastapi import FastAPI, HTTPException
from typing import Dict
from agent import call_agent
from models import TranslationRequest, TranslationResponse

app = FastAPI()

# ASEAN languages
ASEAN_LANGUAGES = {
    "indonesian": "Indonesian",
    "malay": "Malay",
    "thai": "Thai",
    "vietnamese": "Vietnamese",
    "filipino": "Filipino",
    "burmese": "Burmese",
    "khmer": "Khmer",
    "lao": "Lao"
}


def translate_with_gpt(text: str, languages: Dict[str, str]) -> Dict[str, str]:
    """
    Translate text to all target languages using GPT in a single call.
    
    Args:
        text: The text to translate
        languages: Dictionary mapping language codes to language names
    
    Returns:
        Dictionary mapping language codes to translated text
    """
    return call_agent(text).translations


@app.post("/translate", response_model=TranslationResponse)
async def translate_sentence(request: TranslationRequest):
    """
    Translate a sentence into 8 ASEAN languages using a single GPT call.
    """
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    try:
        translations = translate_with_gpt(request.text, ASEAN_LANGUAGES)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Translation failed: {str(e)}"
        )
    
    return TranslationResponse(
        original_text=request.text,
        translations=translations
    )


@app.get("/")
async def root():
    return {"message": "ASEAN Translation API", "languages": list(ASEAN_LANGUAGES.keys())}

