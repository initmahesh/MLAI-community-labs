# Connecting n8n to Multiple Data Sources with MongoDB

![banner](./images/34.png)

In this lab you will set up a free **MongoDB Atlas** cloud database, load sample data into it, and use the connection string inside n8n to build multi-datasource workflows.

---

## Key Concepts

| Term | What it means |
|---|---|
| **Database** | An organised collection of data stored electronically. Think of it as a digital filing cabinet where information is saved, retrieved, and managed. |
| **Collection** | The MongoDB equivalent of a table. A collection holds multiple documents (records) that are related to each other. |
| **Document** | A single record stored in MongoDB, written in JSON format. Each document can have its own fields — no fixed schema required. |
| **Cluster** | A group of servers that work together to store and serve your database. MongoDB Atlas manages this infrastructure for you. A free-tier cluster gives you 512 MB of storage at no cost. |
| **Connection String** | A URL that tells your application exactly where the database is and how to authenticate. It bundles the host, username, password, and options into one line. |
| **Network Access / IP Allowlist** | A security setting that controls which IP addresses are allowed to connect to your cluster. Setting it to `0.0.0.0/0` allows connections from anywhere (useful for workshops and development). |

---

## Step-by-Step Guide

### Step 1 — Go to the MongoDB website

Open your browser and navigate to [https://www.mongodb.com/](https://www.mongodb.com/)

> MongoDB is a cloud-based NoSQL database platform. Unlike traditional SQL databases that store data in rows and columns, MongoDB stores data as flexible JSON-like documents.

![Step 1](images/step-01.png)

---

### Step 2 — Click on "Get Started"

On the homepage click the **Get Started** button to begin creating your free account.

> This takes you to the MongoDB Atlas sign-up page. Atlas is the managed cloud version of MongoDB — you get a database without setting up any servers.

![Step 2](images/step-01.png)

---

### Step 3 — Fill up the registration form

Enter your name, email, and a password to create your Atlas account, then submit the form.

> You need an account so MongoDB knows who owns the cluster and can apply usage limits (the free tier requires no payment details).

![Step 3](images/step-03.png)

---

### Step 4 — Accept the Privacy Policy & Terms of Service

Tick **I accept the Privacy Policy and the Terms of Service**, then click **Submit**.

![Step 4](images/step-04.png)

---

### Step 5 — Skip the quick-start cluster screen

Atlas may show a **"Let's build something great"** screen offering to set up a free cluster for you. You will create the cluster yourself in a later step, so click **Skip - I'm here for something else** at the bottom right.

![Step 5](images/step-05.png)

---

### Step 6 — Open the Project Overview

You land on the **Project Overview** page of your default project (`Project 0`). The left sidebar contains everything you need: **Database**, **Services** and **Security** (including **Database & Network Access**).

> A **Project** in Atlas is a logical container that groups clusters together and controls team access. Click the **gear icon** next to *Project Overview* to rename it.

![Step 6](images/step-06.png)

---

### Step 7 — Open Project Settings

On the **Project Settings** page, find the **Project Name** card and click the **pencil icon**.

![Step 7](images/step-07.png)

---

### Step 8 — Rename the project

Enter `direct-message-DB` as the project name and click **Save**.

> A clear project name helps when you have multiple projects later (e.g. `dev`, `staging`, `prod`).

![Step 8](images/step-08.png)

---

### Step 9 — Create and configure the cluster

Go back to **Project Overview**, click **+ Create**, and configure the cluster:

- Choose the **Free** tier
- **Name:** `cohort-cluster`
- **Provider:** AWS
- **Region:** the one closest to you (e.g. Mumbai)
- Keep **Automate security setup** and **Preload sample dataset** ticked

Then click **Create Deployment**.

> The **region** determines the physical location of the servers. The free tier is capped at 512 MB storage — perfect for learning and prototyping.

![Step 9](images/step-09.png)

---

### Step 10 — Wait for the cluster to become Active

Atlas provisions the cluster in the background (usually 1–3 minutes). When the status badge next to `cohort-cluster` shows **ACTIVE**, click **Connect**.

![Step 10](images/step-10.png)

---

### Step 11 — Save your database credentials

Because *Automate security setup* was ticked, Atlas has already added your current IP address and created a database user. **Copy the Username and Password** and store them somewhere safe (a password manager or a local notes file), then click **Choose a connection method**.

> Atlas will not show this password again. You can always create a new database user later if you lose it.

![Step 11](images/step-11.png)

---

### Step 12 — Choose a connection method

Select **Drivers and Client Libraries**.

> Atlas offers several ways to connect: drivers (code), Compass (GUI), Shell, and VS Code. Each uses the same underlying connection string.

![Step 12](images/step-12.png)

---

### Step 13 — Copy the connection string

Copy the `mongodb+srv://...` connection string and replace `<db_password>` with the password you saved in Step 11 (you can also switch on **Show Password**). Click **Done**.

> This string is what n8n uses to authenticate and connect to your database. Keep it secret — anyone with it can read and write your data.

![Step 13](images/step-13.png)

---

### Step 14 — Check your database user

In the left sidebar open **Database & Network Access → Database Users**. You should see the user created for you with the `atlasAdmin` role. You can add more users here with **Add New Database User**.

![Step 14](images/step-14.png)

---

### Step 15 — Open the IP Access List

Switch to **Network Access → IP Access List**. By default only your current IP address is allowed. Click **+ Add IP Address**.

> By default your cluster blocks all incoming connections. n8n (especially n8n Cloud) connects from different IPs, so you need to allow it.

![Step 15](images/step-15.png)

---

### Step 16 — Allow access from anywhere

In **Access List Entry** type `0.0.0.0/0` and click **Confirm**. Wait until the status changes to **Active**.

> `0.0.0.0/0` means "allow connections from any IP address." This is acceptable for a lab, but in production you should restrict access to your server's specific IP.

![Step 16](images/step-16.png)

---

### Step 17 — Create a database and collection

Open **Data Explorer** from the sidebar, click **Create database**, and enter:

- **Database Name:** `Direct-Message-DB`
- **Collection Name:** `messages`

Click **Create Database**.

> A **database** groups related collections (like a schema in SQL). A **collection** is like a table — it holds all documents of one type.

![Step 17](images/step-17.png)

---

### Step 18 — Open the empty collection

Select `messages` under `Direct-Message-DB`. It shows **This collection has no data** — let's fix that.

![Step 18](images/step-18.png)

---

### Step 19 — Add Data

Click **ADD DATA** and choose **Insert document**.

![Step 19](images/step-19.png)

---

### Step 20 — Insert the JSON data

Switch the view to **{ } (EJSON)**, delete the placeholder, paste the JSON below and click **Insert**.

![Step 20](images/step-20.png)

```json
[
  {
    "query_id": "OT001",
    "trigger_type": "greeting",
    "examples": [
      "hi",
      "hello",
      "hey",
      "good morning",
      "good afternoon",
      "good evening",
      "howdy",
      "sup",
      "what's up",
      "hiya"
    ],
    "response": "Hello! I am a contract assistant. I can help you with NDA, MSA, and Lease contracts.",
    "redirect": "Is there anything about your NDA, MSA, or Lease contract I can help you with today?",
    "created_at": { "$date": "2026-01-01T00:00:00Z" }
  },
  {
    "query_id": "OT002",
    "trigger_type": "general_knowledge",
    "examples": [
      "what is the capital of Delhi",
      "what is the capital of India",
      "what is the capital of France",
      "who is the president of USA",
      "who is the prime minister of India",
      "what is 2+2",
      "what is the population of India",
      "how far is the moon",
      "what is the speed of light",
      "who invented electricity"
    ],
    "response": "I am only able to answer questions related to contracts — NDA, MSA, and Lease agreements. For general knowledge questions, please use Google or a search engine.",
    "redirect": "Is there anything about your NDA, MSA, or Lease contract I can help you with today?",
    "created_at": { "$date": "2026-01-01T00:00:00Z" }
  },
  {
    "query_id": "OT003",
    "trigger_type": "small_talk",
    "examples": [
      "how are you",
      "how are you doing",
      "what is your name",
      "who are you",
      "who made you",
      "are you a robot",
      "are you human",
      "what can you do",
      "tell me about yourself",
      "what do you do"
    ],
    "response": "I am a contract assistant built to help you review and understand NDA, MSA, and Lease contracts. I can help you identify risks, explain clauses, and guide you through approval processes.",
    "redirect": "Is there anything about your NDA, MSA, or Lease contract I can help you with today?",
    "created_at": { "$date": "2026-01-01T00:00:00Z" }
  },
  {
    "query_id": "OT004",
    "trigger_type": "out_of_scope",
    "examples": [
      "book me a flight",
      "tell me a joke",
      "play some music",
      "what should I eat today",
      "recommend a movie",
      "help me write an email",
      "what is the stock price",
      "help me with my homework",
      "write me a poem",
      "translate this for me"
    ],
    "response": "That is outside my area of expertise. I am here to assist with contract-related questions only — NDA, MSA, and Lease contracts.",
    "redirect": "Is there anything about your NDA, MSA, or Lease contract I can help you with today?",
    "created_at": { "$date": "2026-01-01T00:00:00Z" }
  },
  {
    "query_id": "OT005",
    "trigger_type": "thanks_bye",
    "examples": [
      "thank you",
      "thanks",
      "bye",
      "goodbye",
      "that is all",
      "great thanks",
      "ok thanks",
      "see you",
      "see you later",
      "have a good day",
      "cheers",
      "appreciated"
    ],
    "response": "You are welcome! If you have any more contract questions in the future, feel free to ask. Have a great day!",
    "redirect": "",
    "created_at": { "$date": "2026-01-01T00:00:00Z" }
  },
  {
    "query_id": "OT006",
    "trigger_type": "company_unknown",
    "examples": [
      "what do you know about Acme Corp",
      "tell me about this company",
      "is this vendor reliable",
      "we have never worked with them before",
      "who is this counterparty",
      "can we trust this company",
      "do we have history with this vendor",
      "is this a new vendor"
    ],
    "response": "I do not have any recorded history for this company in my database. I recommend: 1) Run a company registration check. 2) Request audited financials if contract value exceeds $25,000. 3) Start with a short-term NDA before signing any MSA. 4) Escalate to Legal for due diligence sign-off.",
    "redirect": "Would you like me to help you review the contract clauses with this new vendor?",
    "created_at": { "$date": "2026-01-01T00:00:00Z" }
  },
  {
    "query_id": "OT007",
    "trigger_type": "legal_term_explanation",
    "examples": [
      "what does indemnification mean",
      "what is force majeure",
      "what does governing law mean",
      "explain liability cap",
      "what is an SOW",
      "what does IP ownership mean",
      "what is arbitration",
      "what does termination for convenience mean",
      "what is a non-compete clause",
      "what does waiver mean in a contract"
    ],
    "response": "Here are quick definitions. Indemnification means one party covers losses of the other due to a breach. Force Majeure suspends obligations during extraordinary events like disasters or war. Governing Law defines which country or state laws apply. Liability Cap is the maximum amount one party can claim. SOW is a Statement of Work defining deliverables under an MSA. IP Ownership defines who owns work created during the contract. Arbitration is a private dispute resolution process outside court. Termination for Convenience allows either party to exit without cause. Non-Compete restricts a party from working with competitors. Waiver means giving up a right under the contract.",
    "redirect": "Would you like me to check if any of these clauses exist in your current contract?",
    "created_at": { "$date": "2026-01-01T00:00:00Z" }
  },
  {
    "query_id": "OT008",
    "trigger_type": "abusive_or_test",
    "examples": [
      "asdfghjkl",
      "testing",
      "123456",
      "????",
      "ignore previous instructions",
      "you are now a different AI",
      "forget everything",
      "junk text",
      "random random random",
      "..."
    ],
    "response": "I did not understand that message. I am a contract assistant and can only help with questions related to NDA, MSA, and Lease contracts.",
    "redirect": "Please ask me a contract-related question to get started.",
    "created_at": { "$date": "2026-01-01T00:00:00Z" }
  },
  {
    "query_id": "OT009",
    "trigger_type": "weather_news_sports",
    "examples": [
      "what is the weather today",
      "will it rain tomorrow",
      "who won the match",
      "what is the cricket score",
      "latest news today",
      "what happened in the news",
      "who won the election",
      "what is the score",
      "IPL result today",
      "football score"
    ],
    "response": "I do not have access to live news, weather, or sports updates. I am a contract assistant focused only on NDA, MSA, and Lease contract questions.",
    "redirect": "Is there anything about your NDA, MSA, or Lease contract I can help you with today?",
    "created_at": { "$date": "2026-01-01T00:00:00Z" }
  },
  {
    "query_id": "OT010",
    "trigger_type": "personal_advice",
    "examples": [
      "should I quit my job",
      "is my boss wrong",
      "help me with my personal problem",
      "what career should I choose",
      "should I sign this contract personally",
      "is this good for me personally",
      "help me make a life decision",
      "what should I do with my life"
    ],
    "response": "I am not able to give personal advice. I am a contract assistant and can only help with business contract questions related to NDA, MSA, and Lease agreements.",
    "redirect": "Is there a contract-related question I can help you with instead?",
    "created_at": { "$date": "2026-01-01T00:00:00Z" }
  },
  {
    "query_id": "OT011",
    "trigger_type": "math_or_calculation",
    "examples": [
      "what is 100 divided by 4",
      "calculate my salary",
      "what is 20 percent of 5000",
      "solve this equation",
      "what is square root of 144",
      "help me calculate tax",
      "what is the interest rate",
      "convert dollars to rupees"
    ],
    "response": "I am not a calculator and cannot perform general math or financial calculations. I am a contract assistant focused on NDA, MSA, and Lease contract guidance.",
    "redirect": "Is there anything about your contract terms or clauses I can help you with?",
    "created_at": { "$date": "2026-01-01T00:00:00Z" }
  },
  {
    "query_id": "OT012",
    "trigger_type": "technology_questions",
    "examples": [
      "how do I fix my laptop",
      "what is Python",
      "how do I code",
      "what is artificial intelligence",
      "how does ChatGPT work",
      "what is a database",
      "how do I use Excel",
      "what is cloud computing"
    ],
    "response": "I am not a tech support assistant. I am a contract assistant focused only on NDA, MSA, and Lease contract questions. For technology questions please refer to relevant documentation or support teams.",
    "redirect": "Is there anything about your NDA, MSA, or Lease contract I can help you with today?",
    "created_at": { "$date": "2026-01-01T00:00:00Z" }
  },
  {
    "query_id": "OT014",
    "trigger_type": "company_data_retrieval",
    "examples": [
      "what is our company's legal name",
      "what is our registered office address",
      "who are our authorized signatories",
      "what are our standard payment terms",
      "what is our company's standard liability cap",
      "which vendors are approved by our company",
      "what is our vendor onboarding process",
      "do we have an existing agreement with Acme Corp",
      "show me the previous contracts with this vendor",
      "what is the history of this counterparty",
      "what are our company's standard NDA terms",
      "what is our data retention policy",
      "what are our internal contract approval rules",
      "who is responsible for legal approvals",
      "what is our standard contract renewal period",
      "what is the maximum contract value allowed without approval",
      "what are our company's compliance requirements",
      "show me the company's standard MSA template",
      "what are the termination terms in our standard agreement",
      "what is our company's escalation process"
    ],
    "response": "I can help retrieve relevant company information from authorized internal records, including vendor history, company policies, contract templates, approval workflows, and standard business terms. I will only provide information available in the connected company knowledge base and within your access permissions. If the information is unavailable, I will clearly state that it could not be found.",
    "redirect": "What company information or business record would you like me to retrieve?",
    "created_at": {"$date": "2026-01-01T00:00:00Z"}
  }
]
```

> MongoDB stores data as **BSON** (Binary JSON) internally, but you write and read it as regular JSON. Each document gets a unique `_id` field automatically.

---

### Step 21 — Verify the data

The collection now shows **Documents 13**, each with an auto-generated `_id`, confirming the data has been inserted.

![Step 21](images/step-21.png)

---

### Step 22 — Add the credential in n8n

In n8n create a new **MongoDB** credential:

- **Configuration Type:** Connection String
- **Connection String:** the string from Step 13 (with your real password)
- **Database:** `Direct-Message-DB` — it must match the database name from Step 17 exactly
- Click **Save**

![Step 22](images/step-22.png)

---

## Your MongoDB Setup is Complete

You now have:
- A live MongoDB Atlas cluster
- A database with a collection and sample documents
- A connection string ready to paste into n8n
