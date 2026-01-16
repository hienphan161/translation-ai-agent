"""
Translation agent using OpenAI GPT-4o.
Handles translation of text into 8 ASEAN languages.
"""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from models import TranslationResponse

# Load environment variables
load_dotenv()

# Configuration
OPENAI_ENDPOINT = os.getenv("OPENAI_ENDPOINT")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Model configuration
MODEL_CONFIG = {
    "model_name": "gpt-4o",
    "timeout": 60,
    "temperature": 0.2,
    "max_tokens": 1024,
    "seed": 42,
}

# Initialize the OpenAI agent
agent = ChatOpenAI(
    base_url=OPENAI_ENDPOINT,
    api_key=OPENAI_API_KEY,
    model_name=MODEL_CONFIG["model_name"],
    timeout=MODEL_CONFIG["timeout"],
    temperature=MODEL_CONFIG["temperature"],
    streaming=True,
    max_tokens=MODEL_CONFIG["max_tokens"],
    seed=MODEL_CONFIG["seed"],
)

# Configure structured output
agent = agent.with_structured_output(TranslationResponse, method="json_mode")

# Prompts
SYSTEM_PROMPT = """You are a helpful assistant that translates text into 8 ASEAN languages: 
Indonesian, Malay, Thai, Vietnamese, Filipino, Burmese, Khmer, and Lao.

Return the translation in the following JSON format:
{{
    "original_text": "The original text",
    "translations": {{
        "indonesian": "The translation in Indonesian",
        "malay": "The translation in Malay",
        "thai": "The translation in Thai",
        "vietnamese": "The translation in Vietnamese",
        "filipino": "The translation in Filipino",
        "burmese": "The translation in Burmese",
        "khmer": "The translation in Khmer",
        "lao": "The translation in Lao"
    }}
}}"""

USER_PROMPT = "Translate the following text into 8 ASEAN languages:\n{text}"

# Create the prompt template
prompt_template = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("user", USER_PROMPT),
])

# Create the translation chain
translation_chain = prompt_template | agent


def call_agent(text: str) -> TranslationResponse:
    """
    Translate text into 8 ASEAN languages using GPT-4o.
    
    Args:
        text: The text to translate
        
    Returns:
        TranslationResponse containing original text and translations
        
    Raises:
        Exception: If translation fails
    """
    if not text or (isinstance(text, str) and not text.strip()):
        raise ValueError("Text cannot be empty or None")
    if isinstance(text, dict):
        text = text["text"]
    
    try:
        result = translation_chain.invoke({"text": text})
        return result
    except Exception as e:
        raise RuntimeError(f"Translation failed: {str(e)}") from e
