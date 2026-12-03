# week05/tools.py — the model's tools: functions, schemas (TOOLS) and the FUNCS map
from datetime import date
from pydantic import BaseModel, ValidationError, field_validator
from week05.db import price, save_booking


def get_ticket_price(city: str) -> str:
    p = price(city)
    return f"Rs {p}" if p else f"No flights to {city}"


class Booking(BaseModel):
    name: str
    city: str
    date: date

    @field_validator("date")
    @classmethod
    def future(cls, v):
        if v <= date.today():
            raise ValueError("date must be in the future")
        return v


pending: Booking | None = None


def confirm_and_save(b: Booking):
    save_booking(b.name, b.city, b.date.isoformat())


def book_flight(name: str, city: str, date: str) -> str:
    global pending
    try:
        b = Booking(name=name, city=city, date=date)
    except ValidationError as e:
        return f"ERROR: {e.errors()[0]['msg']}"
    if price(b.city) is None:
        return f"ERROR: unknown city '{city}'. Known: london, dubai, tokyo, singapore"
    pending = b          # stored here; saved only after the user types "yes"
    return (f"PENDING_CONFIRMATION: {b.name} to {b.city} on {b.date}. "
            "NOT booked yet. Ask the user to reply \"yes\" to confirm.")


def handle_confirmation(user_message: str) -> str | None:
    """Call first in the chat loop. Returns "Booked!" on "yes", otherwise None (ask the model)."""
    global pending
    if pending is None:
        return None
    b, pending = pending, None      # any reply ends the wait, so an old booking can't be confirmed later
    if user_message.strip().lower() == "yes":
        confirm_and_save(b)
        return "Booked!"
    return None


TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_ticket_price",
        "description": "Get the return ticket price from Kochi to a destination city.",
        "parameters": {"type": "object",
                       "properties": {"city": {"type": "string", "description": "Destination city"}},
                       "required": ["city"]},
    },
}, {
    "type": "function",
    "function": {
        "name": "book_flight",
        "description": "Book a flight from Kochi for a passenger. Returns PENDING_CONFIRMATION, "
                       "or an ERROR message that explains what to fix.",
        "parameters": {"type": "object",
                       "properties": {"name": {"type": "string", "description": "Passenger's full name"},
                                      "city": {"type": "string", "description": "Destination city"},
                                      "date": {"type": "string", "description": "Travel date, YYYY-MM-DD"}},
                       "required": ["name", "city", "date"]},
    },
}]

FUNCS = {"get_ticket_price": get_ticket_price, "book_flight": book_flight}
