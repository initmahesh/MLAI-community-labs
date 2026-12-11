# Lab 4.2: Create a Foundry Agent and Connect It to Your App

build path: [Lesson 4.2.1: Build the Agent](./4.2.1-azureaifoundary-agent/Readme.md) → [Lesson 4.2.2: Connect It to Your App](./4.2.2-connect-your-app-to-foundry-agent/Readme.md)

---

First you build an agent inside Azure AI Foundry. Then you connect that agent to your own app, so users can choose which agent answers each question.

> **Prerequisite:** You need your `contract-review-app` and the n8n workflow from the earlier labs, plus an Azure account with access to Azure AI Foundry.

---

## Lessons in This Lab

| # | Lesson | What You Do |
|---|---|---|
| 4.2.1 | [Build, Deploy & Evaluate Your First AI Agent in Azure AI Foundry](./4.2.1-azureaifoundary-agent/Readme.md) | Build a Contract Review Agent, add tools and memory, set guardrails, publish it to Microsoft Teams, then monitor it and set up continuous evaluation |
| 4.2.2 | [Add Your Foundry Agent to the App and Choose Who Answers](./4.2.2-connect-your-app-to-foundry-agent/Readme.md) | Connect your app to the agent, add an agent selector to the chat, test both agents, read the Trace and push your code to GitHub |

---

## What you will Build

| What you make in 4.2.1 | How 4.2.2 uses it |
|---|---|
| The published Foundry agent and its endpoint | Your app sends questions to this endpoint, so the Foundry Agent can answer inside your app |
| The AirtableCRM tool and your Airtable table | The **Export To Airtable** button asks the agent to save the contract details, so the app never needs an Airtable token |
| Tracing and monitoring in Foundry | Every question from your app shows up as a real agent run you can inspect in Foundry |

---

## What You Will Walk Away With

- A working, published agent in Azure AI Foundry
- Your app connected to that agent, with a selector to pick the n8n Agent or the Foundry Agent
- Contract details exported to Airtable by the agent itself
- Your code pushed to GitHub, with your Azure key kept out of it

---

Start with [Lesson 4.2.1: Build, Deploy & Evaluate Your First AI Agent](./4.2.1-azureaifoundary-agent/Readme.md).
