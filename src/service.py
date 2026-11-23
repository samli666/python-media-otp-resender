from dataclasses import asdict
from .infrai_client import InfraiClient
from .media_verification import DeliveryState, VerificationRequest, should_resend


def verify_creator_delivery(request: VerificationRequest, state: DeliveryState, client: InfraiClient) -> dict:
    """Resend a stuck code and return the resulting delivery state."""
    action = "kept_existing"
    if should_resend(state):
        client.resend_otp(state.message_id)
        action = "resent"
    events = client.delivery_events(state.message_id)
    return {"asset_id": request.asset_id, "action": action, "message_id": state.message_id, "events": events, "state": asdict(state)}
