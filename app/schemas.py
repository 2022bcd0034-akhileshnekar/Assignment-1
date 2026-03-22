from pydantic import BaseModel
from typing import List
from datetime import date

class Ticket(BaseModel):
    date: date
    category: str
    sentiment_score: float

class CustomerRequest(BaseModel):
    customer_id: str
    contract_type: str
    monthly_charges: float
    previous_monthly_charges: float
    tickets: List[Ticket]