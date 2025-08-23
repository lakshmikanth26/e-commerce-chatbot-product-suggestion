"""
Configuration settings for the shopping chatbot
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Application Settings
APP_NAME = os.getenv("APP_NAME", "Shopping Assistant Chatbot")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

# Scraping Settings
REQUEST_DELAY = float(os.getenv("REQUEST_DELAY", "1.0"))
MAX_PRODUCTS_PER_PLATFORM = int(os.getenv("MAX_PRODUCTS_PER_PLATFORM", "10"))
TOTAL_PRODUCT_LIMIT = int(os.getenv("TOTAL_PRODUCT_LIMIT", "20"))

# Streamlit Configuration
STREAMLIT_SERVER_PORT = int(os.getenv("STREAMLIT_SERVER_PORT", "8501"))
STREAMLIT_SERVER_ADDRESS = os.getenv("STREAMLIT_SERVER_ADDRESS", "localhost")

# Platform Configuration
SUPPORTED_PLATFORMS = ["amazon", "flipkart", "myntra"]

# User Agents (for rotation)
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
]
