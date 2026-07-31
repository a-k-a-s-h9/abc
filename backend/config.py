"""
Configuration module for Intelligent Loan Advisor
"""

import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

# Define project root at module level for config
PROJECT_ROOT = Path(__file__).parent.parent


class Settings(BaseSettings):
    """Application settings and environment variables"""
    
    # Configure pydantic to load from .env file
    model_config = SettingsConfigDict(
        env_file=str(PROJECT_ROOT / ".env"),
        env_file_encoding="utf-8",
        case_sensitive=False
    )
    
    # Project Paths
    PROJECT_ROOT: Path = PROJECT_ROOT
    DATA_DIR: Path = PROJECT_ROOT / "data"
    PDF_DIR: Path = DATA_DIR / "pdfs"
    VECTORSTORE_DIR: Path = PROJECT_ROOT / "vectorstore"
    
    # LLM Settings (using Azure OpenAI)
    LLM_PROVIDER: str = "azure"  # Set to azure for GPT-5 via Azure
    
    # Azure OpenAI Settings for LLM (REQUIRED)
    # Support both AZURE_API_KEY and AZURE_OPENAI_API_KEY for compatibility
    AZURE_API_KEY: Optional[str] = None  # From Azure Portal: Keys & Endpoint
    AZURE_OPENAI_API_KEY: Optional[str] = None  # Alternative name (Azure OpenAI SDK)
    AZURE_ENDPOINT: Optional[str] = None  # From Azure Portal: https://your-resource.openai.azure.com/
    AZURE_OPENAI_ENDPOINT: Optional[str] = None  # Alternative name (Azure OpenAI SDK)
    AZURE_DEPLOYMENT_NAME: Optional[str] = None  # e.g., gpt-5 or gpt-4-turbo (LLM deployment)
    AZURE_API_VERSION: str = "2024-02-15-preview"  # Azure OpenAI API version
    OPENAI_TEMPERATURE: float = 0.7  # Temperature for LLM responses
    
    # Azure OpenAI Embeddings Deployment (uses same API key and endpoint as LLM)
    AZURE_EMBEDDINGS_DEPLOYMENT: Optional[str] = None  # e.g., text-embedding-3-large
    
    # Legacy OpenAI Settings (not used, kept for reference)
    OPENAI_API_KEY: Optional[str] = None
    OPENAI_MODEL: str = "gpt-4-turbo-preview"
    
    # AWS Bedrock Settings (if using Bedrock)
    AWS_REGION: str = "us-east-1"
    BEDROCK_MODEL_ID: str = "anthropic.claude-3-sonnet-20240229-v1:0"
    
    # Google Vertex AI Settings (if using Vertex)
    GOOGLE_PROJECT_ID: Optional[str] = None
    VERTEX_LOCATION: str = "us-central1"
    VERTEX_MODEL: str = "gemini-pro"
    
    # Embeddings Settings (using local HuggingFace sentence-transformers, no API calls)
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    EMBEDDING_DIMENSION: int = 384  # Dimension for all-MiniLM-L6-v2
    
    # Vector Store Settings
    VECTORSTORE_TYPE: str = "chroma"
    VECTORSTORE_COLLECTION: str = "loan_policies"
    
    # Retrieval Settings
    RETRIEVAL_TOP_K: int = 5
    SIMILARITY_THRESHOLD: float = 0.3  # Recalibrated for cosine similarity with MiniLM embeddings
    
    # API Settings
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_WORKERS: int = 4
    
    # Monitoring & Logging
    LOG_LEVEL: str = "INFO"
    ENABLE_QUERY_LOGGING: bool = True
    ENABLE_METRICS: bool = True
    
    # Responsible AI Settings
    REQUIRE_CITATIONS: bool = True
    MIN_CONFIDENCE_SCORE: float = 0.35  # Recalibrated for cosine similarity with MiniLM embeddings
    ENABLE_HUMAN_REVIEW: bool = True
    MAX_RESPONSE_CONFIDENCE: float = 0.95
    
    # RAG Settings
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 100
    
    @property
    def get_azure_api_key(self) -> Optional[str]:
        """Get Azure API key with fallback from AZURE_OPENAI_API_KEY"""
        return self.AZURE_OPENAI_API_KEY or self.AZURE_API_KEY
    
    @property
    def get_azure_endpoint(self) -> Optional[str]:
        """Get Azure endpoint with fallback from AZURE_OPENAI_ENDPOINT"""
        return self.AZURE_OPENAI_ENDPOINT or self.AZURE_ENDPOINT


# Global settings instance
settings = Settings()
