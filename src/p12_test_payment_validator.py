from p12_payment_validator import validate_payment


def test_accepts_valid_payment():
    result = validate_payment(2500, "USD", "1234")
    assert result["valid"] is True
