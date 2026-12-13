import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_API_KEY = os.getenv('TELEGRAM_API_KEY')
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
SERPAPI_API_KEY = os.getenv('SERPAPI_API_KEY')

# Modelo da Groq. O llama3-8b-8192 e o llama-3.1-8b-instant foram descontinuados;
# troque pela variável GROQ_MODEL se este também sair do ar.
GROQ_MODEL = os.getenv('GROQ_MODEL') or 'openai/gpt-oss-20b'

if not TELEGRAM_API_KEY:
  raise ValueError('TELEGRAM_API_KEY is not set')

if not GROQ_API_KEY:
  raise ValueError('GROQ_API_KEY is not set')

if not SERPAPI_API_KEY:
  raise ValueError('SERPAPI_API_KEY is not set')
