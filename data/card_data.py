VALUE_CARD_NUMBER = "2201 3820 0000 0021"
VALUE_SECURE_CODE = "56456"
VALUE_CARD_NAME = "auto test"
VALUE_CARD_CSV = "125"
VALUE_CARD_DATE = "05/31"

VALID_CARD_PARAMS = {
    "card_number": VALUE_CARD_NUMBER,
    "secure_code": VALUE_SECURE_CODE,
    "card_name": VALUE_CARD_NAME,
    "card_cvv": VALUE_CARD_CSV,
    "card_actual": VALUE_CARD_DATE,
    "days": 1
}

TEST_DATA = [
    (
        "empty_form",
        {},  # ничего не заполняем
    ),
    (
        "invalid_card_number",
        {
            "card_number": "0000 0000 0000 0000",
        },
    ),
    (
        "invalid_expiry_date",
        {
            "expiry_date": "01/20",
        },
    ),
]
