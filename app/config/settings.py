
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")

GEOAPIFY_API_KEY = os.getenv("GEOAPIFY_API_KEY")
GEOAPIFY_BASE_URL = "https://api.geoapify.com"

REQUEST_TIMEOUT = 30

OPEN_METEO_BASE_URL = "https://api.open-meteo.com/v1"

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
