from datetime import timedelta

from jose import jwt

from app.services.user_service import (
    ALGORITHM,
    SECRET_KEY,
    UserServices,
)


def test_access_token_contains_user_id_and_can_be_decoded():
    token = UserServices.create_access_token(
        "12345678-1234-5678-1234-567812345678",
        timedelta(minutes=5),
    )

    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

    assert payload["sub"] == "12345678-1234-5678-1234-567812345678"