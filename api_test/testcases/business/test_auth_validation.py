import pytest

from data.accounts import TESTER


@pytest.mark.parametrize(
    "payload",
    [{"password": TESTER["password"]}, {"username": TESTER["username"], "password": ""}],
    ids=["missing_username", "empty_password"],
)
def test_login_invalid_payload_returns_400(auth_api, payload):
    r = auth_api.login_with_payload(payload)
    assert r.status_code == 400
    assert r.json()["code"] == "INVALID_PARAM"
