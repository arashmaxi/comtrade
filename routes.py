from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import TradeRequest
from app.services import get_trade_data

router = APIRouter()


@router.post("/trade")
async def trade(req: TradeRequest, db: Session = Depends(get_db)):
    return await get_trade_data(db, req.hs_code, req.reporter, req.partner, req.year)


@router.get("/test")
def test():
    return {"status": "ok"}
