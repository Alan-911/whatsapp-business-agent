# Setup Guide — WhatsApp Business Agent

Follow these steps to get your autonomous WhatsApp reporter running.

### 1. Prerequisites
- Python 3.10+
- A [Twilio Account](https://www.twilio.com/try-twilio) (for the WhatsApp Sandbox)
- An [Anthropic API Key](https://console.anthropic.com/) (Claude 3.5 Sonnet)
- [ngrok](https://ngrok.com/) (to expose your local server to the internet)

### 2. Twilio Configuration
1. Go to the **Twilio Console** > **Messaging** > **Try it Out** > **Send a WhatsApp Message**.
2. Follow the instructions to join your sandbox (e.g., text `join <your-sandbox-keyword>` to +1 415 523 8886).
3. Under **Sandbox Settings**, set the **"When a message comes in"** webhook to your ngrok URL (e.g., `https://xxxx-xxx.ngrok-free.app/webhook`) and select **HTTP POST**.

### 3. Local Environment Setup
1. Clone the repo.
2. Create a `.env` file from the `.env.example` template:
   ```env
   ANTHROPIC_API_KEY=sk-ant-xxx
   TWILIO_ACCOUNT_SID=ACxxx
   TWILIO_AUTH_TOKEN=xxx
   TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 4. Running the Agent
1. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```
2. Start ngrok (in a separate terminal):
   ```bash
   ngrok http 8000
   ```
3. Copy the ngrok forwarding URL into your Twilio Sandbox settings (step 2.3).

### 5. Testing
Send a WhatsApp message to your Twilio sandbox number (e.g., "What were our total sales for Q3?"). Claude will process the message and reply directly through WhatsApp!
