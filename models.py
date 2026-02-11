from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime


class Country(Base):
    __tablename__ = "countries"

    id = Column(Integer, primary_key=True)
    code = Column(String, unique=True)
    name = Column(String)


class HSCode(Base):
    __tablename__ = "hs_codes"

    id = Column(Integer, primary_key=True)
    code = Column(String, unique=True)
    description = Column(String)


class TradeData(Base):
    __tablename__ = "trade_data"

    id = Column(Integer, primary_key=True)

    year = Column(Integer)

    reporter_country_id = Column(Integer, ForeignKey("countries.id"))
    partner_country_id = Column(Integer, ForeignKey("countries.id"))
    hs_code_id = Column(Integer, ForeignKey("hs_codes.id"))

    trade_value = Column(Float)
    quantity = Column(Float)
    unit = Column(String)

    flow_type = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)


class APICache(Base):
    __tablename__ = "api_cache"

    id = Column(Integer, primary_key=True)

    hs_code = Column(String)
    reporter = Column(String)
    partner = Column(String)
    year = Column(Integer)

    cached_at = Column(DateTime)
    expires_at = Column(DateTime)
