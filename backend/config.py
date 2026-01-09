import os
from dotenv import load_dotenv
from pathlib import Path

# Load .env file from the backend directory
backend_dir = Path(__file__).parent
env_path = backend_dir / '.env'
load_dotenv(dotenv_path=env_path)

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    # Use SQLite for development (no setup required), PostgreSQL for production
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///tourism.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-secret-key'
    JWT_ACCESS_TOKEN_EXPIRES = 86400  # 24 hours
    
    # AI Configuration (Groq)
    GROQ_API_KEY = os.environ.get('GROQ_API_KEY')
    
    # Blockchain Configuration
    BLOCKCHAIN_RPC_URL = os.environ.get('BLOCKCHAIN_RPC_URL') or 'http://localhost:8545'
    BLOCKCHAIN_PRIVATE_KEY = os.environ.get('BLOCKCHAIN_PRIVATE_KEY')
    
    # Map Configuration
    MAP_API_KEY = os.environ.get('MAP_API_KEY') or 'your-map-api-key'
    
    # Upload Configuration
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
