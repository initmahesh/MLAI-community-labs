# Lab 4.2.2: Add Your Foundry Agent to the App and Choose Who Answers

![Lab 4.2.2 banner: the contract-review-app sends each question to the n8n Agent or the Foundry Agent, chosen by the user](./image/banner.svg)

## Table of Contents

- [Prerequisites](#prerequisites)
- [How Your App Talks to Foundry](#how-your-app-talks-to-foundry)
- [Step 1: Open Your Project](#step-1-open-your-project)
- [Step 2: Upgrade the App's UI First](#step-2-upgrade-the-apps-ui-first)
- [Step 3: Get Your Azure Key and Agent Endpoint](#step-3-get-your-azure-key-and-agent-endpoint)
- [Step 4: Connect Foundry and Add the Agent Selector](#step-4-connect-foundry-and-add-the-agent-selector)
- [Step 5: Test Both Agents and the Airtable Export](#step-5-test-both-agents-and-the-airtable-export)
- [Step 6: Read the Trace Under Each Answer](#step-6-read-the-trace-under-each-answer)
- [Step 7: Push Your Code to GitHub](#step-7-push-your-code-to-github)
- [What You Learned in This Lab](#what-you-learned-in-this-lab)
- [Troubleshooting](#troubleshooting)

---

## Overview

Your `contract-review-app` has only ever talked to one agent: the n8n workflow you built in Weeks 1, 2 and 4. But in [Lab 4.2.1](../4.2.1-azureaifoundary-agent/Readme.md) you built a second agent inside Azure AI Foundry, and right now it has no way to reach your app. Two brains, one app, no connection between them.

In this lab you'll build that connection and add an **agent selector** to the chat, so the user decides which agent answers each question. Then you'll read the **Trace** under each Foundry answer, which shows the agent, latency and token usage.

Here's the flow for this lab:

- **Upgrade the app's UI first** with a contract analysis view (key terms, risks, AI reasoning).
- **Collect your Azure key and agent endpoint** from Foundry.
- **Paste one prompt** that connects your app to Foundry, adds the agent selector and wires **Export To Airtable** through your Foundry agent.
- **Test both agents**, the Airtable export, and read the Trace under each answer.
- **Ask Claude Code to push your code** to GitHub.

You never open a terminal in this lab. You paste prompts, and Claude Code does the rest.

---

## Prerequisites

✅ **Lab 4.2.1 done.** You have a working agent in Azure AI Foundry. If you finished the [multi-agent workflow](../../multiagent-workflow-azure-aifoundary/Readme.md), you can use that instead.

✅ **Your `contract-review-app`** still works with your n8n workflow ([Lab 4.1](../../4.1-n8n-rag-multiagent/Readme.md)). This lab adds to it, so the n8n path must keep working.

✅ **Claude Code Desktop** installed and signed in.

✅ **Your app is on GitHub.** You pushed it in [Lab 1.4](../../../week-1/1.4-push-code-to-github/Readme.md), so Claude Code can push this lab's changes too.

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

## Step 2: Upgrade the App's UI First

**What you're doing:** Before connecting Foundry, we first upgrade the app's screen so it can show more than a chat: the key legal terms found in a contract, the risks, and the AI's reasoning behind each one.

**Why this matters:** Foundry's answers are only useful if the app has somewhere to show them. Building the screen first, with sample data, lets you see and check the design on its own. Then the Foundry step only has to swap the sample data for real answers.

**What you'll get** (all on the same single page, right after you upload a PDF):
- The **PDF on the left**, with page controls, zoom and search. Clauses are highlighted in yellow when you jump to them.
- On the right, three tabs: **Chat** (exactly as it works today), **Key Legal Terms** and **Risk Analysis**.
- A **Review Contract** button that opens a two-step wizard (pick key terms, pick a playbook), then fills in the tabs.
- Page chips, a pin icon and citations that jump the PDF to the clause. A sparkle icon opens an **Original AI Reasoning** panel with the answer, reasoning, citations, consequences and solution.
- **Export To Airtable** is shown but disabled for now. We wire it in Step 4.

> Everything in the two analysis tabs is **sample data** for now, clearly labelled "Sample analysis". Nothing here calls an AI yet.

**Action items:**
1. Make sure your app still works (upload, preview, n8n chat).
2. Paste this prompt into Claude Code:

```
Enhance this app with a contract analysis view, on the SAME single page it already has. There is NO separate home page, NO contract list and NO "Contract Vault": the app keeps opening on the current upload page (drop zone, then PDF on the left and chat on the right). If a vault/list page, an Upload Documents dialog or a contracts table already exists from an earlier attempt, remove it and restore the direct upload page. Vanilla HTML/CSS/JS only: no framework, no npm, no build step.

EXISTING APP
First read all the files in this folder (index.html, styles.css, app.js and any others such as config.js, foundry-config.js, supabase.js, history.js) to understand the behaviour that must keep working: PDF upload and preview, chat panel, n8n ingest + chat webhooks, "Answer with" selector and Foundry call if present, citations, Download Responses, chat history and Supabase saving. Build on these files in place; keep that logic working exactly as it is.

THE PAGE
1. Before upload: the original drop zone, exactly as it was ("Drop a PDF contract here", Choose PDF). One contract at a time. "Upload new PDF" in the top bar still replaces it.
2. After upload: the same two-column layout as today. The PDF stays on the left. The right panel gets a tab bar with three tabs: "Chat" (the current chat, default and unchanged), "Key Legal Terms" and "Risk Analysis". Switching tabs must not clear the chat or lose its scroll position.
3. PDF viewer with page tools: previous/next page, a "Pg No." box with Go, zoom -, % and +, and a text-search icon. Render the PDF with pdf.js (canvas + text layer, one page at a time or a scrolling stack), NOT the browser's iframe viewer, because highlighting needs the text layer. Highlighting must really work: find the clause/citation text in the page's text layer (normalise whitespace, case and hyphenation, fall back to the longest matching phrase) and mark it in yellow. See PDF.JS MUST LOAD below.
4. The "Key Legal Terms" and "Risk Analysis" tabs start with an empty state: one sentence and a "Review Contract" button. Clicking it opens the wizard below. After the wizard, show a short "Analysing..." state, then fill both tabs. Later visits show the results directly. Uploading a new PDF clears them.

THE WIZARD (modal, opens from "Review Contract")
- Header "Review Contract" with the file name on the right and a close X. Step indicator: (1) "Key Legal Terms", (2) "Choose Playbook".
- Step 1: blue info banner ("Choose the key legal terms you want extracted from the contract. All terms are on by default."), a Contract type select, then two columns: left a categories search box and a list of categories with "x/y" counts (Term & Renewal, Termination, Payment, Liability & Risk, General Provisions); right the selected category's terms with checkboxes and an "Enable all the key terms" toggle. Footer: Cancel, Continue.
- Step 2: info banner explaining a playbook is the company's standard terms the AI reviews against, Contract type + Playbook selects, a clause list with search on the left, the selected clause's standard wording on the right. Footer: Back, Start Analysis.
- Focus trap, Esc closes, only checked terms appear in the results.

KEY LEGAL TERMS TAB
- Buttons: Export As Excel, Export To Airtable, Manage Key Terms, Generate Summary (for now Export To Airtable is disabled with the tooltip "Connected in the next step"; Export As Excel may download a real CSV of the terms).
- A "Search key terms..." input and an accordion list. Collapsed card: term name and its value ("Option Years | Yes"). Expanded: CLAUSE VALUE, PAGE NUMBER chips, an Edit link and a "View Justification" button. Clicking a page chip jumps the PDF to that page and highlights the clause (yellow). "View Justification" opens the reasoning drawer.

RISK ANALYSIS TAB
- A "View Playbook" button (opens the playbook step read-only), a "Search by key term..." input, filter chips "Risk N" (red) and "Favourable N" (green) that filter the list, and an accordion. Each item: title and a Risk/Favourable badge; expanded: a topic pill, a short explanation, and two round icon buttons: a pin (jump to the page and highlight) and a sparkle (opens the reasoning drawer).

ORIGINAL AI REASONING DRAWER
- Slides in from the right over the right panel, back arrow, title "Original AI Reasoning", "Created on" timestamp, an "Edit AI Reasoning" outline button, a row with an "AI Reasoning" tag, the document name and "Clause: <name>". Then stacked cards: Answer (blue tag), an "AI GENERATED" label, Reasoning (red tag), Citations (green tag, "Page N: ..."), Consequences (red tag), Solution (green tag). Clicking a citation jumps the PDF and highlights it. Esc and the back arrow close it.

DATA (no backend yet, Foundry comes next)
- Put ALL analysis content in one file, analysis-data.js (window.ANALYSIS_DATA): the term categories and terms, the playbooks and clause list, sample key terms (name, value, pages[], justification), and sample risk items (title, status "risk"|"favourable", topic, explanation, page, reasoning, citations[], consequences, solution). Use realistic contract wording. Header comment: "Sample data. Replace this with the Foundry agent's JSON in the next step." Expose one function getAnalysis(selectedTerms, playbook) that returns it, so the Foundry step only has to swap that function.
- Show a small "Sample analysis" label near the tabs. Never present this as real AI output.
- Nothing is stored beyond the current session (no IndexedDB, no new Supabase tables).

DESIGN
- Keep the app's existing look: its colour tokens, Inter font, buttons and radius in styles.css, and its existing top bar. Clean, spacious legal-workspace feel: white cards on a light grey page, soft borders, blue primary buttons, red/green status badges.
- Polished states everywhere: hover, focus ring, disabled, empty, loading, error. Keyboard accessible (tabs, accordion, modal focus trap, drawer, Esc). Layout holds from 1280px wide down to a tablet width; both columns scroll independently as today.
- Use textContent, never innerHTML, for anything that comes from a file name or data.

DO NOT BREAK
- n8n ingest and chat paths, config.js and any foundry-config.js, Supabase saving and history, Download Responses. The Chat tab must behave exactly as the current chat panel does. No backend, no terminal step, no new dependency (pdf.js from cdnjs is fine).
- Add ?v=N to every changed script and stylesheet tag in index.html and tell me to hard-refresh.

PDF.JS MUST LOAD (a previous attempt showed "This PDF could not be displayed with pdf.js. Showing the browser's viewer instead", which also disabled highlighting; that must not happen)
- The app is opened by double-clicking index.html (file://) as well as from a static server, so it must work in both. Use the classic (non-module) build pdf.js 3.11.174 from cdnjs: pdf.min.js and pdf.worker.min.js. Load pdf.min.js with a normal script tag (or lazy-load it and await it before first use).
- Workers often fail on file:// and from a CDN origin. Do not rely on workerSrc pointing at the CDN URL alone. Fetch pdf.worker.min.js as text, create a Blob URL and set pdfjsLib.GlobalWorkerOptions.workerSrc to it; if that fetch fails, fall back to a worker-less run (pdfjsLib.disableWorker / a Blob worker that importScripts the CDN URL) before giving up.
- Read the file with file.arrayBuffer() and pass {data: new Uint8Array(buf)} to getDocument. Never pass a blob: or file: URL. Keep the document object in memory for page jumps, zoom and highlight.
- Log the real error to the console when loading fails and show it in the status line. Only if every method fails, fall back to the iframe viewer, and then say plainly "Highlighting is unavailable" once, in a muted note, not a red error banner. Page jumps must still work in the fallback.
- Add pdf.js to the Content-Security-Policy / script tags if the page has any restrictions.

PITFALLS
- No python http.server (macOS blocks the Desktop folder); use a node static server. Test in the in-app browser; stub n8n and Supabase so nothing real is written.

VERIFY BEFORE "DONE" (use a real text PDF)
- The app opens straight on the drop zone, with no vault page anywhere. Upload a PDF: it previews and the three tabs appear.
- Chat tab: a question still gets an answer (stubbed n8n is fine), and switching tabs and back keeps the conversation.
- Review Contract: wizard step 1 to 2 to Analysing to results; unchecked terms are left out; Esc and Cancel close it.
- pdf.js loads and renders the PDF both from a node static server AND when index.html is opened directly from the file system, with no "could not be displayed with pdf.js" message and nothing red in the console. Check the console for worker errors.
- Page chip, pin icon and citation all jump the PDF AND highlight the clause text in yellow (a toast saying highlighting isn't available means it failed). Sparkle and View Justification open the drawer, Esc closes it. Risk/Favourable chips filter the list. Uploading a new PDF clears the analysis.
- Take a screenshot of each state yourself and check layout, spacing and alignment; fix anything that looks off or cramped.
- Say what you could not verify. End with a list of the files you changed.
```

3. Hard-refresh the app. Upload a PDF and click through the three tabs, the wizard and the reasoning panel.

**Output:** Your app has a Chat tab plus Key Legal Terms and Risk Analysis tabs, ready for real answers.

![The app with its Chat, Key Legal Terms and Risk Analysis tabs](./image/review-contract.png)

---

## Step 3: Get Your Azure Key and Agent Endpoint

**What you're doing:** Collecting the values your app needs: `AZURE_API_KEY` and `AZURE_AGENT_ENDPOINT`.

**Why this matters:** The key proves your app may call Azure, and the agent endpoint sends the request to your agent itself, so each question is a real agent run you can see in Foundry.

**Action items:**
1. Open the [Azure AI Foundry](https://ai.azure.com) dashboard and go to your project. You land on the **Home** page.
2. Find the **API key** box in the middle of the page and click the copy icon next to it. This is your `AZURE_API_KEY`.

![Home page showing the API key box with its copy icon](./image/api-key.png)

3. Click **Agents** in the left menu and open the agent you built in [Lab 4.2.1](../4.2.1-azureaifoundary-agent/Readme.md). Find its **Endpoint** (the agent endpoint). It follows this pattern, and the full value is your `AZURE_AGENT_ENDPOINT`:

```
https://<resource>.services.ai.azure.com/api/projects/<project>/agents/<agent-name>/endpoint/protocols/openai
```

![View endpoint window showing the Agent ID and Endpoint](./image/agent-endpoint.png)

> This is **not** the `openai.azure.com` URL and **not** the project URL ending in `/openai/v1`. Those point at a model, not at your agent, so your agent would never run and you would see no traces. Do not add anything to the end of the endpoint.

4. Keep both values handy. You'll paste them at the top of the prompt in the next step.

> **No Airtable values needed here.** Export To Airtable is done by your Foundry agent itself, using the **AirtableCRM** tool you added in [Lab 4.2.1](../4.2.1-azureaifoundary-agent/Readme.md) (your Airtable token, base and table are already set up there). Make sure that tool still works in the agent's Playground, and that your Airtable table still has exactly these columns: **Contract Name**, **Service Provider**, **Customer**, **Start Date**, **End Date**.

> Treat the key like a password. Never paste it into `app.js`, `index.html`, or anything you push to GitHub.

**Output:** Your `AZURE_API_KEY` and `AZURE_AGENT_ENDPOINT`, ready to use.

---

## Step 4: Connect Foundry and Add the Agent Selector

**What you're doing:** Asking Claude Code to connect your app to Foundry, add an **Answer with** dropdown, save which agent answered, and make **Export To Airtable** ask your Foundry agent to save the contract's five details to Airtable.

**Why this matters:** This one prompt builds the whole feature: the Foundry call, the selector, the Trace, the Airtable export and the Supabase column. Your n8n path and the new UI from Step 2 stay as they are.

**Action items:**
1. Before you send the prompt below, fill in the values at the top of it:
   - Replace `<your key>` with your `AZURE_API_KEY`.
   - In `AZURE_AGENT_ENDPOINT`, replace `https://<resource>.services.ai.azure.com/api/projects/<project>` with `AGENT_END_POINT` and `<agent-name>` with your agents name.
2. Paste the prompt into Claude Code. Claude Code saves the values only in `foundry-config.js`, which stays out of GitHub.

```
My Foundry values (save these only in the git-ignored foundry-config.js; never in app.js, index.html or any committed file):
AZURE_API_KEY = <your key>
AZURE_AGENT_ENDPOINT = https://<resource>.services.ai.azure.com/api/projects/<project>/agents/<agent-name>/endpoint/protocols/openai

Add Azure Foundry as a second chat agent in my contract-review-app (vanilla JS: index.html, styles.css, app.js, history.js, config.js, supabase.js). It already has an n8n chat webhook and Supabase saving to chat_messages. Do NOT change the n8n call path or the Chat / Key Legal Terms / Risk Analysis UI already built (only Export To Airtable changes, see BUILD 7). Call Foundry straight from the browser with the API key: no backend, no sign-in, no az CLI.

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
7. Export To Airtable (the button already in the Key Legal Terms tab; enable it only when a PDF is loaded and Foundry is configured). The Foundry agent does the Airtable saving itself with its own AirtableCRM tool (insertContractDetails); the app holds NO Airtable token, base ID or table ID and never calls api.airtable.com. On click, send the contract text to the Foundry agent (same call as a chat question, same agent) with this instruction: "Extract the contract name, service provider, customer, start date and end date (YYYY-MM-DD) from the contract text, then save them to Airtable using insertContractDetails with this body: {"records":[{"fields":{"Contract Name":"","Service Provider":"","Customer":"","Start Date":"","End Date":""}}],"typecast":true}. If a field isn't found, omit it instead of sending an empty string. Reply with the five values and the Airtable record ID." Show a loading state on the button, then a result card with the five values the agent reported and the Airtable record ID (parse recXXXXXXXXXXXXXX from the reply; if none, show the agent's reply as-is with a note that the save could not be confirmed). Disable the button while running so one click can never save twice. Errors: a friendly message with the HTTP status and Retry; never fail silently. Add the call to the Trace like any other Foundry call.

PITFALLS
- Add ?v=N to every changed script tag in index.html and tell me to hard-refresh.
- No python http.server (macOS blocks the Desktop folder); use a node static server. Test in the in-app browser; if it refuses localhost, use jsdom. Either way stub n8n and Supabase so nothing real is written, keep Azure real, and say whether it was a real-browser test.

VERIFY BEFORE "DONE" (use a real text PDF)
- Foundry + PDF: "what is the name of this contract?" answers from the PDF, the Trace shows the contract text was sent, and there were no n8n calls. "I can't see the contract" = failed.
- Foundry with no PDF; wrong key (friendly error with the status, nothing saved, Retry works); n8n disabled until indexed.
- If the browser blocks the call (CORS), stop and tell me. Do not add a backend or switch to a model endpoint.
- Export To Airtable with a real PDF: the result card shows the five values and an Airtable record ID, and exactly one new row appears in my Airtable table with those columns filled (use a test PDF and tell me the record id so I can delete it). Confirm the app has no Airtable token or URL anywhere in its code.
- Confirm foundry-config.js is git-ignored and the key appears in no tracked file. Delete any test rows you add (leave pre-existing rows).
- Don't ask me to use a terminal. End with what changed and what you couldn't verify.
```

![The prompt pasted into Claude Code and running](./image/paste-prompt.png)

2. Open `index.html` in your browser and hard-refresh it. You should see the **Answer with** dropdown above the chat input.

![The Answer with dropdown above the chat input, set to n8n Agent](./image/agent-selector.png)

**Output:** An app that sends each question to the agent the user picks.

> If the test fails, tell Claude Code what you see and let it fix it. Common causes are in [Troubleshooting](#troubleshooting).

---

## Step 5: Test Both Agents and the Airtable Export

**Test 1: n8n Agent still works**

Upload a contract, keep **n8n Agent** selected, and ask:
> What is the termination date in this contract?

You should get the same kind of answer as before, labelled **n8n Agent**.

**Test 2: Foundry Agent answers from your PDF**

Switch the dropdown to **Foundry Agent** and ask:
> What is the name of this contract?

You should get an answer labelled **Foundry Agent**, with a citation starting "Page N:".

![A Foundry Agent answer with its citation and Trace](./image/foundry-answer.png)

**Test 3: Review the Contract (Key Legal Terms)**

1. Click the **Key Legal Terms** tab and click **Review Contract**.

![Key Legal Terms tab with the Review Contract button](./image/review-contract.png)

2. **Step 1, Key Legal Terms:** pick the **Contract type** (here, Master Service Agreement) and choose which terms to extract. All terms are on by default. Click **Continue**.

![Review Contract window, step 1: choose the key legal terms](./image/choose-key-terms.png)

3. **Step 2, Choose Playbook:** a playbook is your company's standard terms. Pick one (here, Standard MSA Playbook) and click **Start Analysis**.

![Review Contract window, step 2: choose the playbook](./image/choose-playbook.png)

4. The tab fills with every key term and its value, such as Effective Date, Initial Term and Payment Terms.

![Key Legal Terms tab after the analysis, with every term and its value](./image/key-terms-result.png)

5. Click any term to open it. You see the **Clause Value**, the **Page Number** (click the chip to jump to that page) and the clause highlighted in yellow in the PDF. **View Justification** explains why the AI picked that value.

![An opened key term showing its clause, page number and View Justification](./image/key-term-detail.png)

**Test 4: Risk Analysis**

Click the **Risk Analysis** tab. Each finding is tagged **Risk** or **Favourable**, and the chips at the top filter the list. Open a finding to read what it means, then use the pin icon to jump to the clause in the PDF, or the sparkle icon to see the AI's reasoning.

![Risk Analysis tab with Risk and Favourable findings](./image/risk-analysis.png)

The reasoning panel (**Original AI Reasoning**) lays out the **Answer**, **Reasoning**, **Citations** (the exact clause with its page), **Consequences** and **Solution**. Use the back arrow to return to the list.

![Original AI Reasoning panel with answer, reasoning, citations, consequences and solution](./image/ai-reasoning.png)

**Test 5: Export To Airtable**

Go back to the **Key Legal Terms** tab with your PDF loaded and click **Export To Airtable**. Your Foundry agent reads the contract, saves the details to Airtable with its own AirtableCRM tool, and the app shows the five values it found (Contract Name, Service Provider, Customer, Start Date, End Date) and the Airtable record ID. Open your Airtable table: a new row should appear with those five columns filled in.

---

## Step 6: Read the Trace Under Each Answer

Every Foundry answer has a collapsible **Trace** under it. Click it to see what happened behind the scenes:

![The expanded Trace under a Foundry answer](./image/foundry-trace.png)

- **Agent name** and **HTTP status**
- **Latency** (how long the call took)
- **Contract pages and characters** sent to the agent
- **Token usage**
- **Response id** and **request id**

> A **token** is roughly a word or a piece of a word that the AI processes. The more tokens, the more it costs.

**See the same run inside Foundry**

Because the app calls your real agent, each question is also an agent run in Foundry. Open [ai.azure.com](https://ai.azure.com), go to **Agents**, open your agent and click **Traces** to see the run with its latency and token usage. If the tab is empty, connect an **Application Insights** resource to your project first (Foundry offers this on the Traces tab), ask another question, and give it a minute or two.

---

## Step 7: Push Your Code to GitHub

**What you're doing:** Saving this lab's changes to your GitHub repository.

**Why this matters:** Your app now has a Foundry connection, an agent selector, an Airtable export, and a new database column. Pushing keeps a safe copy and a history of what changed.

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

2. Open your repository on GitHub and confirm `foundry-config.example.js` is there, and that `foundry-config.js` (the file with your real keys) is **not**.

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

---

**Export To Airtable shows no record ID or no new row**

The agent could not save to Airtable. Open your agent in Foundry, go to the **Playground** and run the Airtable test from [Lab 4.2.1](../4.2.1-azureaifoundary-agent/Readme.md) again. Check that the **AirtableCRM** tool is still attached, its token is valid, and your table has exactly the columns **Contract Name**, **Service Provider**, **Customer**, **Start Date** and **End Date**. Then click **Export To Airtable** again.
