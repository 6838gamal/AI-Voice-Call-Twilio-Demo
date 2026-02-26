from twilio.rest import Client
from app.config import settings

client = Client(
    settings.TWILIO_ACCOUNT_SID,
    settings.TWILIO_AUTH_TOKEN
)

current_call_sid = None


def start_call(phone: str):
    global current_call_sid

    call = client.calls.create(
        to=phone,
        from_=settings.TWILIO_PHONE_NUMBER,
        url=f"{settings.PUBLIC_URL}/voice"
    )

    current_call_sid = call.sid
    return call.sid


def end_call():
    global current_call_sid

    if current_call_sid:
        client.calls(current_call_sid).update(status="completed")
        current_call_sid = None
        return True

    return False
