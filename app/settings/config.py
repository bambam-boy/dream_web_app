
"""
    this file is for configs of the project
    like path db configs and some info about project
    like version name and etc...
"""


from pydantic_settings import BaseSettings,SettingsConfigDict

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

    model_config=SettingsConfigDict(
        env_file=".env",
        enable_decoding="utf-8"
    )


settings=Configs()