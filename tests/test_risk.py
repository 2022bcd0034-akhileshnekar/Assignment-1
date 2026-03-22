from app.risk_engine import compute_risk
from app.schemas import CustomerRequest, Ticket
from datetime import date

def test_high_risk_many_tickets():
    tickets = [Ticket(date=date.today(), category="query", sentiment_score=0) for _ in range(6)]
    customer = CustomerRequest(
        customer_id="1",
        contract_type="One Year",
        monthly_charges=50,
        previous_monthly_charges=50,
        tickets=tickets
    )
    assert compute_risk(customer) == "HIGH"