from src.media_verification import DeliveryState, should_resend
from src.infrai_client import InfraiClient
from unittest.mock import patch


def test_failed_delivery_is_resendable():
    assert should_resend(DeliveryState("m-1", "failed")) is True
    assert should_resend(DeliveryState("m-2", "delivered")) is False


def test_resend_sends_message_id_in_the_path():
    client = InfraiClient(key="test-key")
    with patch.object(client, "request", return_value={}) as request:
        client.resend_otp("m-1")
    request.assert_called_once_with("POST", "/v1/sms/resend/m-1", {})
