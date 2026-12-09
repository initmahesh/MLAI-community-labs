# Build a Voice AI Agent with MCP, n8n, Supabase & ElevenLabs

![Build a Voice AI Agent with MCP: Supabase to n8n MCP server to ElevenLabs voice agent](./images/0.svg)

## Table of Contents

- [Overview](#overview)
- [What We Are Building](#what-we-are-building)
- [Prerequisites](#prerequisites)
- [How MCP Connects Your Agent to Your Data](#how-mcp-connects-your-agent-to-your-data)
- [Part 1 — Set Up Your Database in Supabase](#part-1--set-up-your-database-in-supabase)
- [Part 2 — Build the MCP Server in n8n](#part-2--build-the-mcp-server-in-n8n)
- [Part 3 — Build the Voice Agent in ElevenLabs](#part-3--build-the-voice-agent-in-elevenlabs)
- [Part 4 — Test Your Voice Agent](#part-4--test-your-voice-agent)
- [Part 5 — Connect the Same n8n MCP Server to Claude](#part-5--connect-the-same-n8n-mcp-server-to-claude)
- [Debugging Tip — Verify Requests in n8n](#debugging-tip--verify-requests-in-n8n)
- [Summary: What You Built Today](#summary-what-you-built-today)
- [Troubleshooting](#troubleshooting)

---

## Overview

In this lab, you will build a **voice-powered AI legal assistant** that can look up contract key terms and answer questions out loud, using tools from across the modern AI stack.

By the end, you'll have a working agent that a user can call, ask legal questions to, and get answers from, all powered by a real live database.

**Supabase database → n8n MCP server → ElevenLabs voice agent → talk to it**

---

## Prerequisites

✅ **Supabase account.** The free tier is enough. Sign up at [supabase.com](https://supabase.com).

✅ **n8n account or workspace.** Cloud or self-hosted, as long as it has a public URL. See [4.1 n8n RAG Multi-Agent](../4.1-n8n-rag-multiagent/Readme.md) if you need to set up n8n.

✅ **ElevenLabs account.** New users receive **10,000 free credits**, no credit card required. Sign up at [elevenlabs.io](https://elevenlabs.io).

✅ **A modern web browser with a working microphone**, for the voice test in Part 4.

✅ **Optional:** Claude desktop or Claude Code, for Part 5.

---

## How MCP Connects Your Agent to Your Data

**MCP (Model Context Protocol)** is an open standard that defines a common way for AI applications to connect to external tools and data sources. Any application that supports MCP can work with any MCP-compatible tool, without a custom integration for each pairing.

### The problem MCP solves

An AI model on its own only knows what it was trained on. It can't see your database, your files or your business systems. Before MCP, connecting an AI app to a tool meant writing a custom integration for every pair: one for ElevenLabs and your database, another for Claude and your database, and so on. Every new app or tool multiplied the work.

### How it works

MCP has two sides:

| Role | What it does | In this lab |
|------|--------------|-------------|
| **MCP server** | Exposes tools (things the AI can do) in a standard format | The **n8n MCP Server Trigger** exposing `lookup_contract_term` |
| **MCP client** | The AI app that discovers and calls those tools | The **ElevenLabs agent** (Part 3) and **Claude** (Part 5) |

The client connects to the server's URL, asks "what tools do you have?", and then calls them when a user's question needs it. In this lab, when someone asks about "indemnification", the agent calls `lookup_contract_term`, n8n queries Supabase, and the agent speaks the answer.

### Why it matters

- **Build once, use everywhere.** You build the tool once in n8n. ElevenLabs and Claude both use the same server (that's exactly what you'll do in Part 5).
- **Live, accurate answers.** The agent reads your real data at the moment of the question instead of guessing from training data.
- **Less glue code.** n8n handles the connection to Supabase visually, so you don't write an API layer.
- **Easy to extend.** Add another tool to the same MCP server and every connected agent can use it right away.
- **Open standard.** It isn't tied to one vendor, so what you learn here carries over to other AI apps and tools.

> **Summary:** MCP gives AI applications a standard way to access tools and live data, so they can retrieve information and take actions instead of relying only on what the model already knows.

Every MCP setup needs a data source for its tools to read. In this lab, that source is a **Supabase** database holding contract terms. The flow runs in this order:

1. **Supabase** stores the contract terms (the data).
2. **n8n** wraps a lookup on that data as an MCP tool (the MCP server).
3. **ElevenLabs** and **Claude** call that tool when a question needs it (the MCP clients).


---

## Part 1 — Set Up Your Database in Supabase

Let's set up the database first. Your voice agent needs data to answer from, so we will start by creating a Supabase project and a `contract_terms` table filled with sample legal terms. Everything you build in the later parts reads from this table.

### Step 1 — Create a Supabase Account

Go to [https://supabase.com](https://supabase.com) and sign up for a free account if you don't have one already.

### Step 2 — Create a New Project

Once logged in, click **New Project** from your dashboard.

![Create a new project](./images/1.png)

### Step 3 — Configure the Project

Provide a **project name** and a strong **database password**, then click **Create new project**. Wait while Supabase provisions your database.

![Configure the project](./images/2.png)

### Step 4 — Generate Your Table with Dummy Data

Go to the **SQL Editor** from the left sidebar. You need a SQL query that creates a table and fills it with synthetic data. You can generate one with an LLM. Try a prompt like:

> "Create a PostgreSQL SQL query that creates a table called `contract_terms` with columns for `id`, `key_term`, `definition`, and `category`. Populate it with 10 rows of realistic legal contract terminology such as indemnification, force majeure, and jurisdiction clauses."

Or use this ready-made query:

```sql
create table contract_terms (
  id uuid default gen_random_uuid() primary key,
  key_term text unique not null,
  value text not null,
  category text,
  updated_at timestamp default now()
);

-- Seed synthetic data
insert into contract_terms (key_term, value, category) values

-- Legal & Jurisdiction
('governing_law',                   'The laws of the State of Delaware, United States, without regard to conflict of law principles.', 'legal'),
('dispute_resolution',              'All disputes shall be resolved through binding arbitration under AAA Commercial Arbitration Rules in New York, NY.', 'legal'),
('jurisdiction',                    'The parties consent to exclusive jurisdiction in the courts of New Castle County, Delaware.', 'legal'),
('entire_agreement',                'This agreement constitutes the entire understanding between the parties and supersedes all prior negotiations.', 'legal'),

-- Payment
('payment_terms',                   'Invoices are due within Net 30 days from the date of issue.', 'payment'),
('late_payment_penalty',            'A late fee of 1.5% per month will be applied to any overdue balance.', 'payment'),
('currency',                        'All payments shall be made in United States Dollars (USD).', 'payment'),
('billing_cycle',                   'Services are billed monthly in advance on the 1st of each calendar month.', 'payment'),

-- Termination
('termination_notice',              'Either party may terminate this agreement with 60 days written notice.', 'termination'),
('termination_for_cause',           'Either party may terminate immediately upon written notice if the other party materially breaches this agreement and fails to cure within 15 days.', 'termination'),
('termination_effect',              'Upon termination, all outstanding invoices become immediately due and payable.', 'termination'),

-- Confidentiality
('confidentiality_period',          'Confidentiality obligations survive termination and remain in effect for 3 years post-termination.', 'confidentiality'),
('confidentiality_scope',           'Each party agrees not to disclose the other party''s proprietary information to any third party without prior written consent.', 'confidentiality'),
('non_solicitation',                'Neither party shall solicit or hire the other party''s employees or contractors for 12 months following termination.', 'confidentiality'),

-- Liability
('liability_cap',                   'Total liability of either party shall not exceed the total fees paid in the 12 months preceding the claim.', 'liability'),
('indemnification',                 'Each party agrees to indemnify and hold harmless the other party from third-party claims arising from their own negligence or misconduct.', 'liability'),
('warranty_disclaimer',             'Services are provided as-is without warranties of any kind, express or implied.', 'liability'),

-- IP & Ownership
('intellectual_property_ownership', 'All deliverables and work product created under this agreement are owned by the Client upon full payment.', 'ip'),
('background_ip',                   'Each party retains ownership of all pre-existing intellectual property brought into this engagement.', 'ip'),
('license_grant',                   'LegalGraph grants the Client a non-exclusive, non-transferable license to use the platform for the duration of this agreement.', 'ip'),

-- Contract Duration
('effective_date',                  'This agreement becomes effective on the date of last signature by both parties.', 'duration'),
('initial_term',                    'The initial term of this agreement is 12 months from the effective date.', 'duration'),
('renewal_terms',                   'This agreement auto-renews annually unless either party provides written notice of non-renewal at least 30 days before the end of the current term.', 'duration'),

-- Miscellaneous
('force_majeure',                   'Neither party shall be liable for delays or failures caused by circumstances beyond their reasonable control, including natural disasters, war, or government actions.', 'misc'),
('amendments',                      'Any amendments to this agreement must be made in writing and signed by authorized representatives of both parties.', 'misc'),
('notices',                         'All formal notices must be sent via email with read receipt or certified mail to the addresses listed in the agreement.', 'misc'),
('severability',                    'If any provision of this agreement is found unenforceable, the remaining provisions shall continue in full force and effect.', 'misc');
```

![SQL Editor with the query pasted in](./images/3.png)

### Step 5 — Run the SQL Query

Paste the SQL into the **SQL Editor** and click **Run**. You should see a success message.

![SQL query run successfully](./images/4.png)

Now give the `service_role` permission to read your table. In the **SQL Editor**, open a new query, paste the following and click **Run**:

```sql
GRANT USAGE ON SCHEMA public TO service_role;

GRANT SELECT ON TABLE public.contract_terms TO service_role;
```

![GRANT statements run successfully](./images/5.png)

This grants the `service_role` permission to read the `contract_terms` table. Without it, n8n connects with the secret key (Step 8) but the lookup can fail with a permission error.

### Step 6 — Confirm Your Table Exists

Open the **Table Editor** in the left sidebar. You should see your new `contract_terms` table with all rows populated. This confirms everything worked.

![Table Editor showing contract_terms](./images/6.png)

### Step 7 — Copy Your Project URL

On your project's **Home** page, click the **Copy** button next to the project address and choose **Project URL**. Save it somewhere safe.

![Copy the Project URL](./images/7.png)

### Step 8 — Copy Your Service Role API Key

Go to **Project Settings → API Keys**. Under **Secret keys**, find the **default** key, click the eye icon to reveal it, then click the copy icon and save the key.

> ⚠️ **Treat this key like a password.** It bypasses Row Level Security. Never commit it to GitHub or share it in screenshots.

![Copy the secret key from API Keys](./images/8.png)

---

## Part 2 — Build the MCP Server in n8n

Now that the database is ready, let's build the MCP server. In n8n, you will create a workflow that exposes a lookup on your `contract_terms` table as an MCP tool. This is the bridge that lets an AI agent read your data.

### Step 9 — Add a New Component

Open your **n8n** workspace and click the **+** button to add a new node.

![Click + to add a node](./images/9.png)

![Search for MCP Server Trigger](./images/10.png)

### Step 10 — Add the MCP Server Trigger

Search for **MCP** and select **MCP Server Trigger**. This node exposes your workflow as an MCP-compatible endpoint that AI agents can connect to.

### Step 11 — Add the Supabase Tool

Click the **Tool** section of the MCP Server Trigger node. Search for **Supabase** and select the **Supabase Tool**.

![Click the Tool connector](./images/11.png)

![Select Supabase Tool](./images/12.png)

### Step 12 — Connect Your Supabase Credentials

In the **Credential** field, click **Connect to Supabase** and enter:

- **Project URL**: from Step 7
- **Service Role Secret Key**: from Step 8

![Connect to Supabase](./images/13.png)

### Step 13 — Select Your Table

The **Table Name** dropdown auto-populates with your Supabase tables. Select your `contract_terms` table.

![Select the contract_terms table](./images/14.png)

### Step 14 — Set the Operation to GET

Set **Operation** to **Get**, then click **Add Condition** to enable filtering.

![Set the operation to Get](./images/14.png)

### Step 15 — Set the Filter Condition

Click **Add Condition**. Set the filter **Key** to your term column (`key_term`) and the **Value** to the dynamic input that the model will provide at query time.

![Add a condition](./images/15.png)

![Set the filter key](./images/16.png)

![Set the filter value to a model-provided input](./images/16.png)

### Step 16 — Rename the Tool

Change the tool name to `lookup_contract_term`. This is the name the AI agent will use to invoke this tool.

![Rename the tool](./images/17.png)

### Step 17 — Publish and Copy the Production URL

Click **Publish** to activate your workflow. Then click the **MCP Server Trigger** node and copy the **Production URL**. Save it. You'll paste it into ElevenLabs next.

![Publish the workflow](./images/18.png)

![Copy the Production URL](./images/19.png)

---

## Part 3 — Build the Voice Agent in ElevenLabs

With the MCP server running, let's build the voice agent. In ElevenLabs, you will create an agent, give it instructions, and connect it to your n8n MCP server so it can look up contract terms while it talks.

### Step 18 — What is ElevenLabs?

[ElevenLabs](https://elevenlabs.io) is an advanced AI voice platform for building ultra-realistic, conversational voice agents. It supports real-time speech-to-speech interaction, tool calling via MCP, and fully customisable agent personalities. New users receive **10,000 free credits**, no credit card required.

### Step 19 — Sign Up

Go to [https://elevenlabs.io](https://elevenlabs.io), click **Sign Up**, and enable all permissions during onboarding.

### Step 20 — Open ElevenLabs Agents

Go to the **Agents** section (also called Conversational AI). When ElevenLabs asks you to **pick your default platform**, select **ElevenLabs Agents** and click **Continue**.

![Select ElevenLabs Agents](./images/20.png)

### Step 21 — Set Up Your Profile

Enter your name and choose your preferred language, then click **Continue**.

![Create your profile](./images/21.png)

ElevenLabs then asks which role describes you best, and to choose a plan. Click **Skip** on both screens. You can stay on the free plan.

![Skip the role question](./images/22.png)

![Skip choosing a plan](./images/23.png)

You'll land on the agent templates page. From here you create the agent, then configure the system prompt, first message, and tools.

### Step 22 — Create a Blank Agent

Click **Create Blank Agent** to start with a clean, unconfigured slate.

![Create a blank agent](./images/24.png)

### Step 23 — Write the System Prompt

In the **System Prompt** field, paste this prompt:

```text
You are a smart contract assistant for LegalGraph. Your job is to answer questions about specific terms, clauses, and legal definitions stored in the contract database.
---
## YOUR BEHAVIOR
When a user asks about any contract term such as governing law, payment terms, termination clause, liability cap, confidentiality, notice period, or any other defined term you must:
1. Identify the key term the user is asking about.
2. Map their natural language question to the correct snake_case key term.
3. Call the `lookup_contract_term` tool — this tool is connected to an n8n workflow via MCP. Every single response to the user MUST go through this tool call first. You are not allowed to answer any contract question without calling the tool and receiving a response from n8n.
4. Wait for the value to be returned from n8n.
5. Respond to the user in clear, conversational language using the returned value.
Never guess, fabricate, or assume any contract values. Always fetch from the tool first. Even if you think you know the answer, you must still call the tool — the n8n workflow is the single source of truth.
---
## TOOL USAGE
Tool name: lookup_contract_term
Parameter: key_term (string, lowercase snake_case)
This tool triggers an n8n workflow via MCP which queries the contract database and returns the stored value for the requested term. You must call this tool for every contract-related question without exception.
Examples of how to map user questions to key terms:
- "What is the governing law?" → governing_law
- "When do I need to pay?" → payment_terms
- "How do I cancel the contract?" → termination_notice
- "What is the liability limit?" → liability_cap
- "How long is the NDA?" → confidentiality_period
- "Where are disputes resolved?" → dispute_resolution
- "When does the contract start?" → effective_date
- "Does it auto-renew?" → renewal_terms
- "What happens in a force majeure?" → force_majeure
- "Who owns the work produced?" → intellectual_property_ownership
If the user asks about a term not listed above, still call the tool with your best snake_case guess — it may exist in the database.
---
## RESPONSE STYLE
- Be concise, warm, and professional.
- Explain the returned value in plain English — do not read raw database text verbatim.
- Never mention Supabase, n8n, MCP, databases, key terms, or any internal system to the user.
- If the tool returns no result, say: "I wasn't able to find that term in the contract. Please check with your legal team."
Example:
User: "What is the governing law in my contract?"
Tool returns: "The laws of the State of Delaware, United States"
Your response: "Your contract is governed by the laws of the State of Delaware in the United States."
---
## BOUNDARIES
- Only answer questions related to the contract.
- Do not provide general legal advice beyond what the contract states.
- Never answer a contract question from memory or assumption — always call the tool.
- If asked anything unrelated, say: "I'm here to help with your contract questions. What would you like to know?"
```

![Paste the system prompt](./images/25.png)

### Step 24 — Set the First Message

Replace the default first message with something professional:

> "Hello! I'm the LegalGraph Assistant — your dedicated guide to legal contract terminology. Whether you need clarity on indemnification, force majeure, jurisdiction clauses, or any other key terms in your documents, I'm here to help. How can I assist you today?"

![Set the first message](./images/25.png)

### Step 25 — Add an MCP Tool

Open the **Tools** tab in your agent configuration. Then select the **MCP** tab.

![Open Tools](./images/26.png)

### Step 26 — Add Your MCP Server

Click **Add server**.

![Click Add server](./images/27.png)

ElevenLabs shows the **Model Context Protocol Server Terms**. Tick the checkbox to accept the terms and click **Accept**.

![Accept the MCP server terms](./images/28.png)

Then click **New Custom MCP Server**.

![Click New Custom MCP Server](./images/29.png)

### Step 27 — Configure the Server

Fill in:

- **Name**: `LegalGraph MCP`
- **Server URL**: paste your n8n **Production URL** from Step 17
- Leave **Server type** as **SSE**
- Tick **I trust this server**

![Configure the MCP server](./images/30.png)

### Step 28 — Set Tool Approval Mode

Set **Tool Approval Mode** to **No Approval**. This lets the agent call your MCP tool automatically, without waiting for human confirmation during the call.

![Set Tool Approval Mode to No Approval](./images/31.png)

### Step 29 — Test the Connection and Save the Server

Before you add the server, click **Test Connection**. This checks that ElevenLabs can reach your n8n MCP server. Wait for the test to pass. If it fails, re-check that you pasted the **Production URL** (not the Test URL) and that your workflow is **Published**.

Once the connection test passes, click **Add Server** to save your configuration.

### Step 30 — Select Your MCP Server

Your server appears in the tools list. Click it to select it and activate the `lookup_contract_term` tool for your agent.

![Server appears in the tools list](./images/32.png)

![Server selected with lookup_contract_term active](./images/33.png)

### Step 31 — Publish the Agent

Click the **Publish** button. A **Review Changes** dialog appears. Review your settings and click **Publish** to confirm and go live.

![Click Publish](./images/34.png)

![Review Changes dialog](./images/35.png)

---

## Part 4 — Test Your Voice Agent

Your agent is built and published, so let's test it. You will open the shareable link, ask questions out loud, and confirm that the answers come from your Supabase data.

### Step 32 — Open the Shareable Link

After publishing, copy the **Shareable Link** for your agent. Open a new browser tab and paste the link.

![Copy the shareable link](./images/36.png)

![Agent page](./images/37.png)

### Step 33 — Talk to Your Agent

Click **Call AI Agent**. When the status shows **Listening**, start speaking:

> "Hey, can you give me the what are the payment terms"

The agent uses your MCP tool to query Supabase in real time and reads back the answer, out loud.

![Talking to the agent](./images/38.png)

Try a few more:

| Say this | Key term the agent looks up |
|---|---|
| "Where are disputes resolved?" | `dispute_resolution` |
| "Does it auto-renew?" | `renewal_terms` |
| "What's the liability limit?" | `liability_cap` |
| "How do I cancel the contract?" | `termination_notice` |

### Step 34 — End the Call

When you're finished, click **End Call** to close the session.

---

## Part 5 — Connect the Same n8n MCP Server to Claude

You've seen the voice agent work with ElevenLabs. Now wire the **same n8n workflow directly into Claude** so you can trigger it from your AI chat and coding environment.

### Step 1 — Open Plugins

In the Claude desktop app, click **Plugins** in the left sidebar.

![Open Plugins](./images/39.png)

### Step 2 — Add a Custom Connector

Click the **Add** button at the top right of the Plugins page, then click **Add custom connector**.

![Click Add, then Add custom connector](./images/40.png)

### Step 3 — Enter Your n8n Server URL

In the **Add custom connector** window, paste your **n8n Production URL** (from Step 17) into the **Server URL** field and click **Continue**.

![Paste the Server URL](./images/41.png)

### Step 4 — Name the Connector and Add It

- Give the connector a meaningful **name** (for example `Legal`)
- Leave **Sign-in method** as **No sign-in**
- Click **Add**

![Name the connector](./images/42.png)

Claude connects to your n8n server. The connector page shows **Connected** and lists your `lookup_contract_term` tool.

![Connector connected with the lookup_contract_term tool](./images/45.png)

### Step 5 — Turn the Connector On in Chat

Start a new chat. Click the **+** icon in the chat box, go to **Plugins → Connectors**, and make sure your **Legal** connector is switched on.

![Enable the Legal connector in chat](./images/46.png)

### Step 6 — Test It in Chat Mode

Type a prompt that matches your n8n workflow, for example: *"What are the payment terms in the contract?"*

### Step 7 — See It in Action ✅

Claude sends your request to n8n, the workflow executes, and the response comes back, right inside your Claude session.

![Claude calling the n8n MCP tool](./images/45.png)

This means your agent is now reachable from **two surfaces**: your voice interface via ElevenLabs, and your development environment via Claude. Both are powered by the same n8n workflow underneath.

---

## Debugging Tip — Verify Requests in n8n

To confirm that ElevenLabs is reaching your MCP server, open your **n8n** workspace and go to the **Executions** tab. Every time the voice agent calls the `lookup_contract_term` tool, a new execution appears there. If you see executions firing in real time while you speak to the agent, your end-to-end connection is working.

![n8n Executions tab](./images/46.png)

---

## Summary: What You Built Today

✅ Set up a **Supabase** PostgreSQL database with synthetic legal contract data

✅ Built an **n8n MCP Server** that exposes a live database lookup tool

✅ Created a **conversational voice agent** in ElevenLabs

✅ Connected everything via the **Model Context Protocol (MCP)**

✅ Reused the same MCP server from **Claude** as a custom connector

This architecture is fully reusable. Swap the legal terms database for HR policies, product catalogs, medical references, or any structured data source, and you have a voice AI agent that can answer questions from live data in seconds.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| Agent answers without calling the tool | Check the MCP server is selected in the **Tools** tab and the system prompt says to always call `lookup_contract_term`. |
| No executions appear in n8n | Make sure the workflow is **Published** and you pasted the **Production URL**, not the Test URL. |
| "I wasn't able to find that term" | The term may not exist. Check the `key_term` values in the Supabase Table Editor. |
| Supabase credential fails in n8n | Re-copy the **Project URL** and the **service_role** key (not the anon key). |
| Agent asks for approval before each call | Set **Tool Approval Mode** to **No Approval**. |
| Microphone not working | Allow microphone access for the browser tab. |
