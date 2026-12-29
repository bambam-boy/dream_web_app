
"""
    this file is for configs of the project
    like path db configs and some info about project
    like version name and etc...
"""


from pydantic_settings import BaseSettings,SettingsConfigDict
from pydantic import ValidationInfo,field_validator,PostgresDsn
from typing import Dict,Any


class Configs(BaseSettings):
    # APP CONFIGS
    DB_NAME:str
    DB_PASSWORD:str
    DB_PATH:str
    DB_HOST:str
    DB_PORT:str

    # APP INFO
    NAME:str="dream"
    VERSION:str="1.0.0"
    # API PATH
    API_PATH:str="/dream/api"
    DB_URL:str=""

    @classmethod
    @field_validator("DB_URL",mode="before")
    def make_url(cls,v:str,value:ValidationInfo)->str:
        data=value.data
        url=PostgresDsn.build(
            scheme='postgresql+asyncpg',
            host=data.get("DB_HOST"),
            username=data.get("DB_NAME"),
            password=data.get("DB_PASSWORD"),
            port=int(data.get("DB_PORT")),
            path=data.get("DB_PATH"),
        ).encoded_string()
        print(url)
        return url

    model_config=SettingsConfigDict(
        env_file=".env",
        enable_decoding="utf-8"
    )


settings=Configs()