import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """
    Centralized configuration for the application.
    """

    # Keys
    PRIVATE_KEY = os.getenv("PRIVATE_KEY")
    WALLET_ADDRESS = os.getenv("WALLET_ADDRESS")
    DATABASE_URL = os.getenv("DATABASE_URL")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    CMC_PRO_API_KEY = os.getenv("CMC_PRO_API_KEY")

    # Flags
    TESTNET = True
    VERBOSE = True

    @classmethod
    def validate(cls):
        """
        Validates that critical environment variables are set.
        """
        missing = []
        if not cls.PRIVATE_KEY:
            missing.append("PRIVATE_KEY")
        if not cls.WALLET_ADDRESS:
            missing.append("WALLET_ADDRESS")
        if not cls.DATABASE_URL:
            missing.append("DATABASE_URL")

        if missing:
            raise RuntimeError(
                f"Missing required environment variables: {', '.join(missing)}"
            )


settings = Settings()
