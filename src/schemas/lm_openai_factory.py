from langchain_openai import ChatOpenAI

from src.config import cfg

def create_lm() -> ChatOpenAI:
    lm = ChatOpenAI(
        # default_headers={"Authorization" : f"Bearer {cfg.lm_api_key}"},
        base_url=cfg.lm_url,
        model = cfg.lm_name,
        temperature = 0,
        api_key = cfg.lm_api_key,
        extra_body = {"reasoning" : {"enabled" : bool(cfg.lm_reasoning)}}
        )
    print(f"created inference interface for model {cfg.lm_name} with token *****{cfg.lm_api_key[-5:]}")
    return lm