"""src/config/config.py"""
from dotenv import load_dotenv

from pydantic import Field
from pydantic_settings import BaseSettings

class Config(BaseSettings):
    """Config object with app config.
    Attributes:
        lm_url (str) : language model url
        lm_name (str) : language model name
        lm_api_key (str) : api key for inference with model
        lm_reasoning (str) : wether reasoning is enabled. Must be parsed into bool
        langfuse_skey (str) : langfuse api secret key
        langfuse_pkey (str) : languse api public key
        langfuse_url (str) : languse base url
    """
    lm_url: str = Field(alias='LM_URL')
    lm_name: str = Field(alias='LM_NAME')
    lm_api_key: str = Field(alias='LM_API_KEY')
    lm_reasoning: str = Field(alias='LM_REASONING')

    langfuse_skey: str = Field(alias='LANGFUSE_SECRET_KEY')
    langfuse_pkey: str = Field(alias='LANGFUSE_PUBLIC_KEY')
    langfuse_url: str = Field(alias='LANGFUSE_BASE_URL')

load_dotenv()
cfg = Config()