from fastapi import FastAPI, Request, Form
from fastapi.responses import PlainTextResponse
import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="WhatsApp Business Agent")

# ── Anthropic client ──────────────────────────────────────────────────────────
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """You are an intelligent WhatsApp business reporting assistant.
Your role is to help business owners and stakeholders quickly access financial summaries,
inventory stats, or operational KPIs in clear, concise language.
Always respond in a friendly, professional tone suitable for WhatsApp.
Keep answers short and structured with bullet points when possible."""


def query_claude(user_message: str) -> str:
    """Send message to Claude API and return response."""
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_message}],
    )
    return message.content[0].text


# ── Twilio Webhook ────────────────────────────────────────────────────────────
@app.post("/webhook", response_class=PlainTextResponse)
async def whatsapp_webhook(
    request: Request,
    Body: str = Form(default=""),
    From: str = Form(default=""),
):
    """Receive incoming WhatsApp messages via Twilio and reply via Claude."""
    print(f"[INCOMING] From: {From} | Body: {Body}")

    if not Body.strip():
        return _twilio_reply("I didn't receive any message. Please try again.")

    reply = query_claude(Body)
    return _twilio_reply(reply)


def _twilio_reply(message: str) -> str:
    """Wrap response in Twilio TwiML XML."""
    safe = message.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Message>{safe}</Message>
</Response>"""


# ── Health check ──────────────────────────────────────────────────────────────
@app.get("/")
def health():
    return {"status": "WhatsApp Business Agent is running", "model": "claude-3-5-sonnet"}


# ── Run locally ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
