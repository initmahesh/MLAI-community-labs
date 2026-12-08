# Week 3: Prove Your App Actually Works

Welcome to Week 3 of the AI PM Certification.

Your agent has been ingesting contracts and answering questions since Week 2 — but "it runs" and "it's good" are two different claims. This week you build the tooling to back up the second claim with evidence: a feedback form that captures what real users think, a code reviewer that checks how the app was built, and a scoring system that proves — with real numbers, not guesswork — which AI model actually gives better answers.

Each lab builds directly on the last. Work through them in order.

---

## The Labs

### [Lab 3.1 — Connect Your App to Supabase Using Claude's Connectors](./3.1-connectors-feedback-form/Readme.md)

Your app works, but you have no way to know if users are satisfied — and the moment you refresh, your chat is gone with nowhere to keep feedback. You'll build a feedback form and, along the way, learn what a **connector** is by using one to wire your app to a real **Supabase** database, so chats and feedback are saved instead of disappearing.

---

### [Lab 3.2 — Evaluate Your Agent's Answers with Azure AI Foundry](./3.2-microsoft-foundry-eval-plugin/Readme.md)

A feedback form tells you how people *feel* about an answer — not whether it was actually correct. This lab closes that gap. You'll add a **Download Responses** feature to your app that exports real question-and-answer pairs from your live agent, reformat them into a dataset **Azure AI Foundry** can read, and run a structured evaluation that scores every answer across five dimensions: relevance, groundedness, coherence, similarity, and fluency. Then you'll re-run the same evaluation with a stronger judge model (GPT-5 instead of GPT-4o) and compare the two reports, to see how much the judge you pick shapes the score. The result is a scored report — not guesswork — that tells you exactly where your agent is strong and where it falls short.

---

### [Lab 3.3 — Build, Deploy & Evaluate Your First AI Agent in Azure AI Foundry](./3.3-azureaifoundary-agent/Readme.md)

Now that you know how Foundry scores answers, you build the thing being scored. You'll create a contract-review agent in Azure AI Foundry, give it a knowledge base and an Airtable CRM tool, publish it to Microsoft Teams, and monitor and evaluate it live — all without writing a line of code.

---

### [Lab 3.4 — Connect Your App to Your Foundry Agent](./3.4-connect-your-app-to-foundry-agent/Readme.md)

Your Foundry agent exists, but your app can't reach it yet. You'll paste one prompt into Claude Code that connects your `contract-review-app` straight to Azure with an API key, adds an **Answer with** dropdown so users choose between the n8n and Foundry agents, and saves which agent answered. You'll test both agents on the same contract and read the Trace under each Foundry answer.

---
