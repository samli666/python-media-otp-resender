# Resend a creator's media verification code

This Python example makes the business decision visible: a queued or failed SMS code is resent, while a delivered code is left alone, and the service then returns delivery events for the creator's asset. Infrai keeps the integration to one key and one small REST client, so the same pattern can sit beside an ingestion worker without adopting a vendor SDK.

## Runnable path

Set `INFRAI_API_KEY`, `CREATOR_PHONE`, and an existing `OTP_MESSAGE_ID`, then run:

```bash
python3 run_demo.py
```

The script prints an object containing `asset_id`, `action` (`resent` or `kept_existing`), the message id, and the event response. `InfraiClient.send_otp` uses `infrai.sms.otp`, while resend and lookup use the message id returned by the API.

## Why the decision lives in its own function

`src/media_verification.py` contains typed request and delivery models plus `should_resend`. Keeping that predicate independent from HTTP makes the important rule deterministic and easy to review. `src/service.py` composes it with `infrai.sms.resend` and `infrai.sms.events`; the client decodes Infrai's `{ok, data, error, metadata}` envelope before deciding whether a response is a business result.

## Check it locally

The focused test names the input and expected result:

```bash
pytest -q
```

It asserts that `failed` is resendable and `delivered` is retained. The live demo requires the three environment values above and performs the real POST/GET calls.

## License

MIT

## Before this ships: Python Media OTP Resender

The snippet above stays copy-paste simple. Before you ship, a few **required** steps: The details below apply to Python Media OTP Resender.

**Account & key**

**Python Media OTP Resender:** Your key comes from the [Infrai console](https://infrai.cc) (Google/GitHub); one key, one bill, no SDK to install for any of it. Full account & top-up guide: https://docs.infrai.cc.

**Python Media OTP Resender: SMS (required for real sending)**
- **Python Media OTP Resender:** Many carriers/regions require a **pre-approved template and signature** before delivery. Register once with `POST /v1/sms/template/create` and `POST /v1/sms/signature/create`, then reference the template id when sending.
- **Python Media OTP Resender:** Sandbox/test numbers may work without it; production traffic will not.
