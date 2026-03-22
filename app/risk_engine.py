from datetime import datetime, timedelta

def count_recent_tickets(tickets, days=30):
    now = datetime.now().date()
    threshold = now - timedelta(days=days)
    return sum(1 for t in tickets if t.date >= threshold)


def has_complaint_ticket(tickets):
    return any(t.category.lower() == "complaint" for t in tickets)


def compute_risk(customer):
    ticket_count_30d = count_recent_tickets(customer.tickets, 30)

    # RULE 1
    if ticket_count_30d > 5:
        return "HIGH"

    # RULE 2
    if (
        customer.monthly_charges > customer.previous_monthly_charges
        and ticket_count_30d >= 3
    ):
        return "MEDIUM"

    # RULE 3
    if (
        customer.contract_type == "Month-to-Month"
        and has_complaint_ticket(customer.tickets)
    ):
        return "HIGH"

    return "LOW"