from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse, Response
from fastapi.templating import Jinja2Templates
from twilio.twiml.voice_response import VoiceResponse, Gather

from app.services.twilio_service import start_call, end_call
from app.services.gemini_service import generate_reply

app = FastAPI(title="AI Voice Call Assistant")

templates = Jinja2Templates(directory="app/templates")


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/start-call")
async def call(phone: str = Form(...)):
    sid = start_call(phone)
    return JSONResponse({"status": "Calling...", "sid": sid})


@app.post("/end-call")
async def hangup():
    if end_call():
        return JSONResponse({"status": "Call Ended"})
    return JSONResponse({"status": "No Active Call"})


@app.post("/voice")
async def voice():
    response = VoiceResponse()

    gather = Gather(
        input="speech",
        action="/process",
        method="POST",
        language="ar-SA"
    )

    gather.say("مرحباً، تحدث الآن", language="ar-SA")
    response.append(gather)

    return Response(content=str(response), media_type="application/xml")


@app.post("/process")
async def process(request: Request):
    form = await request.form()
    user_input = form.get("SpeechResult")

    ai_text = generate_reply(user_input)

    response = VoiceResponse()
    response.say(ai_text, language="ar-SA")
    response.redirect("/voice")

    return Response(content=str(response), media_type="application/xml")
