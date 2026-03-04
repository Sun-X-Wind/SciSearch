import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
print(OPENAI_API_KEY)

PLATFORMS = ["sciencedirect", "springer", "scopus"]

BROWSER_DATA_DIR = "./browser_profiles"