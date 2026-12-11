# Week 4: Build Systems That Think in Teams

Welcome to Week 4 of the AI PM Certification.

In Week 3 you measured how well a single agent performs. This week you move past single agents entirely. The problem with one agent doing everything is that it gets confused — ask it two different kinds of questions and the answers start blending together. The fix is to stop asking one agent to know everything and start building systems where each agent knows one thing very well.

That's what multi-agent architecture is. This week you'll build it in n8n with a workflow, build a single agent inside Azure AI Foundry without code, and then connect that Foundry agent to your app so users can choose which agent answers.

Each lab builds on the last. Work through them in order.

---

## The Labs

### [Lab 4.1 — Add Risk Intelligence and Conversation Memory to Your Contract Assistant](./4.1-n8n-rag-multiagent/Readme.md)

You pick up the Agentic RAG workflow from Lab 2.2 and extend it into a full multi-agent pipeline. A Contract Orchestrator receives every contract question and routes it to one of two specialists — `contract_agent` for factual clause retrieval from the vector store, and `risk_agent` for severity analysis backed by a Snowflake risk database. Off-topic messages go to `generic_question_agent`, which returns pre-written responses from MongoDB instead of letting the LLM improvise. A single shared memory node ties the agents together so follow-up questions like "is that risky?" work correctly across turns.

---

### [Lab 4.2.1 — Build, Deploy & Evaluate Your First AI Agent in Azure AI Foundry](./4.2-create-foundry-agent-and-connect-to-your-app/4.2.1-azureaifoundary-agent/Readme.md)

Before you can connect a second agent to your app, you need to know how a single agent works inside Azure AI Foundry. You'll build a Contract Review Agent, give it tools (including your Airtable CRM data) and memory, set guardrails, publish it to Microsoft Teams, then monitor it and set up continuous evaluation — all without writing a line of code. This is the agent the rest of Week 4 builds on.

---

### [Lab 4.2.2 — Add Your Foundry Agent to the App and Choose Who Answers](./4.2-create-foundry-agent-and-connect-to-your-app/4.2.2-connect-your-app-to-foundry-agent/Readme.md)

Your `contract-review-app` has only ever talked to your n8n workflow, and the Foundry agent from Lab 4.2.1 has no way to reach it. You'll collect your Azure key, endpoint and model name, then paste one prompt into Claude Code that connects the app to Foundry and adds an **agent selector** to the chat, so the user decides whether the n8n Agent or the Foundry Agent answers each question. You'll test both agents, read the **Trace** under each Foundry answer (model, latency and token usage), and push the code to GitHub — all without opening a terminal.

---

### [Lab 4.4 — Build a Voice AI Agent with MCP, n8n, Supabase & ElevenLabs](./4.4-voice-agent-mcp-n8n-supabase-elevenlabs/Readme.md)

So far your agents have answered in text. Here you give one a voice, and learn **MCP (Model Context Protocol)** along the way. You'll store contract key terms in a Supabase database, expose them as an MCP server with n8n's MCP Server Trigger, and connect that server to a conversational ElevenLabs agent that you can call and talk to. You'll then plug the same n8n MCP server into Claude as a custom connector, so one workflow serves both a voice interface and a chat interface.

---
