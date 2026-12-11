import logfire
from openai import OpenAI
from langchain_openai import ChatOpenAI

from app.config import settings

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

# OpenRouter model IDs (uses Groq & other fast providers automatically)
PRIMARY_MODEL = "meta-llama/llama-3.3-70b-instruct"
FALLBACK_MODELS = [
    "meta-llama/llama-3.3-70b-instruct",
    "meta-llama/llama-3.1-8b-instruct",
]

# Default headers for exact-match response caching & app attribution
DEFAULT_HEADERS = {
    "X-OpenRouter-Cache": "true",
    "X-OpenRouter-Title": "rag-system",
}

# Drop-in replacement for portkey_client using the standard OpenAI SDK
openrouter_client = OpenAI(
    api_key=settings.OPENROUTER_API_KEY,
    base_url=OPENROUTER_BASE_URL,
    max_retries=2,
    default_headers=DEFAULT_HEADERS,
)


def get_langchain_llm(feature: str = "rag") -> ChatOpenAI:
    """
    Returns an OpenRouter-backed ChatOpenAI instance for LangChain nodes.
    Configures automatic model fallback and exact-match response caching.
    """
    return ChatOpenAI(
        api_key=settings.OPENROUTER_API_KEY,
        base_url=OPENROUTER_BASE_URL,
        model=PRIMARY_MODEL,
        temperature=0,
        max_retries=2,
        default_headers=DEFAULT_HEADERS,
        model_kwargs={
            "extra_body": {
                "models": FALLBACK_MODELS,
                "user": f"rag-system:{feature}",
                # Optional: force Groq first while keeping other providers as backup
                "provider": {
                    "order": ["Groq"],
                    "allow_fallbacks": True,
                },
            }
        },
    )


def extract_cache_status(response) -> str:
    """
    Pull x-openrouter-cache-status from the OpenAI client response headers.
    Note: Requires calling openrouter_client.chat.completions.with_raw_response.create(...)
    """
    for attr in ("_raw_response", "_response", "_http_response", "headers"):
        raw = getattr(response, attr, None)
        if raw is not None:
            headers = raw if isinstance(raw, dict) else getattr(raw, "headers", {})
            # HTTP headers in httpx/OpenAI SDK are case-insensitive, check lowercase
            status = headers.get("x-openrouter-cache-status", "")
            if status:
                return status.upper()
    return "MISS"
