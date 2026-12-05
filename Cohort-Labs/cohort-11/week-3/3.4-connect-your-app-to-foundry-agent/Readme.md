[← Lab 3.3 — Build, Deploy & Evaluate Your First AI Agent in Azure AI Foundry](../3.3-azureaifoundary-agent/Readme.md)

---

# Lab 3.4: Add Your Foundry Agent to the App and Choose Who Answers

## One App, Two Brains — Let Users Pick Between the n8n Agent and the Azure AI Foundry Agent

## Before We Begin

Your `contract-review-app` has only ever talked to one agent: the n8n workflow you built in Weeks 2 and 4. But in [Lab 3.3](../3.3-azureaifoundary-agent/Readme.md) you built a second agent inside Azure AI Foundry, and right now it has no way to reach your app. Two brains, one app, no connection between them.

In this lab you'll build that connection and add an **agent selector** to the chat, so the user decides which agent answers each question. Then you'll read the **Trace** under each Foundry answer, which shows the model, latency and token usage.

Here's the flow for this lab:

- **Collect your Azure key, endpoint and model name** from Foundry.
- **Paste one prompt** that connects your app to Foundry and adds the agent selector.
- **Test both agents** and read the Trace under each answer.
- **Ask Claude Code to push your code** to GitHub.

You never open a terminal in this lab. You paste prompts, and Claude Code does the rest.

---

## Table of Contents

