# Lab 4.5: Adding Risk Intelligence and Conversation Memory to Your Contract Assistant

![banner](images/00-diagram.svg)

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Two Ways to Build This](#two-ways-to-build-this)
- [Import the Workflow](#import-the-workflow)
- [Test Everything](#test-everything)
- [What You Learned in This Lab](#what-you-learned-in-this-lab)
- [Troubleshooting](#troubleshooting)

---

## Overview

In [Lab 2.2](../../week-2/2.2-n8n-agenticRAG/Readme.md), your Agentic RAG workflow learned to answer questions from a contract. But ask **"Is this clause dangerous?"** and it can only quote the clause, not judge the risk. It also forgets the last message, so **"Is that risky?"** goes nowhere.

In this lab, you'll fix that by splitting the work between **specialists**. One orchestrator decides who answers: a contract agent for what a clause says, and a risk agent backed by Snowflake for whether it's a problem. A shared memory lets follow-ups work, and MongoDB supplies controlled replies to off-topic messages.

**Question → Intent Router → Orchestrator → contract or risk specialist → answer with memory**

By the end, you'll have an n8n workflow that answers "Is that clause risky?" with a real risk assessment, not just the clause text.

---

## Prerequisites

✅ **Lab 2.2 done.** You have the working Agentic RAG workflow from [Lab 2.2](../../week-2/2.2-n8n-agenticRAG/Readme.md): two Webhook nodes, an Intent Router, a Direct Response Agent, an AI Node — Query Rewriter, an AI Agent, two Vector Store nodes, and two Respond to Webhook nodes, all wired and working.

✅ **MongoDB Atlas cluster** with the `testdataset` collection loaded. Not set up yet? Complete the [MongoDB Setup lab](./setup/mongoDBSetup/Readme.md) and save your connection string.

✅ **Snowflake account** with the `CONTRACT_DB.PUBLIC.CONTRACT_RISKS` table loaded. Not set up yet? Complete the [Snowflake Setup lab](./setup/snowflakeSetup/Readme.md) and save your account identifier, username, password, and warehouse name.

✅ **OpenAI API key** with credit, the same one you used in Lab 2.2.

> If any of these are missing, stop here and complete the matching setup lab before continuing.

---

## Two Ways to Build This

| | **Import the Workflow** | **Build from Scratch** |
|---|---|---|
| **Best for** | Getting up and running fast | Understanding every node and setting |
| **What you do** | Import a ready-made file and add your credentials | Add and configure each new node yourself |

✅ **For the import path:** [download the finished workflow JSON](https://pragyaallc-my.sharepoint.com/:u:/g/personal/anushka_srivastava_legalgraph_ai/IQCG_pjE960LSpta2oMuROKfAaeMPliT5sB-Mu6LfewIN9c?e=R5Ofg8).

Both give you the same workflow. 👉 **[Build from Scratch →](./build-from-scratch.md)**, then come back here to [Test Everything](#test-everything).

---

## Import the Workflow

**Step 1. Create a new workflow.** Log into n8n and click **+ New Workflow** to open a blank canvas.

![image](./images/import-new-workflow.png)

**Step 2. Import the ready-made file.** Click the **three-dot menu (⋮)** in the top-right corner, select **Import from file**, and choose the JSON file you downloaded above.

![image](./images/import-from-file.png)

**Step 3. Add your credentials** to the **MongoDB** and **Snowflake** nodes. The imported workflow doesn't include credentials, so each node will show a credential warning until you create them.

![Imported workflow showing credential warnings on the MongoDB and Snowflake nodes](images/42.png)

**3a. MongoDB credentials**

1. Open the `generic_question_agent` node and click the **MongoDB** tool node inside it to open its settings.
2. Click **Create Credential**. In the credential panel, change **Configuration Type** from `Value` to `Connection String`.

![MongoDB connection string option](images/37.png)

3. Paste your MongoDB connection string, the `mongodb+srv://...` URI from the [MongoDB Setup lab](./setup/mongoDBSetup/Readme.md).
4. Set the **Database** field to `Direct-Message-DB` or the database name you created during MongoDB setup, then save the credential.

![MongoDB credential filled in](images/8.png)

5. Check that the **Collection** field is `testdataset` (or the name you gave your collection) and the **Operation** is `Find`.

**3b. Snowflake credentials**

1. Open the `risk_agent` node and click the **Snowflake** tool node inside it to open its settings.

![Snowflake tool node, credential not yet connected](images/40.png)

2. Click **Create Credential** and fill in the fields from your [Snowflake Setup lab](./setup/snowflakeSetup/Readme.md):

| Field | Value |
|---|---|
| Account | Your account identifier (e.g. `abc12345.us-east-1`) |
| Username | Your Snowflake username |
| Password | Your Snowflake password |
| Warehouse | `COMPUTE_WH` |
| Database | `CONTRACT_DB` |
| Schema | `PUBLIC` |

Leave **Passphrase** and **Role** blank and save the credential.

![Snowflake credentials filled in](images/25.png)

3. Check that the **Operation** is `Execute Query`.

> Also check that the **OpenAI Chat Model** node has your OpenAI credential selected.

---

## Test Everything

### Step 1: Get Ready to Test

**What you're doing:** Preparing the app and the workflow so you can send test messages.

**Action items:**
1. Open the contract review app you built in [Lab 2.3.1](https://github.com/initmahesh/MLAI-community-labs/blob/main/Cohort-Labs/cohort-10/week-2/2.3.1-web-layer/Readme.md). Go to your `contract-review-app` folder and double-click `index.html` — this opens the app in your browser.
2. Upload a contract PDF using the upload button before sending any messages.
3. Ask the questions from the five tests below, one message at a time.

---

### Step 2: Run the Five Tests

Send each message below and check which nodes light up on the canvas.

**Test 1 — Off-topic message**

Send:
> What is the weather today?

Expected route: Intent Router → Direct Response Agent → `generic_question_agent` → MongoDB

You should receive a pre-written response from MongoDB. The AI Node — Query Rewriter and Contract Orchestrator should not light up on the canvas.

![Screenshot placeholder — Test 1 result in chat](images/32.png)

---

**Test 2 — Factual contract question**

Send:
> What is the termination date in this contract?

Expected route: Intent Router → AI Node — Query Rewriter → Contract Orchestrator → `contract_agent` → Simple Vector Store1

You should receive the termination date from the uploaded contract. `risk_agent` should not be called.

![Screenshot placeholder — Test 2 result in chat](images/33.png)

---

**Test 3 — Risk question**

Send:
> What are the risks in this NDA?

Expected route: Intent Router → AI Node — Query Rewriter → Contract Orchestrator → `risk_agent` → Snowflake

You should receive risk records from Snowflake ordered High → Medium → Low. `contract_agent` should not be called. Confirm in the canvas that Intent Router sent this to `contract_question`, not `general_question` — this confirms the Query Rewriter fix.

![Screenshot placeholder — Test 3 result in chat](images/34.png)

---

**Test 4 — Combined question**

Send:
> What does the termination clause say, and what risks does it create?

Expected route: Contract Orchestrator → `contract_agent` + `risk_agent` (both)

You should receive a combined response — clause content from `contract_agent` and risk analysis from `risk_agent`. Both agents should appear active on the canvas during the run.

![Screenshot placeholder — Test 4 result showing combined answer](images/35.png)

---

**Test 5 — Memory test**

Send this as the first message:
> What is the termination date in this contract?

Wait for the full response. Then send this as a separate second message:
> What termination date did you tell me earlier?

Expected: The second question has no contract content in it at all. The system should look at the conversation history, find the termination date it returned in the first message, and repeat it. If memory is not working, the response will be confused or empty.

![Screenshot placeholder — Test 5 showing memory working across two messages](images/41.png)

![Screenshot placeholder — Test 5 showing memory working across two messages](images/36.png)

**Output:** All five test cases pass.

---

---

## What You Learned in This Lab

You started with a workflow that could quote a clause but not judge it. Here's what made the new one work:

| Concept | What it means | Why it matters |
|---|---|---|
| **Specialization** | Each agent has one job: `contract_agent` retrieves clauses, `risk_agent` checks severity, `generic_question_agent` handles off-topic messages | The Orchestrator picks who to call from what the user asked, which is how production AI systems are structured |
| **Databases over LLMs** | Off-topic replies come from MongoDB, not the model's imagination | The wording never varies, and you can update replies without touching the workflow |
| **Agents as tools** | A parent agent calls child agents through tool nodes, like `generic_question_agent` inside the Direct Response Agent | You can add more specialists without restructuring the flow |
| **Shared memory** | All five agents connect to the same Simple Memory node | When the user asks "Is that risky?", `risk_agent` already knows which clause was being discussed |

---

## Troubleshooting

Check here before asking for help.

**Your message never reaches n8n, or nothing lights up on the canvas**

The app is probably still sending requests to the webhook URL of your old workflow. Copy the **Production URL** from the **Webhook** node in your new workflow, and check it matches the webhook URL in your app. If it doesn't, ask Claude Code to update it, for example: *"Update the webhook URL in my contract-review-app to this new workflow's URL: `<paste your URL>`"*. Make sure the workflow is **Published** if you are using production url else use test-url.

---

**Off-topic replies come from the model, not MongoDB**

The MongoDB tool isn't attached to `generic_question_agent`. Attach the tool node inside `generic_question_agent`, not inside the Direct Response Agent, and check that the Query field has the `$fromAI` expression with the double curly braces.

---

**Contract Orchestrator calls `contract_agent` for risk questions**

The old AI Agent system prompt is still in place. Open the Contract Orchestrator node, delete everything in the **System Message** field, and paste the orchestration prompt in full. See [Part 3 of Build from Scratch](./build-from-scratch.md#part-3-splitting-the-rag-agent-into-an-orchestrator-and-two-specialists).

---

**New agents don't respond, or time out**

An agent can't run without a chat model. Connect the **OpenAI Chat Model** to the Chat Model input of `generic_question_agent`, `contract_agent` and `risk_agent`.

---

**The memory test fails: the second message comes back blank or confused**

Connect the Simple Memory node to the **memory** slot of each agent, not the tool slot or main input. Each AI Agent node has three separate connection points.

---

**Snowflake returns a credential error**

The account identifier should look like `abc12345.us-east-1`, with no `https://` prefix and no `.snowflakecomputing.com` suffix. Trim anything extra you copied from the browser URL.

---
