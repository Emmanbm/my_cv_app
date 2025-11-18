import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    PORT=5000
    DEBUG=True
    SQLALCHEMY_DATABASE_URI=os.getenv("SQLALCHEMY_DATABASE_URI")
    SQLALCHEMY_TRACK_MODIFICATIONS=False
