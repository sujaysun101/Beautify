"""Appointment no-show risk scorer."""

def risk_score(prior_no_shows, total_bookings, days_since_last_visit, lead_time_days):
    """Score 0.0-1.0 from history, recency, and lead time."""
    if total_bookings < 0 or prior_no_shows < 0 or prior_no_shows > total_bookings:
        raise ValueError("invalid booking history")
    history = (prior_no_shows / total_bookings) if total_bookings else 0.5
    recency = min(days_since_last_visit, 365) / 365.0
    lead = min(lead_time_days, 60) / 60.0
    return round(0.6 * history + 0.2 * recency + 0.2 * lead, 3)

def risk_band(score):
    if score >= 0.6:
        return "high"
    if score >= 0.3:
        return "medium"
    return "low"

def needs_reminder(prior_no_shows, total_bookings, days_since_last_visit, lead_time_days):
    return risk_band(risk_score(prior_no_shows, total_bookings, days_since_last_visit, lead_time_days)) in ("medium", "high")
