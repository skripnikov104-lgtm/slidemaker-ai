from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv
import os


BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


@dataclass
class Settings:
    app_name: str
        bot_token: str
            gemini_api_key: str
                debug: bool
                    database_url: str
                        timezone: str


                        def get_settings() -> Settings:
                            return Settings(
                                    app_name=os.getenv(
                                                "APP_NAME", "SlideMaker AI"
                                                        ),
                                                                bot_token=os.getenv("BOT_TOKEN", ""),
                                                                        gemini_api_key=os.getenv(
                                                                                    "GEMINI_API_KEY", ""
                                                                                            ),
                                                                                                    debug=os.getenv("DEBUG", "true").lower()
                                                                                                            == "true",
                                                                                                                    database_url=os.getenv(
                                                                                                                                "DATABASE_URL",
                                                                                                                                            "sqlite:///slidemaker.db"
                                                                                                                                                    ),
                                                                                                                                                            timezone=os.getenv(
                                                                                                                                                                        "TIMEZONE", "Europe/Berlin"
                                                                                                                                                                                ),
                                                                                                                                                                                    )


                                                                                                                                                                                    settings = get_settings()