import os
from pathlib import Path

from dotenv import load_dotenv


def get_openrouter_api_key() -> str:
    env_file = Path(__file__).resolve().parent / ".env"
    load_dotenv(dotenv_path=env_file)

    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENROUTER_API_KEY is missing. Add it to the repository-root .env file "
            "or set it in your environment."
        )

    return api_key
