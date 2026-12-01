import pytest
from schemas.booking_schema import booking_schema
from jsonschema import validate, ValidationError, FormatChecker

def test_invalid_firstname():
    payload={
        "firstname": "",
        "lastname": "Patnaik",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2013-02-23",
            "checkout": "2014-10-23"
        },
        "additionalneeds": "Breakfast"
    }

    with pytest.raises(ValidationError):
        validate(instance=payload, schema=booking_schema,format_checker=FormatChecker())

def test_invalid_totalprice():
    payload={
        "firstname": "Mohit",
        "lastname": "Patnaik",
        "totalprice": -111,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2013-02-23",
            "checkout": "2014-10-23"
        },
        "additionalneeds": "Breakfast"
    }

    with pytest.raises(ValidationError):
        validate(instance=payload, schema=booking_schema, format_checker=FormatChecker())

def test_invalid_date():
    payload={
        "firstname": "Mohit",
        "lastname": "Patnaik",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2013-23-45",
            "checkout": "2014-25-89"
        },
        "additionalneeds": "Breakfast"
    }

    with pytest.raises(ValidationError):
        validate(instance=payload, schema=booking_schema, format_checker=FormatChecker())

@pytest.mark.parametrize("field, place_values",[
    ("firstname",""),
    ("totalprice",-500),
    ("checkin","2026-90-78")
])
def test_parametrize_invalid_values(field,place_values):
    payload={
        "firstname": "Sally",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2013-02-23",
            "checkout": "2014-10-23"
        },
        "additionalneeds": "Breakfast"
    }
    if field == "checkin":
        payload["bookingdates"]["checkin"] = place_values
    else:
        payload[field] = place_values

    with pytest.raises(ValidationError):
        validate(instance=payload, schema=booking_schema, format_checker=FormatChecker())