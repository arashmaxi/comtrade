import os

DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/comtrade"
)

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")

COMTRADE_BASE_URL = "https://comtradeapi.un.org/public/v1"
COMTRADE_SUBSCRIPTION_KEY = os.getenv(
    "COMTRADE_SUBSCRIPTION_KEY", "d766a5ee12ce468d8b315bf9a273b63c"
)
