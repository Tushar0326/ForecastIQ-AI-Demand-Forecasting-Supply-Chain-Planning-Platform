from pydantic import BaseModel

class ForecastInput(BaseModel):
    store: int
    item: int
    horizon_days: int = 30
