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
    """
    lm_url: str = Field(alias='LM_URL')
    lm_name: str = Field(alias='LM_NAME')
    lm_api_key: str = Field(alias='LM_API_KEY')
    lm_reasoning: str = Field(alias='LM_REASONING')

load_dotenv()
cfg = Config()