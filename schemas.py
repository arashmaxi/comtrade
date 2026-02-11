from pydantic import BaseModel


class TradeRequest(BaseModel):
    hs_code: str
    reporter: str
    partner: str
    year: int
