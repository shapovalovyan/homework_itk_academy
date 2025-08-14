from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv('DATABASE_URL')
    

    @property
    def db_url(self):
        
        return f'{self.DATABASE_URL}'