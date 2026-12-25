import json
import logging
from decimal import Decimal
from typing import Dict

from fastapi import APIRouter, HTTPException
from fastapi import status, Response

from src.sql.MySQLGet import MySQLGet

ALLOWED_COUNTRIES = {"cr", "es", "cl", "do", "jp", "gb", "gt", "sv", "ir", "ec", "au", "nz", "dk", "nl", "ch", "se", "us", "be", "pl", "mx", "de", "pt", "fr", "ca", "pa"}

price_history_router = APIRouter()
logger = logging.getLogger()

cache: Dict = {}


class DecimalEncoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, Decimal):
            return float(o)
        return super().default(o)


@price_history_router.get('/prices/history/{country}', status_code=status.HTTP_200_OK)
async def actual_prices(response: Response, country: str):
    if country not in ALLOWED_COUNTRIES:
        raise HTTPException(status_code=400, detail="Invalid country")
    result = MySQLGet.get_price_history(country)

    response.headers["Content-Type"] = "application/json"
    return Response(json.dumps(result, cls=DecimalEncoder), media_type='application/json')
