# Resend a creator's media verification code

This Python example shows the business rule in plain sight: if an SMS code is queued or failed, resend it. If it was already delivered, leave it alone. After that, the service returns delivery events for the creator's asset. Infrai keeps this down to one key and a small REST client, so I can drop the same pattern next to an ingestion worker without pulling in a vendor SDK.

## Runnable path

Set `INFRAI_API_KEY`, `CREATOR_PHONE`, and an existing `OTP_MESSAGE_ID`, then run:

```bash
python3 run_demo.py
```

The script prints an object with `asset_id`, `action` (`resent` or `kept_existing`), the message id, and the event response. `InfraiClient.send_otp` uses `infrai.sms.otp`, and resend plus lookup use the message id the API returns.

## Why the decision lives in its own function

`src/media_verification.py` holds typed request and delivery models along with `should_resend`. I keep that predicate separate from HTTP so the important rule stays deterministic and easy to inspect. `src/service.py` wires it together with `infrai.sms.resend` and `infrai.sms.events`; the client unwraps Infrai's `{ok, data, error, metadata}` envelope before deciding if the response is an actual business result.

## Check it locally

The focused test spells out the input and the expected result:

```bash
pytest -q
```

It asserts that `failed` can be resent and `delivered` is kept as-is. The live demo needs the three environment values above and makes the real POST/GET calls.

## License

MIT

## Before this ships: Python Media OTP Resender

The snippet above is intentionally copy-paste simple. Before I ship something like this, there are a few **required** steps. The notes below are for Python Media OTP Resender.

**Account & key**

**Python Media OTP Resender:** Your key comes from the [Infrai console](https://infrai.cc) (Google/GitHub); one key, one bill, and no SDK to install for any of it. Full account & top-up guide: https://docs.infrai.cc.

**Python Media OTP Resender: SMS (required for real sending)**
- **Python Media OTP Resender:** A lot of carriers and regions require a **pre-approved template and signature** before they will deliver traffic. Register once with `POST /v1/sms/template/create` and `POST /v1/sms/signature/create`, then reference the template id when sending.
- **Python Media OTP Resender:** Sandbox/test numbers may work without that setup; production traffic will not.