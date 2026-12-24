from langchain_google_genai import ChatGoogleGenerativeAI

from src.config import cfg

def create_google_lm() -> ChatGoogleGenerativeAI:
    lm = ChatGoogleGenerativeAI(
        model = cfg.lm_name,
        api_key = cfg.lm_api_key
    )
    return lm