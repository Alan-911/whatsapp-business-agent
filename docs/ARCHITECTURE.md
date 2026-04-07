# Architecture Deep-Dive — WhatsApp Business Agent

The agent is built on a **FastAPI** backbone and a stateful LLM-driven reasoning loop.

### 🎥 Sequence Diagram
```mermaid
sequenceDiagram
    participant U as WhatsApp User
    participant T as Twilio Gateway
    participant S as FastAPI (Main Agent)
    participant C as Claude API (LLM)
    participant M as MCP (Model Context Protocol)
    participant D as Database / CRM
    
    U->>T: "How many active leads today?"
    T->>S: POST /webhook
    S->>C: Prompt (System+User instructions)
    C->>S: Tool Call (MCP: query_leads)
    S->>M: Execute (query_leads)
    M->>D: SQL / API Query
    D->>M: Result Set (Raw data)
    M->>S: Context Injection
    S->>C: Reasoning (Raw data + Prompt)
    C->>S: "You have 12 active leads today."
    S->>T: TwiML XML Response
    T->>U: WhatsApp Message
```

### 🧠 Core Logic
- **Stateful Management**: Uses internal memory structures to track ongoing conversation context across multiple WhatsApp messages.
- **Model Context Protocol (MCP)**: Bridges the LLM (Claude) with local or cloud-based data sources safely. 
- **Twilio Webhook Handling**: Built with standard TwiML (XML) response formats to integrate directly with enterprise-grade messaging gateways.
- **FastAPI / Uvicorn**: High-performance asynchronous processing for handling concurrent webhook requests from Twilio.

### 🔒 Security & Privacy
- **Encrypted Webhooks**: Twilio signatures can be used for verifying incoming requests.
- **MCP Sandboxing**: Commands to databases are executed through a predefined set of read-only MCP tool handlers to prevent accidental data mutation.
- **Secret Management**: All API keys and environment-specific variables are handled via `python-dotenv`.
