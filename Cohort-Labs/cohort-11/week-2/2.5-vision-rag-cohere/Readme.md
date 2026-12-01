# Lab 2.5: Vision RAG: Ask Questions About Charts and Tables with Cohere Embed v4 and Command-A Vision

![banner](./assets/vision-rag-flow.png)

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Why Text RAG Is Not Enough](#why-text-rag-is-not-enough)
- [The Two Pipelines You'll Build](#the-two-pipelines-youll-build)
- [What's Inside the Workflow](#whats-inside-the-workflow)
- [Import the Workflow](#import-the-workflow)
- [Set Up Your Credentials](#set-up-your-credentials)
- [Test Everything](#test-everything)
- [What You Learned](#what-you-learned)
- [Troubleshooting Steps](#-troubleshooting-steps)

---

## Overview

In Lab 2.1 you built RAG for **text**: contract → chunks → embeddings → search → answer. But a lot of real documents carry their meaning in **charts, graphs and tables**, and once you convert a page to text, most of that meaning is lost.

In this lab you build **Vision RAG**. Instead of embedding text, you embed the **page images themselves**, retrieve only the pages that match a question, and let a **vision model** read those pages to answer.

**Page images → embed each image → store vectors in Qdrant → find the matching pages → vision model reads them → answer with thumbnails**

The sample document is a United Nations *Technology and Innovation Report 2025* (pages full of charts). By the end, you'll have a chat agent that answers questions about graphs and shows you the exact pages it used.

**Time:** ~45 minutes

---

## Prerequisites

✅ **Lab 2.1 complete** (or at least read): you understand chunks, embeddings and vector stores. [Go to Lab 2.1](../2.1-understanding-RAG/Readme.md).

✅ An **n8n account** (cloud or self-hosted), the same one from Week 1.

✅ A **Cohere account and API key**. Sign up at [dashboard.cohere.com](https://dashboard.cohere.com), then go to **API Keys** and copy your key. A free trial key works, but it is rate-limited, so the workflow sends pages in batches of 5.

✅ A **Qdrant vector database**. The easiest option is a free cluster at [cloud.qdrant.io](https://cloud.qdrant.io). Once it's created, copy the **cluster URL** and create an **API key**.

✅ The **Qdrant community node** installed in n8n (the ingestion half of the workflow uses it). See [Set Up Your Credentials](#set-up-your-credentials).

✅ **The workflow file**: [download vision-rag-cohere-workflow.json](https://pragyaallc-my.sharepoint.com/:u:/g/personal/anushka_srivastava_legalgraph_ai/IQBYv_jk-UFhR4l6iyMbrRoKAcCe1imbtNjPbDyaDnLSZdw?e=Ig6Ie4).

---

## Why Text RAG Is Not Enough

Imagine asking *"Which regions invest most in AI, according to the chart?"* The answer lives in a bar chart. A text pipeline would:

1. Convert the page to text, and lose the bars, axes and legend.
2. Chunk and embed whatever text is left.
3. Retrieve a chunk that mentions "AI investment" but not the numbers in the chart.

**Vision RAG** keeps the page as an image the whole way through:

| | **Text RAG (Lab 2.1)** | **Vision RAG (this lab)** |
|---|---|---|
| **What is embedded** | Text chunks | Page images |
| **Embedding model** | OpenAI text embeddings | Cohere **Embed v4** (multimodal) |
| **What retrieval returns** | Chunks of text | **Image URLs** |
| **Who reads the result** | A normal chat model | A **vision model** (Command-A Vision) |
| **Best for** | Contracts, articles | Charts, graphs, tables, scanned pages |

> **Why a second step?** A normal AI agent can only read text, and the vector store only returns image URLs. So the answer needs two steps: (1) search finds the right image URLs, (2) a vision model opens those images and answers.

---

## The Two Pipelines You'll Build

Just like Lab 2.1, the system is two pipelines: file once, search every time.

| | **Pipeline 1: Ingestion** (the filing) | **Pipeline 2: Chat** (the looking-up) |
|---|---|---|
| **When it runs** | Once, when you click Execute | Every time someone asks a question |
| **What it does** | Downloads each page image, converts it to base64, embeds it with Cohere Embed v4, and stores the vector plus the image URL in Qdrant | Decides if the question needs the report. If yes: searches Qdrant, sends the top images to Command-A Vision, and replies with the answer plus thumbnails |
| **Key nodes** | Batch 5 → Download Page → Base64 → Embed v4 → Qdrant | AI Agent → If → Qdrant search → Command-A Vision → Respond to Chat |

---

## What's Inside the Workflow

Here is the full workflow on the n8n canvas. The top row is the ingestion pipeline and the bottom row is the chat pipeline, grouped by numbered sticky notes.

![The full workflow on the n8n canvas](./assets/n8n-workflow-overview.png)

### Which images does it use by default?

Out of the box the workflow ingests **16 page images** from the United Nations *Technology and Innovation Report 2025: Inclusive Artificial Intelligence for Development* ([read the full report on UNCTAD](https://unctad.org/isar/publication/technology-and-innovation-report-2025)). They are pre-made **PNG screenshots** of report pages (pages 19–21, 23–26, 89–91 and 101–106, the ones full of charts and tables), hosted on Cloudinary. You don't need to download or upload anything: the list of image URLs sits inside the second node, **Technology and Innovation Report 2025**. For example, the first page it uses is [this image](https://res.cloudinary.com/daglih2g8/image/upload/v1754172521/n8n-workflows/tir2025_en_19_hgxqxn.png) (report page 19), which you can open in your browser to see exactly what gets indexed.

This is why the sample questions are about AI trends, adoption and market size: the chart pages are exactly what gets indexed. Anything not on those 16 pages can't be answered.

You can now retrieve over images as well as text. Try swapping in your own document: split a PDF into page images (PNG), host them somewhere with public URLs, replace the list in the **Technology and Innovation Report 2025** node, and re-run ingestion.

### Pipeline 1: Ingestion flow (runs once)

```
Execute workflow → Technology and Innovation Report 2025 → Split Out Urls → Batch 5 → Page Ref
→ Download Page → Convert Image to Base64 → Image Embeddings (Cohere Embed 4)
→ Prepare Points → Aggregate Points → Insert Points ─┐
                                    ▲                │
                                    └── next batch ──┘
```

After each batch of 5 pages is stored, **Insert Points** hands control back to **Batch 5**, which sends the next 5, until all 16 pages are done.

| # | Node | What it does | Settings to know |
|---|---|---|---|
| 1 | **When clicking 'Execute workflow'** | Manual trigger that starts ingestion. | Click **Execute** on the canvas to run it. |
| 2 | **Technology and Innovation Report 2025** | Holds the list of page image URLs as one `url` array. This is the "document" being indexed. | Edit this list to index different images. |
| 3 | **Split Out Urls** | Turns the one array of 16 URLs into 16 separate items, one per page. | Field to split: `url` |
| 4 | **Batch 5** | Sends the pages onward 5 at a time, so Cohere's trial rate limit isn't hit. | Batch size: `5` |
| 5 | **Page Ref** | An empty pass-through node. It only keeps a clean reference to the current page URL so **Prepare Points** can read it later. | None |
| 6 | **Download Page** | Fetches each page image from its URL. | Method GET, URL `{{ $json.url }}` |
| 7 | **Convert Image to Base64** | Converts the downloaded image file into a base64 text string, which Cohere's API expects. | Binary to property |
| 8 | **Image Embeddings with Cohere Embed 4** | Sends the image to Cohere and gets back its **embedding**, a list of 1536 numbers describing what the page shows. | `POST api.cohere.com/v2/embed`, model `embed-v4.0`, `input_type: image` |
| 9 | **Prepare Points** | Keeps only what Qdrant needs: an `id`, the image `url` and the `embedding`. | 3 fields set |
| 10 | **Aggregate Points** | Merges the 5 items of the batch into one `points` list, so they're inserted in a single call. | Output field: `points` |
| 11 | **Insert Points** | Saves each vector in Qdrant, with the image URL stored as its payload (`content`). | Upsert Points into `visionRagExample` |
| 12 | **Create Collection** | One-time setup: creates the empty `visionRagExample` collection. Not connected to the flow, you run it by hand. | Size `1536`, distance `Cosine` |

### Pipeline 2: Chat flow (runs on every question)

```
When chat message received → AI Agent (Command-R + Memory + Report Tool) → If has Tool Call?
   ├─ YES → Get Query → Quick Confirmation → Get Relevant Images (+ Embeddings)
   │        → Aggregate Results → Image Understanding via Command-A-Vision → Respond to Chat
   └─ NO  → Respond to Chat1  (plain answer)
```

| # | Node | What it does | Settings to know |
|---|---|---|---|
| 1 | **When chat message received** | Starts the flow whenever someone sends a chat message. | Response mode: *Using Response Nodes* |
| 2 | **AI Agent** | The "receptionist". It reads your message and decides: answer directly, or call the report tool. | **Return Intermediate Steps** must stay on |
| 3 | **Chat Model via Command-R** | The language model that powers the agent's decisions. | Model `command-r` |
| 4 | **Technology Innovation Report Tool** | A tool the agent can call when a question needs the report. It does no work itself (returns "ok"); its only job is to signal "search the document" and pass along the question. | Don't rename it, the If node looks for this name |
| 5 | **If has Tool Call?** | Checks whether the agent called the report tool. Yes → search branch, no → plain reply. | Looks for `Technology_Innovation_Report_Tool` |
| 6 | **Get Query** | Pulls the user's question out of the tool call. | Sets `tool` and `query` |
| 7 | **Quick Confirmation** | Immediately shows *"Please wait while I search the document..."* so you aren't staring at a blank chat. | Plain chat message |
| 8 | **Get Relevant Images** | Turns your question into an embedding and finds the **closest page images** in Qdrant. This is the retrieval step. | Mode: load, collection `visionRagExample` |
| 9 | **Embeddings** | Sub-node of Get Relevant Images. It embeds your question with the same model used at ingestion, so questions and pages can be compared. | Model `embed-v4.0` |
| 10 | **Aggregate Results** | Gathers the matching images into one list. | All item data |
| 11 | **Image Understanding via Command-A-Vision** | Sends your question **plus the retrieved page images** to a vision model, which reads the charts and writes the answer. | `POST api.cohere.com/v2/chat`, model `command-a-vision-07-2025` |
| 12 | **Respond to Chat** | Shows the vision model's answer, then a **Sources** row of clickable page thumbnails. | Uses **Simple Memory** |
| 13 | **Respond to Chat1** | For the "no search needed" branch: just shows the agent's normal reply. | Uses **Simple Memory1** |
| 14 | **Simple Memory / Simple Memory1** | Remember the conversation per chat session so follow-up questions make sense. | Keyed by session ID |

> **Why two models?** Command-R (text) decides *whether* to search; Command-A Vision (image) *reads* the pages. Embed v4 sits between them, turning pages and questions into comparable numbers.

> The coloured sticky notes on the canvas (numbered 1–7) group these nodes in the same order. Use them as a map while you explore.

---

## Import the Workflow

**Step 1. Create a new workflow.** In n8n, click **Create Workflow** to open a blank canvas.

![Create a new workflow](./assets/import-new-workflow.png)

**Step 2. Import the file.** Click the **three-dot menu (⋮)** in the top-right corner, choose **Import from file**, and select the `vision-rag-cohere-workflow.json` file you downloaded in the prerequisites. (You can also open the JSON, copy everything, click the canvas, and paste with `Cmd/Ctrl + V`.)

![Import from file](./assets/import-from-file.png)

All 25 nodes load onto the canvas, grouped by numbered sticky notes. The top row is the **ingestion** pipeline and the bottom row is the **chat** agent.

![The imported workflow](./assets/00-overview.jpg)

**Step 3. Install the Qdrant node.** Nodes with a Qdrant logo show *"Install this node to use it"*. Open one (for example **Insert Points**) and click **Install**. Then set up your Qdrant and Cohere accounts in the next section.

![Qdrant community node needs installing](./assets/10-insert-points.jpg)

> Installing community nodes needs the owner/admin of your n8n instance. If the button is missing, ask them, or see [Troubleshooting](#-troubleshooting-steps).

---

## Set Up Your Credentials

The workflow needs two accounts: **Qdrant** (stores the page vectors) and **Cohere** (embeds the images and reads them). The imported file contains placeholders, so you connect your own keys.

### Part A: Qdrant (vector database)

**Step 1. Create a Qdrant account.** Go to [cloud.qdrant.io](https://cloud.qdrant.io/) and choose **Continue with Google**.

![Qdrant login](./assets/qdrant-login.png)

**Step 2. Fill in the basic details.** Enter your name and account name, then click **Continue**. Company name can stay empty.

![Qdrant: tell us about yourself](./assets/qdrant-about-you.png)

**Step 3. Tell us more about yourself.** Pick any role and options (for example *Student/Researcher*, *RAG*, *Learn / Explore*) and click **Continue**.

![Qdrant: tell us more about yourself](./assets/qdrant-tell-us-more.png)

**Step 4. Create a free cluster.** Under **Free Cluster**, enter a name (for example `n8n-rag`) and click **Create**.

![Create a free cluster](./assets/qdrant-create-cluster.png)

**Step 5. Create an API key.** Open your cluster and switch to the **API Keys** tab.

![Qdrant API Keys tab](./assets/qdrant-api-keys-tab.png)

Click **Create**, keep the defaults, and click **Create** again.

![Create API key](./assets/qdrant-create-api-key.png)

**Step 6. Copy the API key and the Cluster Endpoint.** Copy both from the *API Key Created* box. The key is shown only once, so paste it somewhere safe before you click **Close**.

![API key and cluster endpoint](./assets/qdrant-key-and-endpoint.png)

**Step 7. Add them to n8n.** After you click **Install** on the Qdrant node (previous section), open each of these three nodes, click **Create new credential**, paste the **API Key** and the **Cluster Endpoint** (as the REST URL), and **Save**:

- **Insert Points**
- **Create Collection**
- **Get Relevant Images**

![Qdrant credential in n8n](./assets/n8n-qdrant-credential.png)

Once saved, the other two nodes can simply select the same credential from the dropdown.

![Insert Points with the Qdrant credential](./assets/n8n-insert-points.png)

### Part B: Cohere (embeddings and vision model)

**Step 1. Log in to Cohere.** Go to [dashboard.cohere.com](https://dashboard.cohere.com/welcome/login) and choose **Continue with Google**.

![Cohere login](./assets/cohere-login.png)

**Step 2. Enter your name.** Type your first and last name and click **Continue**. You can **skip** the second and third steps.

![Cohere: first and last name](./assets/cohere-name.png)

**Step 3. Copy your API key.** In the left menu click **API Keys**, then click the **eye icon** next to the `default` trial key to reveal it, and copy it.

![Cohere API Keys](./assets/cohere-api-keys.png)

**Step 4. Add it to n8n.** Open these two nodes, click **Connect to Cohere**, paste the key, and **Save**:

- **Image Embeddings with Cohere Embed 4**
- **Image Understanding via Command-A-Vision**

![Cohere credential prompt on the Embed 4 node](./assets/07-embed-v4.jpg)

Two more Cohere nodes (**Chat Model via Command-R** and **Embeddings**) use the same credential. Select it from the dropdown if they still ask for one.

---

## Test Everything

Every credential is set, so now you run the workflow.

### Step 1: Create the Qdrant collection (once)

Open the **Create Collection** node and click **Execute step**.

![Create Collection node](./assets/n8n-create-collection.png)

A *collection* is the table that holds your vectors. This step creates an empty one named `visionRagExample` (1536 dimensions, Cosine distance, matching Embed v4). It has to exist **before** ingestion, otherwise there is nowhere to insert the page vectors.

> Run this **once**. Running it again returns an "already exists" error, which is harmless.

![Execute step](./assets/n8n-execute-step.png)

### Step 2: Run ingestion (file the pages)

Close the node and click **Execute** at the bottom of the canvas.

![Execute workflow](./assets/n8n-execute-workflow.png)

This embeds every page image and stores it in Qdrant. The vector store has to be filled first, because an empty one can't be searched. Watch the nodes get green checks as pages flow through in batches of 5.

When the run is complete, the **Logs** panel shows *Success* and every node has a green check.

![Ingestion complete](./assets/n8n-ingestion-complete.png)

**How to check it worked:** open your Qdrant dashboard → **Collections → visionRagExample**. You should see one point per page (the template ships with 16 sample pages).

### Step 3: Ask it questions

When the whole run has finished, click **Open chat** and ask:

> **Summarize the main chart on AI trends.**

You'll first see *"Please wait while I search the document..."*, then an answer based on the charts, followed by a **Sources** row of page thumbnails. Click a thumbnail to open the exact page the vision model read.

![Chat answer with source thumbnails](./assets/n8n-chat-answer.png)

Try a few more:

1. **"Hi, what can you do?"**: the agent answers normally and does **not** search.
2. **"What does the report say about AI adoption across regions?"**: a full search plus thumbnails.

Open the **Executions** tab to watch the path: Chat Trigger → AI Agent → If → Get Query → Quick Confirmation → Get Relevant Images → Aggregate → Command-A Vision → Respond to Chat.

### What to look for

| You should see | It means |
|---|---|
| "Please wait while I search..." first | The agent decided the question needs the report |
| Thumbnails under **Sources** | Those are the images the vision model actually read |
| Normal reply with no thumbnails | The agent decided no search was needed |

---

## What You Learned

| Concept | What it means | Why it matters |
|---|---|---|
| **Multimodal embeddings** | One embedding model (Embed v4) turns images, not just text, into vectors | Charts and tables keep their meaning instead of being flattened to text |
| **Image retrieval** | The vector store returns image URLs, not text | Retrieval is cheap; only the matching pages reach the expensive vision model |
| **Vision model** | Command-A Vision reads the retrieved images alongside the question | It can answer from graphs, tables and layouts directly |
| **Routing with tools** | The agent calls a tool only when the report is needed; an **If** node switches to the vision branch | Small talk costs nothing, same lesson as agentic RAG in Lab 2.2 |
| **Respond to Chat** | A node that controls the final message, including thumbnails | You decide how sources are shown to the user |

---

## 🔧 Troubleshooting Steps

**"Install this node to use it" on the Qdrant nodes**

Open the node and click **Install** (needs instance owner/admin). On self-hosted n8n you can also go to **Settings → Community nodes → Install** and enter `n8n-nodes-qdrant`.

---

**Model dropdown shows "Error fetching options from Cohere Chat Model"**

No Cohere credential is connected yet. Click **Connect to Cohere** and paste your API key. The error clears once the key is valid.

---

**Embed v4 returns a 429 / rate limit error**

Trial keys have low limits. The workflow already sends 5 pages at a time; wait a minute and execute again, or upgrade to a production key.

---

**"Vector dimension mismatch" when inserting or searching**

The collection must be **1536** dimensions with **Cosine** distance, and the search node's **Embeddings** must use `embed-v4.0`. Delete the collection and re-run **Create Collection** if you created it differently.

---

**Chat answers without searching, or never shows thumbnails**

The If node looks for a tool call named `Technology_Innovation_Report_Tool`. Don't rename the **Technology Innovation Report Tool** node, or the match breaks. Also keep **Return Intermediate Steps** switched on in the AI Agent.

---

**Chat searches but the answer is empty**

Check that ingestion ran first and that **Get Relevant Images** points at the `visionRagExample` collection.

---

## Reference

- Original template: [n8n.io/workflows/6961](https://n8n.io/workflows/6961-vision-rag-and-image-embeddings-using-cohere-command-a-and-embed-v4/)
