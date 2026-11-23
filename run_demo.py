import os
from src.infrai_client import InfraiClient
from src.media_verification import DeliveryState, VerificationRequest
from src.service import verify_creator_delivery


phone = os.environ.get("CREATOR_PHONE")
message_id = os.environ.get("OTP_MESSAGE_ID")
if not phone or not message_id:
    raise SystemExit("Set CREATOR_PHONE and OTP_MESSAGE_ID")

result = verify_creator_delivery(
    VerificationRequest(asset_id=os.environ.get("MEDIA_ASSET_ID", "demo-asset"), creator_phone=phone),
    DeliveryState(message_id=message_id, status=os.environ.get("OTP_STATUS", "failed")),
    InfraiClient(),
)
print(result)
