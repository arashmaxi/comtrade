from app.models import TradeData, Country, HSCode
from app.cache import get_cache, set_cache
from app.comtrade_client import fetch_comtrade_data
from sqlalchemy.orm import Session


CACHE_EXPIRE_SECONDS = 3600 * 24  # 24 ساعت


async def get_trade_data(db: Session, hs: str, reporter: str, partner: str, year: int):

    cache_key = f"{hs}_{reporter}_{partner}_{year}"

    cached = get_cache(cache_key)
    if cached:
        print("Cache HIT")
        return cached

    print("Cache MISS → calling Comtrade")

    df = await fetch_comtrade_data(hs, reporter, partner, year)

    if df is None:
        print("Comtrade returned None")
        return []

    if df.empty:
        print("Comtrade returned EMPTY dataframe")
        return []

    result = []

    for _, item in df.iterrows():

        reporter_obj = db.query(Country).filter_by(code=reporter).first()
        if not reporter_obj:
            reporter_obj = Country(code=reporter, name=item.get("reporterDesc", ""))
            db.add(reporter_obj)
            db.commit()
            db.refresh(reporter_obj)

        partner_obj = db.query(Country).filter_by(code=partner).first()
        if not partner_obj:
            partner_obj = Country(code=partner, name=item.get("partnerDesc", ""))
            db.add(partner_obj)
            db.commit()
            db.refresh(partner_obj)

        hs_obj = db.query(HSCode).filter_by(code=hs).first()
        if not hs_obj:
            hs_obj = HSCode(code=hs, description=item.get("cmdDesc", ""))
            db.add(hs_obj)
            db.commit()
            db.refresh(hs_obj)

        trade = TradeData(
            year=year,
            reporter_country_id=reporter_obj.id,
            partner_country_id=partner_obj.id,
            hs_code_id=hs_obj.id,
            trade_value=item.get("primaryValue", 0),
            quantity=item.get("qty", 0),
            unit=item.get("qtyUnit", ""),
            flow_type=item.get("flowDesc", ""),
        )

        db.add(trade)
        db.commit()
        db.refresh(trade)

        result.append(
            {
                "year": year,
                "reporter": item.get("reporterDesc"),
                "partner": item.get("partnerDesc"),
                "hs_code": hs,
                "description": item.get("cmdDesc"),
                "trade_value": item.get("primaryValue"),
            }
        )

    set_cache(cache_key, result, CACHE_EXPIRE_SECONDS)

    return result
