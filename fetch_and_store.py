import asyncio
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.services import get_trade_data


async def main():
    db: Session = SessionLocal()
    try:
        # مثال: HS 27، اسپانیا (724)، همه شرکا (0)، سال‌های 2022–2025
        hs = "27"
        reporter = "724"
        partner = "0"

        for year in range(2022, 2026):
            trades = await get_trade_data(db, hs, reporter, partner, year)
            print(f"{len(trades)} records inserted for {year}")
    finally:
        db.close()


if __name__ == "__main__":
    asyncio.run(main())
