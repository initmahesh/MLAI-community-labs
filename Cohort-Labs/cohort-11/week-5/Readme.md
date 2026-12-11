# Week 5: Ship It and Make It Better

Welcome to Week 5 of the AI PM Certification.

In Week 4 you built agents and connected one to your app. This week you turn that work into a real product and then improve the model behind it. First you build **ContractIQ**, a full-stack contract analysis app, using Claude Code. You plan it, build it, secure it, deploy it live and connect it to your Azure AI Foundry agent. Then you fine-tune: you teach a model to behave the way you want, instead of patching it with longer prompts.

Each lab builds on the last. Work through them in order.

---

## The Labs

### [Lab 5.1 — Build an AI App with Claude Code and Azure AI Foundry](./5.1-AI-app-with-claude-code-and-azure/README.md)

A four-lesson path that teaches a repeatable process: plan before you build, build with precise context, secure before you ship, deploy with confidence, then connect to Azure AI Foundry. You build ContractIQ, where users upload a contract PDF and get a structured clause breakdown with page citations and multi-turn chat. It has row-level database security and Netlify deployment, and it is powered by your Foundry agent with real-time Traces.

| Lesson | What You Do |
|---|---|
| [Lesson 1 — Planning & Architecture](./5.1-AI-app-with-claude-code-and-azure/01-planning-and-architecture-lesson/README.md) | Fork the starter repo and generate your engineering document and implementation specs |
| [Lesson 2 — Building the Application](./5.1-AI-app-with-claude-code-and-azure/02-building-the-application-lesson/README.md) | Use Claude Code to scaffold the app and implement every feature |
| [Lesson 3 — Security & Deployment](./5.1-AI-app-with-claude-code-and-azure/03-security-and-deployment-part/readme.md) | Scan and fix vulnerabilities, push to GitHub, deploy live on Netlify |
| [Lesson 4 — Azure AI Agent Integration](./5.1-AI-app-with-claude-code-and-azure/04-integration-of-your-app-with-azure-ai/README.md) | Connect your Foundry agent to the app and monitor usage and cost through Traces |

---

### [Lab 5.2 — Fine-Tuning Your Agent in Azure AI Foundry](./5.2-Fine-Tuning-in-azure-ai-agent/Readme.md)

Your agent responds, but does it respond well? You'll see it over-answer a simple factual question, understand why rewriting the prompt won't fully fix it, and then fix it by fine-tuning the model itself in Azure AI Foundry.

---

### [Bonus — Fine-Tuning LLMs with LoRA (Colab)](./fine-tuning-colab/README.md)

Fine-tune an open-source model with parameter-efficient techniques (LoRA and 4-bit QLoRA quantization) in a Google Colab notebook on a free T4 GPU. You'll prepare a custom dataset, format it with ChatML and run inference with the trained adapter.

---

## Before You Start

- A working **Azure AI Foundry agent** from [Week 4](../week-4/Readme.md) (Lab 4.2.1) is required for Lab 5.1 Lesson 4 and Lab 5.2.
- The Colab bonus lab needs a Google account for Colab.
