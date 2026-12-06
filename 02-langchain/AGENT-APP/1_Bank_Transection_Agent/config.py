import os 
from dotenv import load_dotenv

# Load the env veriables
load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL")

def validate_config():

    if not ANTHROPIC_API_KEY:
        raise ValueError("ANTHROPIC_API_KEY is missing .....!")

    if not ANTHROPIC_MODEL:
        raise ValueError("ANTHROPIC_MODEL is missing")

    return  True
