"""Domain models and the resend decision for a media verification workflow."""
from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class VerificationRequest:
    asset_id: str
    creator_phone: str


@dataclass(frozen=True)
class DeliveryState:
    message_id: str
    status: Literal["queued", "sent", "delivered", "failed"]


def should_resend(state: DeliveryState) -> bool:
    """A code is resent only while delivery is queued or failed."""
    return state.status in {"queued", "failed"}
