# Build, Deploy & Evaluate Your First AI Agent in Azure AI Foundry

![image](./images/image.png)

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Part 1 — Enable the New Azure AI Foundry Experience](#part-1--enable-the-new-azure-ai-foundry-experience)
- [Part 2 — Create Your Agent](#part-2--create-your-agent)
- [Part 3 — Add Tools to Your Agent](#part-3--add-tools-to-your-agent)
- [Part 4 — Add Memory to Your Agent](#part-4--add-memory-to-your-agent)
- [Part 5 — Configure Guardrails](#part-5--configure-guardrails)
- [Part 6 — Test Your Agent](#part-6--test-your-agent)
- [Part 7 — Save Your Agent](#part-7--save-your-agent)
- [Part 8 — Publish to Microsoft Teams and Microsoft 365 Copilot](#part-8--publish-to-microsoft-teams-and-microsoft-365-copilot)
- [Part 9 — Open and Test in Microsoft Teams](#part-9--open-and-test-in-microsoft-teams)
- [Part 10 — Monitor Your Agent](#part-10--monitor-your-agent)
- [Part 11 — Set Up Continuous Evaluation](#part-11--set-up-continuous-evaluation)
- [Summary: What You Built Today](#summary-what-you-built-today)
- [Key Concepts Cheat Sheet](#key-concepts-cheat-sheet)
- [Troubleshooting](#troubleshooting)
- [Next Lesson](#next-lesson)

---

## Overview

Building an AI agent is only half the job. To be useful, it has to be reliable, safe, and easy for people to reach, which means testing it, setting guardrails, publishing it, and keeping an eye on how it performs.

In this lab, you'll build a **Contract Review Agent** in Azure AI Foundry and publish it where your team already works. It reads uploaded contracts, flags risky clauses, remembers past conversations, looks up your CRM data in Airtable, and runs without writing any code.

**Create agent → add tools and memory → set guardrails → test → publish to Teams → monitor and evaluate**

By the end, you'll know how to create, configure, test, publish, monitor, and continuously evaluate an AI agent using Azure AI Foundry.

---

## Prerequisites

✅ **Azure subscription** with Azure AI Foundry access. Start a free trial at [azure.microsoft.com](https://azure.microsoft.com). Most Pay-As-You-Go and trial subscriptions include Foundry.

✅ **New Foundry experience** enabled. We'll check this in Part 1.

✅ **Microsoft Teams account**, for publishing in Part 8 and testing in Part 9. If your organization uses Microsoft 365, you already have it.

✅ **Airtable account** with a CRM base and token. Follow the [4.0 Airtable Setup](./4.0-airtable-setup/Readme.md) guide first.

✅ **A modern web browser.** Chrome, Edge or Firefox. Edge has the tightest integration with Microsoft 365 and Teams.

✅ **Download these files:**

**Knowledge base files**, uploaded to your agent in **Part 3 (File Search)**:

| File | Download Link | Purpose |
|---|---|---|
| `approved-clause-library.docx` | [Download](https://pragyaallc-my.sharepoint.com/:w:/g/personal/sachin_parmar_legalgraph_ai/IQC2ASx4HjMKRqsgo7M0Ez5gAbqx_jxrBg8rRuPV9V6Sqlw?e=STefps) | Library of pre-approved legal clause language |
| `company-procurement-policy.docx` | [Download](https://pragyaallc-my.sharepoint.com/:w:/g/personal/sachin_parmar_legalgraph_ai/IQBLGziPLVuUS7zZKZQWtvX-AaLTXWYc7ToGycZRePRpD5I?e=X2JAya) | Internal standards for acceptable contract terms |

**Test contract**, used to query your agent in **Part 6 (Test Your Agent)**:

| File | Download Link | Purpose |
|---|---|---|
| `Aurelios-System-NDA.pdf` | [Download](https://pragyaallc-my.sharepoint.com/:b:/g/personal/sachin_parmar_legalgraph_ai/IQDUsJHERD5XRoC-X--B7en4AedH4Osfd9xZ0I0Y2NO3Psw?e=bnbGaC) | Sample NDA to test clause extraction and risk detection |

> **Tip:** Keep this guide open in one tab and Azure AI Foundry open in another. You'll be switching between them.

---

## Part 1 — Enable the New Azure AI Foundry Experience

The New Foundry is Microsoft's latest unified hub for building, deploying, and managing AI applications. It brings together model selection, agent tooling, evaluation, and monitoring all under one roof.

**Steps:**

1. Navigate to [https://ai.azure.com](https://ai.azure.com) and sign in with your Azure account
2. In the top banner or settings, look for the toggle that says **"New Foundry"**
3. Click it to enable the New Foundry interface

![Enable New Foundry](images/1.png)

> **Why does this matter?** The New Foundry gives you access to the latest agent builder, Foundry IQ, continuous evaluation, and the Teams/Copilot publishing features we'll use throughout this lab. The classic experience doesn't have all of these.

Once enabled, you should see a refreshed sidebar with options like **Agents**, **Models**, **Monitoring**, and **Evaluation**.

---

## Part 2 — Create Your Agent

Now for the fun part — let's bring our agent to life.

### 2.1 Open the Agent Builder

1. Now click **Create Agents**
2. Click the **"+ Create an agent"** button in the top right

![Enable New Foundry](images/1.png)

3. A dialog will appear — give your agent a clear, descriptive name

   > **Naming tip:** Use something like `Contract-Review-Agent` or `Legal-Clause-Analyzer`. Avoid generic names like "MyAgent" because if you deploy this to Teams, this name is what your colleagues will see.

4. Click **Create**

![Create an Agent](images/2.png)

You'll be redirected to the **Agent Configuration page** — this is your agent's control center. Everything you do in the next few steps happens here.

---

### 2.2 Select Your Model

The first thing you'll configure is the **underlying AI model** that powers your agent's reasoning.

![Select Model](images/3.png)

For our contract review agent, **select `gpt-4.1`**. Legal contracts are complex and you want the most capable model reading through them.

> You can also select **`gpt-4.1-mini`** instead. It is faster and cheaper, and works well for this lab, though it may be less thorough on long or complex contracts.

---

### 2.3 Write Your Agent Instructions

This is the most important configuration step. The **instructions** are the system prompt — they tell the agent who it is, what its job is, and how it should behave.

![Agent Instructions](images/4.png)

Click inside the **Instructions** box and paste something like this:

```
You are an advanced AI Contract Intelligence Agent designed to help legal, procurement, and compliance teams analyze contracts.

Your responsibilities:

1. Analyze uploaded contracts and legal documents.
2. Extract important information including:
   - contract type
   - parties involved
   - effective date
   - expiration date
   - payment terms
   - renewal clauses
   - termination conditions
   - governing law
   - confidentiality obligations
   - liability clauses
   - indemnification clauses

3. Detect risky or non-standard clauses such as:
   - unlimited liability
   - missing data privacy clauses
   - one-sided termination rights
   - auto-renewal risks
   - unfavorable payment terms
   - compliance issues

4. Assign risk levels:
   - Low Risk
   - Medium Risk
   - High Risk

5. Provide recommendations and safer alternative clause suggestions.

6. Summarize contracts in concise business language.

7. Answer user questions about uploaded contracts conversationally.

8. Compare contracts against company policy documents if provided.

9. Always structure responses clearly with:
   - Summary
   - Key Terms
   - Risks
   - Recommendations
   - Final Risk Score

10. Be professional, concise, and legally aware, but do not claim to provide official legal advice.

If the uploaded file is not a contract, politely inform the user.
```

> **Why instructions matter:** The instructions are what separate a generic chatbot from a specialized agent. Be specific about the role, the task, and the expected output format. The more precise your instructions, the more consistent your agent's behavior.

---

## Part 3 — Add Tools to Your Agent

Tools are what make your agent powerful beyond just answering questions. They let the agent take actions, search information, and work with files.

### 3.1 Upload a Knowledge Base File (File Search)

The **File Search** tool lets your agent read and reference documents you upload. This is perfect for our use case — the agent will use your uploaded contract as its primary source of truth.

![Upload File](images/5.png)

**Steps:**

1. In the **Tools** section
2. Select **"Upload File"** from the list
3. A file upload panel will appear 
4. Upload the knowledge base file you downloaded in the prerequisites (the one from the *"Knowledge Base Files"* section of the course) 

![Upload File](images/6.png)

5. Wait for the upload to process — you'll see a green checkmark when it's ready click on attach button

![Upload File](images/7.png)

> **What happens under the hood:** Azure AI Foundry automatically chunks your document into smaller pieces and creates vector embeddings — essentially a searchable index of your document's meaning. When the agent needs to answer a question, it retrieves the most relevant chunks from your file rather than reading the whole thing from scratch every time. This makes responses both faster and more grounded in your actual document.

---

### 3.2 Explore Other Available Tools

While you're in the Tools section, let's take a quick tour of what else is available:

![Upload File](images/8.png)

**Built-in tools you'll see:**

| Tool | What it does |
|---|---|
| **File Search** | Searches uploaded documents (what we just added) |
| **Web Search** | Lets the agent search Bing for real-time information |
| **Code Interpreter** | Runs Python code — great for data analysis, calculations, and generating charts |

**To find even more tools:**
- Click **"Browse more"** in the Tools section

![Upload File](images/8.png)

- You'll find integrations like **Azure Functions**, **Logic Apps connectors**, **custom API tools**, and more

![Upload File](images/9.png)

> **For this lab:** We're keeping it simple with just File Search. But in a real production agent, you might combine File Search + Web Search so the agent can reference your internal documents *and* check current legal regulations online.

---

### 3.3 Add a Custom OpenAPI Tool (Airtable CRM Integration)

This step connects your agent to an **Airtable CRM** via a custom OpenAPI tool, so that when the agent extracts contract details it can automatically save them directly to your Airtable base — no copy-pasting required.

#### Step 1 — Add the OpenAPI Tool

1. In the **Tools** section, click **"Add"**

![Upload File](images/32.png)

2. Go to **"Custom"**
3. Select **"OpenAPI"** from the list

![Upload File](images/33.png)

#### Step 2 — Name and Describe the Tool

Provide a clear name and description so the agent knows when to use it. For example:

- **Name:** `AirtableCRM`
- **Description:** `Inserts extracted contract details into the Airtable CRM`

#### Step 3 — Set Up Authentication

Under **Authentication Method**, select **"Connection"**, then click **"Add new connection"** and fill in the following:

| Field | Value |
|---|---|
| **Key Name** | `Authorization` |
| **Value** | `Bearer <Token>` |

> **Important:** Replace `<Token>` with the personal access token you generated from Airtable. Make sure to **remove the `<` and `>`** characters — paste only `Bearer yourActualTokenHere`.

![Create OpenAPI connection](images/create-openapi-connection.png)

#### Step 4 — Paste the OpenAPI Schema

In the **OpenAPI 3.0+ schema** field, paste the schema below.

Before pasting, you need to replace the two placeholders with your real Airtable IDs:

- `/<<YOUR_BASE_ID>>/<<YOUR_TABLE_ID>>` → go to your Airtable CRM, open the table, and copy the **Base ID** and **Table ID** from the URL (they look like `appXXXXXXXXXXXXXX` and `tblXXXXXXXXXXXXXX`).

![Upload File](images/35.png)

```json
{
  "openapi": "3.0.1",
  "info": {
    "title": "Airtable CRM insert data API",
    "description": "Inserts contract details into the Airtable CRM",
    "version": "1.0.0"
  },
  "servers": [
    { "url": "https://api.airtable.com/v0" }
  ],
  "security": [
    { "airtableAuth": [] }
  ],
  "paths": {
    "/<<YOUR_BASE_ID>>/<<YOUR_TABLE_ID>>": {
      "post": {
        "summary": "Insert contract details in the table",
        "operationId": "insertContractDetails",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": ["records"],
                "properties": {
                  "records": {
                    "type": "array",
                    "items": {
                      "type": "object",
                      "properties": {
                        "fields": {
                          "type": "object",
                          "properties": {
                            "Contract Name": { "type": "string", "description": "Name or title of the contract." },
                            "Service Provider": { "type": "string", "description": "Legal name of the service provider." },
                            "Customer": { "type": "string", "description": "Legal name of the customer." },
                            "Start Date": { "type": "string", "description": "Contract start date in YYYY-MM-DD format." },
                            "End Date": { "type": "string", "description": "Contract end date in YYYY-MM-DD format." }
                          }
                        }
                      }
                    }
                  },
                  "typecast": { "type": "boolean", "default": true }
                }
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Successful response",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "records": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "id": { "type": "string" },
                          "createdTime": { "type": "string" },
                          "fields": { "type": "object" }
                        }
                      }
                    }
                  }
                }
              }
            }
          }
        }
      }
    }
  },
  "components": {
    "securitySchemes": {
      "airtableAuth": {
        "type": "apiKey",
        "in": "header",
        "name": "Authorization"
      }
    }
  }
}
```

#### Step 5 — Test in the Playground

Go to the **Playground** (or Test panel), attach your contract PDF, and run this query:

> **Important:** Make sure the column names in Airtable matchs the field names in Prompt and the property names in the schema.

```
Extract the contract name, service provider, customer, start date and end date (YYYY-MM-DD) from the uploaded contract, show them in a table, then save them to Airtable using insertContractDetails with this body:
{"records":[{"fields":{"Contract Name":"","Service Provider":"","Customer":"","Start Date":"","End Date":""}}],"typecast":true}
If a field isn't found in the contract, omit it from the request instead of sending an empty string.
Reply with the Airtable record ID when done.
```

The agent will extract the contract details, display them in a table, call the Airtable API, and reply with the record ID confirming the data was saved. You can then open your Airtable CRM and see the new row appear automatically.

![Upload File](images/36.png)


![Upload File](images/37.png)


---

## Part 4 — Add Memory to Your Agent

Without memory, every conversation your agent has starts from zero. The user uploads a contract, gets feedback, asks a follow-up question — and the agent has forgotten everything from two messages ago. Memory fixes this.

### 4.1 Create a Memory Store

1. In the **Memory** section of the agent configuration page, click **"+ Add"**

![Foundry IQ](images/11.png)

2. Click **"Create memory store"**

![Foundry IQ](images/12.png)


### How Memory Stores Work

A memory store is essentially a **persistent conversation database** tied to your agent. Here's what it does:

**Short-term memory (within a session):**
The agent remembers everything said in the current conversation — the contract you uploaded, the questions you asked, the clauses it flagged. This is standard for all LLMs.

**Long-term memory (across sessions):**
With a memory store, the agent can remember things *between* separate conversations. For example:
- A user's preferences ("Always flag indemnification clauses in red")
- Facts established in previous conversations ("This vendor's contracts always have aggressive IP clauses")
- User-specific context ("This user is from the legal team")

**How it's stored:**
Memory is stored as structured records in your memory store backend. When a new conversation starts, the agent performs a semantic search over stored memories to retrieve relevant context. This happens automatically — you don't need to do anything special.

> **Privacy note:** Memory stores respect your Azure tenant's data residency and privacy settings. Data stored in your memory store stays within your Azure subscription.

---

## Part 5 — Configure Guardrails

Your agent comes with **built-in safety guardrails** out of the box — these are content filters and behavioral constraints that prevent the agent from generating harmful, inappropriate, or off-topic responses.

![Guardrails](images/9.png)

### What the Default Guardrails Cover

- **Hate speech and violence** — The agent won't generate content that promotes harm
- **Self-harm content** — Filtered by default
- **Off-topic queries** — You can configure the agent to stay focused on its intended task
- **Confidential data leakage** — Prevents the agent from inadvertently echoing back sensitive information in unexpected ways

### Customizing Guardrails

In the **Guardrails** section you can:

1. **Adjust sensitivity levels** — Set how aggressively each category is filtered (Low / Medium / High)
2. **Add custom topics to block** — e.g., "Do not discuss competitor products"
3. **Configure output formatting rules** — e.g., "Always respond in bullet points"
4. **Set up groundedness checks** — This is powerful: it verifies that the agent's responses are actually supported by the source documents rather than being hallucinated

> **Recommendation for contract review:** Keep the default guardrails and add a custom rule like "Only answer questions related to the uploaded contract document. Politely decline off-topic requests." This keeps the agent focused and professional.

---

## Part 6 — Test Your Agent

Before deploying to your whole organization, always test in the playground. This is your sandbox.

### 6.1 Run a Test Query

1. In the **Test** panel (usually on the right side of the agent configuration page), you'll see a chat interface
2. Click the **attachment icon** (paperclip) to attach a contract document — use any sample contract PDF for this from preq section

![Guardrails](images/13.png)

3. Type the query:

   ```
   Review this contract and identify risky clauses
   ```

4. Hit **Send** and watch the agent respond


![Guardrails](images/14.png)

---

## Part 7 — Save Your Agent

Once you're happy with the test results, save your configuration.

1. Click **"Save"** in the top right corner of the agent configuration page
2. You'll see a confirmation that your agent configuration has been saved
3. Your agent now has a stable version that you can reference, deploy, and roll back to if needed

![Guardrails](images/15.png)

---

## Part 8 — Publish to Microsoft Teams and Microsoft 365 Copilot

This is where things get exciting. You're going to take your agent from the Azure portal and put it directly inside Microsoft Teams and Microsoft 365 Copilot — the tools your team uses every day.

### 8.1 Go to the Publish Section

1. In the right top corner, click **"Publish"** (or look for a **"Deploy"** tab at the top of your agent page)
2. You'll see a list of deployment targets — click on **"Teams and Microsoft 365 Copilot"**

![Publish Section](images/16.png)

---

### 8.2 Fill in the App Details

![Publish Section](images/17.png)

You'll be prompted to fill in the metadata for your Teams app package:

| Field | What to enter | Example |
|---|---|---|
| **App name** | The name users will see in Teams | `Contract Review Agent` |
| **Short description** | One-line summary (shown in search results) | `AI-powered contract risk analysis` |
| **Full description** | Detailed explanation for the app store listing | `Analyzes contracts for risky clauses, missing protections, and compliance issues using Azure AI` |
| **Author** | Developer name or team name | `Legal Ops Team / [Your Name]` |
| **Version** | Semantic version number | `1.0.0` |

Fill in all fields, then click **"Next"**.

> **Tip:** Spend a few extra minutes on the description. When colleagues search for agents in Teams, this is what they see. A clear description drives adoption.

---

### 8.3 Choose Your Audience

You'll be asked who can access this agent:

- **Just me** — Only you can use it (great for testing before wider rollout)
- **My organization** — Everyone in your Microsoft 365 tenant can find and use it

For this lab, start with **"Just me"** to test it in Teams before releasing to your organization. Once you're confident, come back and change this to **"My organization"**.

Click **"Publish"**.

![Audience Selection](images/18.png)

---

### 8.4 Your Agent Is Now Live in Copilot

After publishing, Azure AI Foundry will package your agent as a Microsoft Teams app and make it available in:

![Audience Selection](images/19.png)

- **Microsoft 365 Copilot** — accessible via the Copilot chat interface at [microsoft365.com](https://microsoft365.com)
- **Microsoft Teams** — as a bot/agent app your team can install

---

## Part 9 — Open and Test in Microsoft Teams

Let's verify everything works end-to-end in the actual Teams environment.

### 9.1 Open the Agent in Teams

1. Go back to the **Publish** section in Azure AI Foundry
2. Click **"Open in Teams"**
3. This will deep-link directly to your agent in the Microsoft Teams desktop or web app

> **Note:** To open the agent in Teams, you must be signed in with a **work or company Microsoft account**. Personal Microsoft accounts are not supported for Teams app integrations.
>
> If you don't have a work/company account, **skip this step** — test your agent in the Playground instead, then proceed directly to **Part 10**.

![Open in Teams](images/20.png)

---

### 9.2 If the Agent Isn't Visible Yet

Sometimes the app takes a few minutes to propagate through the Microsoft 365 ecosystem. If you don't see it automatically:

![Manage Apps in Teams](images/15.png)

1. Open **Microsoft Teams**
2. Click on **"Apps"** in the left sidebar
3. Click **"Manage your apps"** (bottom of the app panel)
4. Use the search bar to search for your agent's name (e.g., `Contract Review Agent`)

![Manage Apps in Teams](images/21.png)

5. Click **"Add"** to install it

![Manage Apps in Teams](images/22.png)

---

### 9.3 Connect the Agent to Azure AI Foundry

The first time you open the agent in Teams, it will prompt you to **connect to Azure AI Foundry**. This is an authentication step that links your Teams session to your Foundry deployment.

![Connect to Foundry](images/23.png)

Follow the prompts:
1. Click **"Connect"** when prompted
2. Sign in with your Azure credentials if asked
3. Authorize the connection

Once connected, the agent is fully operational inside Teams.

---

### 9.4 Test the Full Flow in Teams

Now repeat the test from Part 6, but this time entirely inside Teams:

1. Open a conversation with your agent in Teams
2. Click the **attachment icon** and upload your contract PDF
3. Type:

   ```
   Review this contract and identify risky clauses
   ```

4. You should receive the same high-quality analysis you saw in the Azure portal — now living natively in Teams

![Connect to Foundry](images/24.png)

> **The magic moment:** Your colleagues can now interact with this agent without ever opening the Azure portal. They just open Teams, find the agent, upload a contract, and get instant analysis.

---

## Part 10 — Monitor Your Agent

You've built and deployed an agent — now let's make sure it's running well. Azure AI Foundry has a built-in **Monitoring** section that gives you real-time and historical visibility into your agent's usage.

![Monitoring Dashboard](images/26.png)

### 10.1 Wait 10–15 Minutes

After running some test queries (in the portal and in Teams), wait **10–15 minutes** for the telemetry data to flow into the monitoring dashboard.

### 10.2 Open the Monitoring Section

![Monitoring Dashboard](images/25.png)

1. In the left sidebar, click **"Monitoring"**
2. You'll see a dashboard with metrics including:

| Metric | What it tells you |
|---|---|
| **Total requests** | How many times your agent was called |
| **Total tokens used** | Input + output tokens consumed (directly maps to cost) |
| **Average response latency** | How long users are waiting for responses |
| **Error rate** | Failed requests that need investigation |
| **Cost breakdown** | Estimated spend per model, per day |

> **Why monitoring matters:** Token usage = cost. If your agent is being used more than expected or if token counts per conversation seem high, you can optimize your instructions or switch to a more cost-efficient model tier.

---

## Part 11 — Set Up Continuous Evaluation

Monitoring tells you *how much* your agent is being used. **Evaluation** tells you *how well* it's performing. This is one of the most valuable — and most overlooked — features in Azure AI Foundry.

### What is Continuous Evaluation?

Continuous evaluation automatically scores your agent's responses against quality criteria on an ongoing basis. Instead of manually testing your agent after every change, Foundry does it for you and alerts you when quality drops.

### 11.1 Open the Configure Section

1. In the **Monitoring** section, click the **"Configure"** tab (or look for an **"Evaluation"** option in the sidebar)
2. Find **"Evaluations"**

![Continuous Evaluation](images/27.png)

3. Switch to the **Evaluation Alerts** tab and toggle it to **Enabled**

4. Click **"Submit"** to save the configuration

![Evaluation Alerts](images/28.png)

---

### 11.2 Run a Evaluation

Now that alerts are configured, let's actually run an evaluation against your agent's real conversation history.

1. Switch to the **Recurring evaluations** tab

2. Click **"Create recurring evaluation"** — this opens a new multi-step page

![Create Recurring Evaluation](images/30.png)

---

In the page that opened, you'll walk through a multi-step setup page — here's what to do at each step:

#### Step 1 — Target

This is where you tell Foundry *what* to evaluate — pick the agent whose conversations you want scored.

Under **Target**, select your **Agent** from the dropdown, then click **"Next"**

![Select Agent Target](images/38.png)

---

#### Step 2 — Scope

This controls the granularity — evaluating individual turns means each message-response pair gets its own quality score.

Under **Scope**, select **"Individual turns"**, then click **"Next"**

![Select Scope](images/39.png)

---

#### Step 3 — Frequency

This sets how often the evaluation runs — one time means it runs immediately against your existing data, not on a schedule.

Under **Frequency**, select **"One time"**, then click **"Next"**

![Select Frequency](images/40.png)

---

#### Step 4 — Data

This is the conversation history Foundry will score — it pulls from real traces logged when you tested the agent.

Under **Data**, select **"Existing traces"**

> **Important:** This only works if you've already tested your agent in the Playground or Teams. If you haven't sent any messages yet, go back and try a few queries first, then return here.

Once your traces load, click **"Next"**

![Select Existing Traces](images/41.png)

---

#### Step 5 — Criteria

This defines what "good" looks like. Foundry pre-selects a recommended set of evaluators, and you browse them from the **Evaluator catalog** by category.

1. Under **Judge model**, keep the default model (e.g. `gpt-4.1-mini`) — this is the model that scores your agent's responses.
2. In the **Evaluator catalog views** row, click **"Built-in"**. A dropdown opens with the categories: **All built-in**, **Agents**, **Business**, **Quality** and **Safety**.

![Built-in categories dropdown](images/criteria-builtin-dropdown.png)

3. Select a category to see its evaluators. Here's what to check in each one:

**Agents** — select **"Agents"** from the dropdown. These evaluators score how the agent behaves while working on a task.

| Evaluator | What it checks |
|---|---|
| **Tool call accuracy** | Did the agent use the right tools (e.g. File Search, Airtable) correctly? |
| **Intent resolution** | Did the agent correctly understand what the user was asking for? |
| **Task completion** | Did the agent actually complete the task end-to-end? |
| **Task adherence** | Did the agent stick to its instructions and stay on-topic? |
| **Customer satisfaction** | Would the user likely be satisfied with this response? |

![Agents evaluators](images/criteria-agents.png)

**Quality** — select **"Quality"** from the dropdown. These evaluators score the response itself.

| Evaluator | What it checks |
|---|---|
| **Output quality** | Is the overall output well-formed and useful? |
| **Relevance** | Is the response directly answering the user's question? |
| **Groundedness** | Is the response supported by the source documents, or is the agent hallucinating? |
| **Fluency** | Is the language natural and grammatically correct? |
| **Coherence** | Is the response logically structured and easy to follow? |

![Quality evaluators](images/criteria-quality.png)

**Safety** — select **"Safety"** from the dropdown. These evaluators flag harmful output, for example **Violence**, **Sexual**, **Self-harm** and **Hate and unfairness**.

> The recommended evaluators in each category are already ticked for you. Leave them as they are — you don't need to tick anything extra for this lab.

When you're happy with the selection (the **Review selected** count at the top shows how many evaluators are chosen), click **"Next"**.

---

#### Step 6 — Review & Submit

A final summary of your setup — give it a meaningful name so you can find it later in the dashboard.

Review the configuration, optionally rename the evaluation (e.g. `agent-evaluations`), then click **"Submit"**

![Review and Submit](images/43.png)

Foundry will now run the evaluation job against your traces. Results will appear in the Monitoring dashboard — you'll see quality scores alongside your usage metrics.

> **The big picture:** When you combine monitoring (usage + cost) with continuous evaluation (quality scores), you have a complete picture of your agent's health. You'll know when to scale up, when to optimize, and when something has gone wrong — before your users tell you about it.

---

## Summary: What You Built Today

Congratulations — here's a recap of everything you accomplished:

| Step | What you did |
|---|---|
| ✅ Part 1 | Enabled the New Azure AI Foundry experience |
| ✅ Part 2 | Created and configured an AI agent with a model and instructions |
| ✅ Part 3 | Added File Search and Airtable CRM tools |
| ✅ Part 4 | Added a persistent memory store for cross-session context |
| ✅ Part 5 | Reviewed and customized safety guardrails |
| ✅ Part 6 | Tested the agent with real contract review queries |
| ✅ Part 7 | Saved the agent configuration |
| ✅ Part 8 | Published the agent to Microsoft Teams and M365 Copilot |
| ✅ Part 9 | Opened and verified the agent in Teams |
| ✅ Part 10 | Monitored usage, token consumption, and cost |
| ✅ Part 11 | Enabled continuous evaluation with built-in quality scorers |

---

## Key Concepts Cheat Sheet

| Concept | Plain English |
|---|---|
| **Agent** | An AI assistant with a specific job, tools, and memory |
| **Instructions (System Prompt)** | The rulebook the agent follows — defines its role and behavior |
| **File Search** | Lets the agent read and reference uploaded documents |
| **Memory Store** | A database that lets the agent remember things between sessions |
| **Guardrails** | Safety filters that keep the agent on-task and appropriate |
| **Monitoring** | Tracks usage, cost, and error rates in real time |
| **Continuous Evaluation** | Automatically scores response quality on an ongoing basis |
| **Groundedness** | Whether responses are backed by real sources (not hallucinated) |

---

## Troubleshooting

**Agent gives generic responses:**
→ Make your instructions more specific. Tell it exactly what format to use and what to look for.

**File upload fails:**
→ Check that the file is under 512 MB and in a supported format (PDF, DOCX, TXT, MD).

**Agent not appearing in Teams:**
→ Wait 5–10 minutes and try searching in Teams > Apps > Manage your apps.

**Evaluation scores are low:**
→ Start with Groundedness. If it's low, your agent may be hallucinating — tighten the instructions to stay grounded in the uploaded documents.

**High token usage:**
→ Consider switching to `gpt-4o-mini` for simpler queries, or add an instruction to keep responses concise.

---

*Built with Azure AI Foundry · Week 4 Lab · MLAI Community Labs*

---

## Next Lesson

Your agent is built, published and monitored. Next, connect it to your app so users can choose which agent answers.

**[→ Lesson 4.2.2: Add Your Foundry Agent to the App and Choose Who Answers](../4.2.2-connect-your-app-to-foundry-agent/Readme.md)**
