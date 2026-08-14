from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
  database_password:str
  database_name:str
  database_hostname:str
  database_port:str
  database_username:str
  secret_key:str
  algorithm:str
  access_token_expiry:int

  model_config = SettingsConfigDict(env_file=".env")

settings = Settings()