import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / '.env')

BOT_TOKEN = os.environ.get('BOT_TOKEN')

DELAY_EXPIRE = int(os.environ.get('DELAY_EXPIRE'))
DELAY_CHECK = int(os.environ.get('DELAY_CHECK'))

WORKERS = int(os.environ.get('WORKERS'))