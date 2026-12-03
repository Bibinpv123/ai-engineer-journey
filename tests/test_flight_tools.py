# tests/test_flight_tools.py — every FlightAI tool, including the error paths (no model, no API key)
import json
import pytest
from week05 import db, tools
from week05.agent import call_tool
from week05.db import setup
from week05.tools import book_flight, get_ticket_price, handle_confirmation


def setup_module():
    setup()


@pytest.fixture
def temp_db(tmp_path, monkeypatch):
    """A fresh database file per test, so tests never write fake bookings into week05/flight.db."""
    monkeypatch.setattr(db, "DB", str(tmp_path / "test.db"))
    setup()
    tools.pending = None
    yield
    tools.pending = None


# --- get_ticket_price (the course's tests) ---
def test_price_known():
    assert get_ticket_price("Dubai") == "Rs 18000"


def test_price_unknown():
    assert "No flights" in get_ticket_price("Mars")


# --- book_flight: error paths ---
def test_booking_past_date_rejected():
    assert book_flight("Asha", "dubai", "2020-01-01").startswith("ERROR")


def test_booking_unknown_city():
    assert "unknown city" in book_flight("Asha", "paris", "2030-01-01")


def test_booking_unknown_city_lists_known_cities():
    assert "london, dubai, tokyo, singapore" in book_flight("Asha", "paris", "2030-01-01")


@pytest.mark.parametrize("bad_date", ["15/01/2030", "next Friday", ""])
def test_booking_bad_date_format(bad_date):
    assert book_flight("Asha", "dubai", bad_date).startswith("ERROR")


# --- book_flight + "yes": nothing is saved until the user confirms ---
def test_booking_is_pending_not_saved(temp_db):
    assert book_flight("Asha", "Dubai", "2030-01-01").startswith("PENDING_CONFIRMATION")
    assert db.bookings() == []


def test_yes_saves_the_booking(temp_db):
    book_flight("Asha", "Dubai", "2030-01-01")
    assert handle_confirmation("  Yes ") == "Booked!"
    assert db.bookings() == [(1, "Asha", "Dubai", "2030-01-01")]


def test_no_then_yes_saves_nothing(temp_db):
    book_flight("Asha", "Dubai", "2030-01-01")
    assert handle_confirmation("no") is None
    assert handle_confirmation("yes") is None
    assert db.bookings() == []


# --- call_tool: what the agent does with whatever the model sends ---
def test_call_tool_runs_the_function():
    assert call_tool("get_ticket_price", json.dumps({"city": "tokyo"})) == "Rs 61000"


@pytest.mark.parametrize("name, arguments", [
    ("cancel_everything", '{"city": "tokyo"}'),    # a tool that doesn't exist
    ("get_ticket_price", '{"city": "tok'),          # broken JSON
    ("book_flight", '{"city": "dubai"}'),           # missing arguments
])
def test_call_tool_errors_become_text(name, arguments):
    assert call_tool(name, arguments).startswith("ERROR")
