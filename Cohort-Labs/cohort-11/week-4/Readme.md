# Week 4: Build Systems That Think in Teams

Welcome to Week 4 of the AI PM Certification.

In Week 3 you measured how well a single agent performs. This week you move past single agents entirely. The problem with one agent doing everything is that it gets confused — ask it two different kinds of questions and the answers start blending together. The fix is to stop asking one agent to know everything and start building systems where each agent knows one thing very well.

That's what multi-agent architecture is. This week you'll build it two ways — inside Azure AI Foundry without code, and inside n8n with a workflow.

---

## The Labs

### [Lab 4.1 — Add Risk Intelligence and Conversation Memory to Your Contract Assistant](./4.1-n8n-rag-multiagent/Readme.md)

You pick up the Agentic RAG workflow from Lab 2.3 and extend it into a full multi-agent pipeline. A Contract Orchestrator receives every contract question and routes it to one of two specialists — `contract_agent` for factual clause retrieval from the vector store, and `risk_agent` for severity analysis backed by a Snowflake risk database. Off-topic messages go to `generic_question_agent`, which returns pre-written responses from MongoDB instead of letting the LLM improvise. A single shared memory node ties all five agents together so follow-up questions like "is that risky?" work correctly across turns.

---

### [Lab 4.2 — Review Your App Using Claude's Sub Agent](./4.2-code-review-subagent/Readme.md)

A working demo and well-built code are two different things — nobody's actually looked at the code underneath and asked whether it's handling errors properly, whether anything's a security risk, or whether it's more complicated than it needs to be. You'll install the **Superpowers** plugin and, along the way, learn what a **subagent** is by turning its code-review skill into a standing `code-reviewer` agent you can point at your own project any time.

---

### [Lab 4.4 — Red Team Your AI Agent in Azure AI Foundry](./4.4-red-teaming-your-agent/Readme.md)

Before real users find your agent's weak spots, you find them first. You'll use Azure AI Foundry's built-in Scheduled Red Teaming to throw adversarial prompts at the agent you built in Lab 3.3, then read the pass and fail details for every attack and decide what to fix.

