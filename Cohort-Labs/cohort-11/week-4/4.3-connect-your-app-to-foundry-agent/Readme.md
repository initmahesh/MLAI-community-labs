# Lab 4.3: Add Your Foundry Agent to the App and Choose Who Answers

![Lab 4.3 banner: the contract-review-app sends each question to the n8n Agent or the Foundry Agent, chosen by the user](./image/banner.svg)

## Table of Contents

- [Prerequisites](#prerequisites)
- [How Your App Talks to Foundry](#how-your-app-talks-to-foundry)
- [Step 1: Open Your Project](#step-1-open-your-project)
- [Step 2: Get Your Azure Key and Agent Endpoint](#step-2-get-your-azure-key-and-agent-endpoint)
- [Step 3: Connect Foundry and Add the Agent Selector](#step-3-connect-foundry-and-add-the-agent-selector)
- [Step 4: Test Both Agents](#step-4-test-both-agents)
- [Step 5: Read the Trace Under Each Answer](#step-5-read-the-trace-under-each-answer)
- [Step 6: Push Your Code to GitHub](#step-6-push-your-code-to-github)
- [What You Learned in This Lab](#what-you-learned-in-this-lab)
- [Troubleshooting](#troubleshooting)

---

## Overview

Your `contract-review-app` has only ever talked to one agent: the n8n workflow you built in Weeks 1, 2 and 4. But in [Lab 4.2](../4.2-azureaifoundary-agent/Readme.md) you built a second agent inside Azure AI Foundry, and right now it has no way to reach your app. Two brains, one app, no connection between them.

In this lab you'll build that connection and add an **agent selector** to the chat, so the user decides which agent answers each question. Then you'll read the **Trace** under each Foundry answer, which shows the agent, latency and token usage.

Here's the flow for this lab:

- **Collect your Azure key and agent endpoint** from Foundry.
- **Paste one prompt** that connects your app to Foundry and adds the agent selector.
- **Test both agents** and read the Trace under each answer.
- **Ask Claude Code to push your code** to GitHub.

You never open a terminal in this lab. You paste prompts, and Claude Code does the rest.

---

## Prerequisites

✅ **Lab 4.2 done.** You have a working agent in Azure AI Foundry. If you finished the [multi-agent workflow](../multiagent-workflow-azure-aifoundary/Readme.md), you can use that instead.

✅ **Your `contract-review-app`** still works with your n8n workflow ([Lab 4.1](../4.1-n8n-rag-multiagent/Readme.md)). This lab adds to it, so the n8n path must keep working.

✅ **Claude Code Desktop** installed and signed in.

✅ **Your app is on GitHub.** You pushed it in [Lab 1.4](../../week-1/1.4-push-code-to-github/Readme.md), so Claude Code can push this lab's changes too.

> Both ends of the bridge need to exist before this lab makes sense: the app (Labs 1 to 4.1) and the Foundry agent (Lab 4.2). This lab is the final connection.

---

## How Your App Talks to Foundry

With n8n, connecting the app was easy: n8n gave you a webhook URL and `app.js` called it. Foundry works the same way, with one addition: every call must carry your API key.

**Frontend → Foundry agent endpoint (using the API key)**

The frontend sends the question, plus the text of your uploaded PDF, straight to your agent's endpoint with your API key, and shows the answer that comes back. There is no server in the middle. Claude Code writes this connection for you.

> **Why the agent endpoint?** Each Foundry agent has its own endpoint that accepts your API key and runs the agent with its own instructions. Calling it (and not the model behind it) means every question is a real agent run that you can see in Foundry's **Traces** tab.

> **Keep your key private.** The key lives in a small config file inside your app folder, which Claude Code keeps out of GitHub. Never paste your key into a file you push.

---

## Step 1: Open Your Project

Open **Claude Code Desktop** and load your `contract-review-app` folder.

![Claude Code Desktop with the contract-review-app folder selected](./image/open-project.png)

---

## Step 2: Get Your Azure Key and Agent Endpoint

**What you're doing:** Collecting the two values your app needs: `AZURE_API_KEY` and `AZURE_AGENT_ENDPOINT`.

**Why this matters:** The key proves your app may call Azure, and the agent endpoint sends the request to your agent itself, so each question is a real agent run you can see in Foundry.

**Action items:**
1. Open the [Azure AI Foundry](https://ai.azure.com) dashboard and go to your project. You land on the **Home** page.
2. Find the **API key** box in the middle of the page and click the copy icon next to it. This is your `AZURE_API_KEY`.

![Home page showing the API key box with its copy icon](./image/api-key.png)

3. Click **Agents** in the left menu and open the agent you built in [Lab 4.2](../4.2-azureaifoundary-agent/Readme.md). Find its **Endpoint** (the agent endpoint). It follows this pattern, and the full value is your `AZURE_AGENT_ENDPOINT`:

```
https://<resource>.services.ai.azure.com/api/projects/<project>/agents/<agent-name>/endpoint/protocols/openai
```

![View endpoint window showing the Agent ID and Endpoint](./image/agent-endpoint.png)

> This is **not** the `openai.azure.com` URL and **not** the project URL ending in `/openai/v1`. Those point at a model, not at your agent, so your agent would never run and you would see no traces. Do not add anything to the end of the endpoint.

4. Keep both values handy. You'll paste them at the top of the prompt in the next step.

> Treat the key like a password. Never paste it into `app.js`, `index.html`, or anything you push to GitHub.

**Output:** Your `AZURE_API_KEY` and `AZURE_AGENT_ENDPOINT`, ready to use.

---

## Step 3: Connect Foundry and Add the Agent Selector

**What you're doing:** Asking Claude Code to connect your app to Foundry, add an **Answer with** dropdown, and save which agent answered.

**Why this matters:** This one prompt builds the whole feature: the Foundry call, the selector, the Trace and the Supabase column. Your n8n path stays as it is.

**Action items:**
1. Before you send the prompt below, fill in the two values at the top of it:
   - Replace `<your key>` with your `AZURE_API_KEY`.
   - In `AZURE_AGENT_ENDPOINT`, replace `https://<resource>.services.ai.azure.com/api/projects/<project>` with `AGENT_END_POINT` and `<agent-name>` with your agents name.
2. Paste the prompt into Claude Code. Claude Code saves the values only in `foundry-config.js`, which stays out of GitHub.

```
My Foundry values (save these only in the git-ignored foundry-config.js; never in app.js, index.html or any committed file):
AZURE_API_KEY = <your key>
AZURE_AGENT_ENDPOINT = https://<resource>.services.ai.azure.com/api/projects/<project>/agents/<agent-name>/endpoint/protocols/openai

Add Azure Foundry as a second chat agent in my contract-review-app (vanilla JS: index.html, styles.css, app.js, history.js, config.js, supabase.js). It already has an n8n chat webhook and Supabase saving to chat_messages. Do NOT change the n8n call path. Call Foundry straight from the browser with the API key: no backend, no sign-in, no az CLI.

CONFIG (key must appear in no other file)
- Git-ignored foundry-config.js defining window.FOUNDRY_CONFIG = {AZURE_API_KEY, AZURE_AGENT_ENDPOINT} with the values above, plus a committed foundry-config.example.js with empty values. Load it before app.js. Add it to .gitignore.

FACTS (don't rediscover)
- "Foundry Agent" = my real Foundry agent, called through its agent endpoint with the api-key header. The endpoint already routes to the agent, so send NO model, NO instructions and NO agent_reference. Do not append anything to AZURE_AGENT_ENDPOINT except /responses.
- Do NOT use an openai.azure.com URL or a services.ai.azure.com/.../openai/v1 URL (they hit a model, not the agent, and fail with DeploymentNotFound or "Missing required parameter: model"). Do NOT use Entra / az login / Bearer tokens.
- Use api-version=2025-05-15-preview as a query parameter. Other versions fail with "API version not supported".
- The agent only knows the contract if its text is sent with every question.

BUILD
1. Call: POST {AZURE_AGENT_ENDPOINT}/responses?api-version=2025-05-15-preview, headers Content-Type: application/json + api-key, body {"input":[{"role":"user","content":"<combined text>"}]}. Read the answer from output[] items of type "message" -> content[] items of type "output_text" -> text (use output_text if present). The agent's own instructions define its answer format: parse JSON {"response","citation":[],"reasoning"} if it returns that (also inside ``` fences); plain text becomes response with empty citation/reasoning.
2. Contract text: extract the uploaded PDF in-browser with pdf.js 3.11.174 from cdnjs (lazy-load, set workerSrc) as "[Page N]\n<text>", cached per file; send "CONTRACT TEXT:\n...\n\nQUESTION: ...". No PDF: question alone.
3. UI: an "Answer with" dropdown above the input ("n8n Agent" default, "Foundry Agent") in the app's existing style. Under it, shown only for Foundry, a note that it reads the uploaded PDF's text and answers without contract context if none. Each answer shows an agent label; Foundry answers add a collapsible "Trace": agent name (parsed from the endpoint URL), HTTP status, latency, "Contract text: N pages, N chars" or "none sent", tokens, response id, request id. Use textContent, never innerHTML.
4. Enabling: Foundry chat is enabled whenever configured, with or without a PDF. n8n chat stays disabled until its indexing succeeds. Foundry must NOT depend on n8n: with Foundry selected, upload skips n8n ingest entirely (just load/preview the PDF); if the user later switches to n8n, run the existing ingest then. An n8n ingest failure must never block or clear the PDF for Foundry.
5. Errors: "Couldn't reach the Foundry agent. Foundry returned HTTP <status>." with a Retry button that reuses the same agent and question. Never fail silently; save nothing on failure.
6. Supabase (use the connector, no SQL for me): inspect chat_messages first. If there is no agent column, add `agent text not null default 'n8n' check (agent in ('n8n','foundry'))`; if it exists, leave it. Save the agent with each exchange, add it to the selects in app.js and history.js, and show the label in history.

PITFALLS
- Add ?v=N to every changed script tag in index.html and tell me to hard-refresh.
- No python http.server (macOS blocks the Desktop folder); use a node static server. Test in the in-app browser; if it refuses localhost, use jsdom. Either way stub n8n and Supabase so nothing real is written, keep Azure real, and say whether it was a real-browser test.

VERIFY BEFORE "DONE" (use a real text PDF)
- Foundry + PDF: "what is the name of this contract?" answers from the PDF, the Trace shows the contract text was sent, and there were no n8n calls. "I can't see the contract" = failed.
- Foundry with no PDF; wrong key (friendly error with the status, nothing saved, Retry works); n8n disabled until indexed.
- If the browser blocks the call (CORS), stop and tell me. Do not add a backend or switch to a model endpoint.
- Confirm foundry-config.js is git-ignored and the key appears in no tracked file. Delete any test rows you add (leave pre-existing rows).
- Don't ask me to use a terminal. End with what changed and what you couldn't verify.
```

![The prompt pasted into Claude Code and running](./image/paste-prompt.png)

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

- **Agent name** and **HTTP status**
- **Latency** (how long the call took)
- **Contract pages and characters** sent to the agent
- **Token usage**
- **Response id** and **request id**

> A **token** is roughly a word or a piece of a word that the AI processes. The more tokens, the more it costs.

**See the same run inside Foundry**

Because the app calls your real agent, each question is also an agent run in Foundry. Open [ai.azure.com](https://ai.azure.com), go to **Agents**, open your agent and click **Traces** to see the run with its latency and token usage. If the tab is empty, connect an **Application Insights** resource to your project first (Foundry offers this on the Traces tab), ask another question, and give it a minute or two.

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
| **Direct agent call** | The app sends the question and the contract text straight to your agent's endpoint with your key | The fewest moving parts, and every question is a real agent run |
| **Agent endpoint + key** | `AZURE_AGENT_ENDPOINT` says which agent to call, `AZURE_API_KEY` proves you may | The same two values connect any app to a Foundry agent |
| **One contract, many agents** | Both agents return `{ response, citation, reasoning }` | The frontend doesn't care who answered, so adding a third agent later means one new option |
| **Agent selection** | The user picks which agent handles each question | You can compare agents on the same question, in the same app |
| **Trace** | Each Foundry answer shows its agent, status, latency and token usage | You can monitor real usage and catch problems early |

---

## Troubleshooting

Check here before asking for help.

**`401 Unauthorized` or `403 Forbidden` from Foundry**

The key is wrong or expired, or it is from a different Foundry project than your agent. Copy `AZURE_API_KEY` again from the **Home** page of the project that holds your agent, paste it into `foundry-config.js`, and hard-refresh the app.

---

**`404 Not Found`**

The agent name in the endpoint is wrong. Check that `AZURE_AGENT_ENDPOINT` ends with `/agents/<agent-name>/endpoint/protocols/openai` and that the name matches your agent in **Agents** exactly. Fix it in `foundry-config.js`.

---

**`400` with "API version not supported", "Missing required parameter: model" or a deployment error**

The app is using the wrong endpoint or API version. Tell Claude Code: *"Use AZURE_AGENT_ENDPOINT with /responses and api-version=2025-05-15-preview, and send no model."*

---

**The browser says the request was blocked (CORS)**

Browsers only allow a page to call another site if that site allows it. Claude Code will stop and tell you if this happens, instead of adding a backend. If it does, this lab's direct connection can't work with your endpoint as it is, so ask your mentor how to proceed.

---

**The app says "Couldn't reach the Foundry agent"**

The message includes the HTTP status Foundry returned. Click **Retry** first. If it keeps failing, ask Claude Code: *"The Foundry call fails with this status. Check foundry-config.js and tell me what is wrong."*

---

**Foundry answers without using my contract**

Upload the PDF first, then ask. With no PDF, Foundry answers without contract context. Check that the Trace shows contract pages and characters greater than zero.