- [Prerequisites](#prerequisites)
- [How Your App Talks to Foundry](#how-your-app-talks-to-foundry)
- [Step 1: Open Your Project](#step-1-open-your-project)
- [Step 2: Get Your Azure Key, Endpoint and Model Name](#step-2-get-your-azure-key-endpoint-and-model-name)
- [Step 3: Connect Foundry and Add the Agent Selector](#step-3-connect-foundry-and-add-the-agent-selector)
- [Step 4: Test Both Agents](#step-4-test-both-agents)
- [Step 5: Read the Trace Under Each Answer](#step-5-read-the-trace-under-each-answer)
- [Step 6: Push Your Code to GitHub](#step-6-push-your-code-to-github)
- [What You Learned in This Lab](#what-you-learned-in-this-lab)
- [Troubleshooting](#troubleshooting)

---

## Prerequisites

✅ **Lab 3.3 done.** You have a working agent in Azure AI Foundry. If you finished the multi-agent workflow in [Lab 4.3](../../week-4/multiagent-workflow-azure-aifoundary/Readme.md), you can use that instead.

✅ **Your `contract-review-app`** still works with your n8n workflow ([Lab 4.1](../../week-4/4.1-n8n-rag-multiagent/Readme.md)). This lab adds to it, so the n8n path must keep working.

✅ **Claude Code Desktop** installed and signed in.

✅ **Your app is on GitHub.** You pushed it in [Lab 1.4](../../week-1/1.4-push-code-to-github/Readme.md), so Claude Code can push this lab's changes too.

> Both ends of the bridge need to exist before this lab makes sense: the app (Labs 1 to 4.1) and the Foundry agent (Lab 3.3). This lab is the final connection.

---

## How Your App Talks to Foundry

With n8n, connecting the app was easy: n8n gave you a webhook URL and `app.js` called it. Foundry works the same way, with one addition: every call must carry your API key.

**Frontend → Foundry model (using the API key)**

The frontend sends the question, plus the text of your uploaded PDF, straight to your Azure endpoint with your API key, and shows the answer that comes back. There is no server in the middle. Claude Code writes this connection for you.

> **Why the model and not the agent?** The Foundry agent API needs an Azure sign-in and can't be called with only an API key. So the app calls the same model your agent uses, with the same JSON answer format.

> **Keep your key private.** The key lives in a small config file inside your app folder, which Claude Code keeps out of GitHub. Never paste your key into a file you push.

---

## Step 1: Open Your Project

Open **Claude Code Desktop** and load your `contract-review-app` folder.

![Claude Code Desktop with the contract-review-app folder selected](./image/open-project.png)

---

## Step 2: Get Your Azure Key, Endpoint and Model Name

**What you're doing:** Collecting the three values your app needs: `AZURE_API_KEY`, `AZURE_OPENAI_ENDPOINT` and `AZURE_MODEL`.

**Why this matters:** The key proves your app may call Azure, the endpoint says where to send the request, and the model name says which model answers.

**Action items:**
1. Open the [Azure AI Foundry](https://ai.azure.com) dashboard and go to your project. You land on the **Home** page.
2. Find the **API key** box in the middle of the page and click the copy icon next to it. This is your `AZURE_API_KEY`.

![Home page showing the API key box with its copy icon](./image/api-key.png)

3. `AZURE_MODEL` is the model you selected when you set up your agent in [Lab 3.3](../3.3-azureaifoundary-agent/Readme.md). To find its name, open **Models + endpoints** in the left menu and click that model deployment. Copy its **deployment name** (for example `gpt-4.1-2`). This is your `AZURE_MODEL`.
4. Build your `AZURE_OPENAI_ENDPOINT` from your resource name: `https://<resource>.openai.azure.com/openai/v1`. The resource name is the first part of the **Endpoint** shown on the Home page or the deployment page.

![View endpoint window showing the Agent ID and Endpoint](./image/agent-endpoint.png)

5. Keep all three values handy. You'll paste them at the top of the prompt in the next step.

> Treat the key like a password. Never paste it into `app.js`, `index.html`, or anything you push to GitHub.

**Output:** Your `AZURE_API_KEY`, `AZURE_OPENAI_ENDPOINT` and `AZURE_MODEL`, ready to use.

---

## Step 3: Connect Foundry and Add the Agent Selector

**What you're doing:** Asking Claude Code to connect your app to Foundry, add an **Answer with** dropdown, and save which agent answered.

**Why this matters:** This one prompt builds the whole feature: the Foundry call, the selector, the Trace and the Supabase column. Your n8n path stays as it is.

**Action items:**
1. Before you send the prompt below, replace the three values at the top of it with your own: `AZURE_API_KEY`, `AZURE_OPENAI_ENDPOINT` and `AZURE_MODEL`. Then paste the prompt into Claude Code. Claude Code saves them only in `foundry-config.js`, which stays out of GitHub.

```
VALUES TO REPLACE (put these only in the git-ignored foundry-config.js; never in app.js, index.html or any committed file):
AZURE_API_KEY = <your key>
AZURE_OPENAI_ENDPOINT = https://<resource>.openai.azure.com/openai/v1
AZURE_MODEL = <model deployment name, e.g. gpt-4.1-2>

Add Azure Foundry as a second chat agent in my contract-review-app (vanilla JS: index.html, styles.css, app.js, history.js, config.js, supabase.js). It already has an n8n chat webhook and Supabase saving to chat_messages. Do NOT change the n8n call path. Call Foundry straight from the browser with the API key: no backend, no sign-in, no az CLI.

CONFIG (key must appear in no other file)
- Git-ignored foundry-config.js defining window.FOUNDRY_CONFIG = {AZURE_API_KEY, AZURE_OPENAI_ENDPOINT, AZURE_MODEL} with the values above, plus a committed foundry-config.example.js with empty values. Load it before app.js. Add it to .gitignore.

FACTS (don't rediscover)
- The Foundry agent API needs Entra sign-in, so "Foundry Agent" = the model deployment on the Azure OpenAI endpoint. The endpoint allows browser CORS.
- The model only knows the contract if its text is sent with every question.

BUILD
1. Call: POST {endpoint}/responses, headers Content-Type + api-key, body {model, instructions, input}. Read the answer from output[] items of type "message" -> content[].text (don't assume output_text). Instruct it to reply with ONLY JSON {"response","citation":[],"reasoning"}, citations like "Page N: <quote>". Parse it (also inside ``` fences); plain text becomes response with empty citation/reasoning.
2. Contract text: extract the uploaded PDF in-browser with pdf.js 3.11.174 from cdnjs (lazy-load, set workerSrc) as "[Page N]\n<text>", cached per file; send "CONTRACT TEXT:\n...\n\nQUESTION: ...". No PDF: question alone.
3. UI: an "Answer with" dropdown above the input ("n8n Agent" default, "Foundry Agent") in the app's existing style. Under it, shown only for Foundry, a note that it reads the uploaded PDF's text and answers without contract context if none. Each answer shows an agent label; Foundry answers add a collapsible "Trace": model, HTTP status, latency, "Contract text: N pages, N chars" or "none sent", tokens, response id, request id. Use textContent, never innerHTML.
4. Enabling: Foundry chat is enabled whenever configured, with or without a PDF. n8n chat stays disabled until its indexing succeeds. Foundry must NOT depend on n8n: with Foundry selected, upload skips n8n ingest entirely (just load/preview the PDF); if the user later switches to n8n, run the existing ingest then. An n8n ingest failure must never block or clear the PDF for Foundry.
5. Errors: "Couldn't reach the Foundry agent. Foundry returned HTTP <status>." with a Retry button that reuses the same agent and question. Never fail silently; save nothing on failure.
6. Supabase (use the connector, no SQL for me): inspect chat_messages first. If there is no agent column, add `agent text not null default 'n8n' check (agent in ('n8n','foundry'))`; if it exists, leave it. Save the agent with each exchange, add it to the selects in app.js and history.js, and show the label in history.

PITFALLS
- Add ?v=N to every changed script tag in index.html and tell me to hard-refresh.
- No python http.server (macOS blocks the Desktop folder); use a node static server. Test in the in-app browser; if it refuses localhost, use jsdom. Either way stub n8n and Supabase so nothing real is written, keep Azure real, and say whether it was a real-browser test.

VERIFY BEFORE "DONE" (use a real text PDF)
- Foundry + PDF: "what is the name of this contract?" answers from the PDF, the Trace shows the contract text was sent, and there were no n8n calls. "I can't see the contract" = failed.
- Foundry with no PDF; wrong key (friendly error with the status, nothing saved, Retry works); n8n disabled until indexed.
- Confirm foundry-config.js is git-ignored and the key appears in no tracked file. Delete any test rows you add (leave pre-existing rows).
- Don't ask me to use a terminal. End with what changed and what you couldn't verify.
```

![image](./image/5.png)

2. Open `index.html` in your browser and hard-refresh it. You should see the **Answer with** dropdown above the chat input.

![The Answer with dropdown above the chat input, set to n8n Agent](./image/agent-selector.png)

**Output:** An app that sends each question to the agent the user picks.

> If the test fails, tell Claude Code what you see and let it fix it. Common causes are in [Troubleshooting](#troubleshooting).

---

## Step 4: Test Both Agents

**Test 1: n8n Agent still works**

Upload a contract, keep **n8n Agent** selected, and ask:
> What is the termination date in this contract?

You should get the same kind of answer as before, labelled **n8n Agent**.

![The expanded Trace under a Foundry answer](./image/foundry-trace.png)

**Test 2: Foundry Agent answers from your PDF**

Switch the dropdown to **Foundry Agent** and ask:
> What is the name of this contract?

You should get an answer labelled **Foundry Agent**, with a citation starting "Page N:".

![A Foundry Agent answer with its citation and Trace](./image/foundry-answer.png)

---

## Step 5: Read the Trace Under Each Answer

Every Foundry answer has a collapsible **Trace** under it. Click it to see what happened behind the scenes:

- **Model** and **HTTP status**
- **Latency** (how long the call took)
- **Contract pages and characters** sent to the model
- **Token usage**
- **Response id** and **request id**

> A **token** is roughly a word or a piece of a word that the AI processes. The more tokens, the more it costs.

---

## Step 6: Push Your Code to GitHub

**What you're doing:** Saving this lab's changes to your GitHub repository.

**Why this matters:** Your app now has a Foundry connection, an agent selector, and a new database column. Pushing keeps a safe copy and a history of what changed.

**Action items:**
1. In Claude Code, paste this prompt:

```
Commit all the changes from this lab and push them directly to the main
branch of my GitHub repository. Do not create a new branch or a pull
request. Use a clear commit message. Make sure foundry-config.js and any file
containing my API key are NOT committed (check .gitignore first and tell me
if anything sensitive was about to be pushed). Do it all yourself and tell me
when the push is done.
```

2. Open your repository on GitHub and confirm `foundry-config.example.js` is there, and that `foundry-config.js` (the file with your real key) is **not**.

**Output:** Your app, Foundry connection and selector are saved on GitHub, and your key is not.

---

## What You Learned in This Lab

| Concept | What it means | Why it matters |
|---|---|---|
| **Direct API call** | The app sends the question and the contract text straight to your Azure endpoint with your key | The fewest moving parts: no server to build or keep running |
| **Endpoint + key + model** | `AZURE_OPENAI_ENDPOINT` says where to call, `AZURE_API_KEY` proves you may, `AZURE_MODEL` says which model answers | The same three values connect any app to an Azure model |
| **One contract, many agents** | Both agents return `{ response, citation, reasoning }` | The frontend doesn't care who answered, so adding a third agent later means one new option |
| **Agent selection** | The user picks which agent handles each question | You can compare agents on the same question, in the same app |
| **Trace** | Each Foundry answer shows its model, status, latency and token usage | You can monitor real usage and catch problems early |

---

## Troubleshooting

Check here before asking for help.

**`401 Unauthorized` or `403 Forbidden` from Foundry**

The key is wrong or expired. Copy `AZURE_API_KEY` again from the Foundry **Home** page, paste it into `foundry-config.js`, and hard-refresh the app.

---

**`404 Not Found`**

The endpoint or model name is wrong. Check that `AZURE_OPENAI_ENDPOINT` ends with `/openai/v1` and that `AZURE_MODEL` is your deployment name exactly. Fix them in `foundry-config.js`.

---

**The browser says the request was blocked (CORS)**

Browsers only allow a page to call another site if that site allows it. Claude Code will stop and tell you if this happens, instead of adding a backend. If it does, this lab's direct connection can't work with your endpoint as it is, so ask your mentor how to proceed.

---

**The app says "Couldn't reach the Foundry agent"**

The message includes the HTTP status Foundry returned. Click **Retry** first. If it keeps failing, ask Claude Code: *"The Foundry call fails with this status. Check foundry-config.js and tell me what is wrong."*

---

**Foundry answers without using my contract**

Upload the PDF first, then ask. With no PDF, Foundry answers without contract context. Check that the Trace shows contract pages and characters greater than zero.
