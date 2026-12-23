# Lab 5.2: Fine-Tuning Your Agent in Azure AI Foundry

![image](./assets/banner.png)

## Table of Contents

- [The Problem: Your Agent is Doing Too Much](#the-problem-your-agent-is-doing-too-much)
- [Why Rewriting the Prompt Won't Fully Fix It](#why-rewriting-the-prompt-wont-fully-fix-it)
- [What Fine-Tuning Actually Does](#what-fine-tuning-actually-does)
- [Phase 1: See the Problem First-Hand](#phase-1-see-the-problem-first-hand)
- [Phase 2: Fine-Tune the Model](#phase-2-fine-tune-the-model)
- [Phase 3: Switch Your Agent to the Fine-Tuned Model](#phase-3-switch-your-agent-to-the-fine-tuned-model)
- [Phase 4: See the Improvement](#phase-4-see-the-improvement)
- [Before and After](#before-and-after)
- [What You Actually Built](#what-you-actually-built)
- [Let's Learn Some More Fine-Tuning Methods](#lets-learn-some-more-fine-tuning-methods)

---

## Overview

In Week 4 you built a Contract Review Agent in Azure AI Foundry and connected it to your web application. People can open the app, upload a contract, and ask questions. That's a real, working product.

You also set up **continuous evaluation** (Lab 4.2.1), so Foundry scores your agent's real conversations on quality criteria such as relevance, coherence and task adherence. Evaluation answers the question *"how well is my agent doing?"* and it flags where the answers fall short.

But an evaluation only **finds** the problem. It doesn't fix it. When the scores or the traces show your agent over-answering, or drifting from what the user actually asked, you have to decide what to change.

That's what this lab is about. You'll take a weakness your evaluation surfaced, understand why it happens, and then fix it at the source, not by patching code or rewriting prompts, but by teaching the model itself to behave differently. That process is called **fine-tuning**.

**The loop you're completing:** build the agent, evaluate it, find where it falls short, fine-tune the model on better examples, then evaluate again to confirm the improvement.

---

## Prerequisites

Before you start, make sure you have completed:

- **Week 4, Lab 4.1** — You should have an AI agent built inside Azure AI Foundry that can read contracts and answer questions.
- **Azure AI Foundry access** — You'll need to be inside your Foundry project. If you're not sure which one, open the same one you used in Week 4.
- **Sample contract downloaded** — [Download the sample contract here](https://drive.google.com/file/d/1kJpujNVGU7Bk8nu35s3BZCtAWo-gHiqb/view?usp=sharing). You'll upload this when testing.

---
## The Problem: Your Agent is Doing Too Much

Consider a simple factual question asked against a contract:

> **How long does the Company have to pay an invoice?**

It's a one-sentence answer buried somewhere in the document. The expected response is something like: *"The Company has 30 days from the invoice date to make payment."*

Here's what the agent actually returns:

![image](./assets/1.png)

The response is several paragraphs long. It mentions payment terms, yes — but it also includes a risk analysis, a risk score out of 10, notes about what to watch out for, and general advice about contract negotiations. None of that was asked for.

**The agent isn't wrong — it's just doing way more than required.**

This happens because the base model (gpt-4.1) was trained to be helpful in a general sense. When it sees a legal contract and a question, its instinct is to give everything it knows about the topic. It doesn't know that for this use case, only the fact from the document is needed — not a full legal briefing.

---

## Why Rewriting the Prompt Won't Fully Fix It

You might be thinking: *"Can't I just tell the agent to be more concise in the system prompt?"*

You can try, and it helps a little. But the model keeps falling back into its old patterns — especially with complex questions, edge cases, or when users phrase things differently than expected. The root cause isn't the instruction; it's the model's deeply trained default behavior.

**Fine-tuning changes the default behavior itself.** Instead of fighting the model's instincts every time, you teach it new instincts. You show it dozens of examples of the exact pattern you want — question + contract → direct factual answer — and it learns to do that automatically, even without heavy prompting.

---

## What Fine-Tuning Actually Does

Think of it this way. The base gpt-4.1 model knows a lot — but without guidance, it tends to over-explain every answer and add commentary you didn't ask for.

Fine-tuning is the process of showing it examples. You go through case after case: "For this kind of question, this is the right kind of answer." After enough examples, the model internalizes the pattern. You don't need to spell it out every time.

In this lab, you'll:

1. **See the problem** — ask your current agent a simple contract question and observe the over-verbose response.
2. **Fine-tune the model** — upload training examples that show the model the right response pattern.
3. **Switch your agent to the fine-tuned model** — point your agent at the improved version.
4. **See the result** — ask the same question and compare the two responses side by side.

---


## Phase 1: See the Problem First-Hand

### Step 1: Ask Your Agent a Simple Question

**Why now**: This is the starting point. You can't judge a fix without a baseline, so before changing anything you capture how the agent behaves today. Everything after this step is aimed at closing the gap you see here.

**What you're doing**: Running your existing agent against a simple factual contract question to see exactly how it responds today — before any changes.

**Why this matters**: You need to see the before state with your own eyes so the improvement is obvious when you come back to it after fine-tuning. Take a screenshot — you'll want to compare it later.

**Action items**:

1. Go to [Azure AI Foundry](https://ai.azure.com) and open your project and click on **Build** in navbar.

2. In the left sidebar, click **Agents**.

3. Open the contract-review agent you built in Week 4.

![image](./assets/4.png)

4. In the agent playground on the right, upload the sample contract using the file upload button.

5. Once the contract is uploaded, type this question in the chat box and press Enter:

> **How long does the Company have to pay an invoice?**

6. Read the full response carefully. Notice: how many paragraphs did it write? Did it mention risks? Did it give a score or recommendations?

![image](./assets/1.png)

**Output**: You've seen the problem first-hand. The response is technically accurate but far too verbose for a simple factual question. It includes risk analysis, recommendations, and scores that no one asked for.

**Up next**: Now you fix it. In Phase 2 you'll train a new version of the model on examples of the right behavior.

---

## Phase 2: Fine-Tune the Model

Now that you've seen the problem — the agent returning a full legal briefing when a single sentence would do — the next step is to fix it. That's what fine-tuning is for.

### Step 2: Open the Fine-Tuning Section

**Why now**: In Step 1 you saw the problem, and a prompt tweak won't fix it (see above). The fix is to change the model itself, and that happens in the Training section, not in the agent screen where you just were.

**What you're doing**: Navigating to the fine-tuning feature inside Azure AI Foundry where you'll create the training job.

**Why this matters**: Fine-tuning is a separate workflow from building agents — it lives in its own section of Foundry. You need to find it before you can do anything else.

**Action items**:

1. In the left sidebar of your Azure AI Foundry project, scroll down to the **Improve** section and click **Training**.

2. You'll see a screen listing any previous training jobs. Click the **Train** button in the top right corner.

![image](./assets/28.png)

**Output**: A multi-step form opens. This is where you'll configure your training job.

**Up next**: The first screen of the form asks which model and method to use.

---

### Step 3: Fill In the Basic Details

**Why now**: You've opened the training form. Before it asks for any data, it needs to know *what kind* of training this is and *which model* to train, because the datasets in the next step must match those choices.

**What you're doing**: Setting the three core settings that define what kind of fine-tuning job this will be and which model you're training.

**Why this matters**: These three choices determine which model gets trained and how. They're set once at the start and can't be changed later without starting a new job, so it's worth understanding what each one means before clicking through.

**Action items**:

1. You'll see a form with three fields. Fill them in exactly as shown below:

| Setting | Value to Select | Why |
|---|---|---|
| **Customization method** | Supervised | You're training the model by showing it labeled examples — a question, a contract, and the correct answer. This is the standard, most reliable method for teaching a model a specific behavior. |
| **Model** | gpt-4.1 | This is the same model your current agent uses. You're making a fine-tuned version of it, so the two responses are directly comparable. |
| **Training type** | Data Zone | This runs the training on Microsoft's managed infrastructure, which handles the compute for you. You don't need to set up servers or worry about resources. |

![image](./assets/9.png)

2. Once all three are filled in, click **Next**.

**Output**: Basic details confirmed. The form moves to the dataset upload step.

**Up next**: With the job defined, you give it the examples to learn from.

---

### Step 4: Upload Your Training and Validation Datasets

**Why now**: The job type and base model are set, so the form now needs the examples. This is the heart of fine-tuning: the model can only learn the direct-answer pattern from examples you show it.

**What you're doing**: Giving the model the examples it will learn from — one set for training and one for checking its progress.

**Why this matters**: Fine-tuning is a learning process. The training dataset is the textbook — the model reads through it and adjusts its behavior to match the examples. The validation dataset is the practice test — the model checks itself against examples it hasn't seen, so you can tell whether it's genuinely learning or just memorizing.

**Action items**:

1. Download both dataset files from the links below and save them to your desktop:

| File | Download Link | Purpose |
|---|---|---|
| Training dataset | [Download training data](https://drive.google.com/file/d/1Mpc9OMFf9w41HAXG0LaPPtic_iwt3-9s/view?usp=sharing) | The examples the model learns from — questions paired with the kind of direct, grounded answers you want |
| Validation dataset | [Download validation data](https://drive.google.com/file/d/1ZkdyJeZFySRxDSf2sNvkY0KF5sJhnX2g/view?usp=sharing) | A separate set of examples the model doesn't learn from but checks itself against — this tells you if training is working |

2. On the datasets screen, click **Upload** under **Training dataset** and select the training file you downloaded.

3. Click **Upload** under **Validation dataset** and select the validation file.

4. Wait for both files to show a green checkmark.

![image](./assets/12.png)

5. Click **Next**.

**Output**: Both datasets are uploaded. The model now has everything it needs to learn from.

**Up next**: One last screen of training settings before you submit.

---

### Step 5: Review the Optional Settings

**Why now**: The model and data are in place, so all that's left is *how* training runs. This is the last screen before you submit, so you check the defaults and turn on auto-deploy, which saves you a manual deployment later in Step 8.

**What you're doing**: Looking at the advanced training controls and leaving them at their defaults.

**Why this matters**: These settings control exactly how the training process runs — things like how many times the model goes through the data and how aggressively it updates itself. The defaults are carefully tuned for most use cases. Changing them without a specific reason often makes results worse, not better. Leave them as-is for your first run.

The form shows these settings:

| Setting | What It Does | What to Set |
|---|---|---|
| **Display name** | A label for this fine-tuning job so you can find it later | Leave it auto-generated or you can change its name |
| **Seed** | A random starting point for the training process | Keeping it random ensures a fair, unbiased run |
| **Automatically deploy model after job completion** | Whether Foundry deploys the trained model as soon as training finishes | **Turn this ON** — Foundry will automatically deploy the fine-tuned model when training completes, so it's ready to use immediately without a separate deployment step |
| **Deployment type** | The environment the model is deployed to | Select **Global Standard** — this deploys the model to a globally distributed endpoint suitable for connecting to your agent |
| **Hyperparameter tuning** | Whether Foundry experiments with different training settings automatically | Not needed for a first run — keep simple |
| **Batch size (1–256)** | How many training examples the model sees at once before updating | Default is tuned for stability; changing it can cause unstable training |
| **Number of epochs (1–100)** | How many times the model reads through the full training dataset | Too few and it doesn't learn enough; too many and it over-corrects. Default balances both. |
| **Learning rate multiplier (0.01–10.00)** | How big each update step is during training | Too high and the model overshoots; too low and it barely changes. Default is safe. |

![image](./assets/13.png)

**Action items**:

1. Read through the settings — no changes needed.
2. Click **Submit**.

**Output**: Your fine-tuning job is submitted. Foundry now takes over.

**Up next**: Training takes time, so you monitor it until it completes.

---

### Step 6: Wait for Training to Complete

**Why now**: You submitted the job in Step 5, but nothing can use the new model until training finishes. This step is the pause between configuring the job and using its result.

**What you're doing**: Monitoring the training job as it moves through its three stages.

**Why this matters**: Fine-tuning takes real time — this isn't instant. The model is running through your training data, adjusting itself, and checking its progress. You'll watch it move through three stages:

**Queued** → The job is waiting for compute resources to become available.

**Running** → Training is actively happening. The model is going through your examples and updating itself.

**Completed** → Training is done. Your fine-tuned model is ready to use.

**Action items**:

1. After submitting, you'll see your job appear in the fine-tuning list with the status **Queued**.

2. After a few minutes, the status changes to **Running**. This is where the actual learning happens — you can step away and come back.

3. When training finishes, the status updates to **Completed**. You'll see your new fine-tuned model listed here with its name and configuration details.

![image](./assets/17.png)

> **Note**: Fine-tuning takes longer than most operations in Foundry. Depending on the size of your dataset and current queue, it can take anywhere from 20 minutes to a couple of hours. Don't keep refreshing — step away and check back.

**Output**: Your fine-tuned model is ready. It has learned the response pattern from your training examples and is now a separate model deployment you can attach to your agent.

**Up next**: The model is trained, so now you connect it to your agent (Phase 3).

---

## Phase 3: Switch Your Agent to the Fine-Tuned Model

### Step 7: Open Your Agent

**Why now**: The fine-tuned model exists, but your agent is still pointing at the base gpt-4.1, so it will keep over-answering. The model and the agent are separate, so you go back to the agent to connect them.

**What you're doing**: Going back to your existing agent to swap out the model it uses.

**Why this matters**: Your agent and your model are separate things. The agent is the configuration — the instructions, the tools, the behavior rules. The model is the brain that processes requests. Right now, your agent's brain is the base gpt-4.1. You're about to upgrade it to the fine-tuned version without touching anything else about your agent.

**Action items**:

1. In the left sidebar, click **Agents**.

2. Click on your contract-review agent to open it.

---

### Step 8: Select Your Fine-Tuned Model

**Why now**: You're inside the agent from Step 7. Swapping the model here is the one change that applies everything training taught the model, without touching the agent's instructions or tools.

**What you're doing**: Switching your agent from the base gpt-4.1 to the fine-tuned version you just trained.

**Why this is simpler now**: Because you enabled **Automatically deploy model after job completion** in Step 5, your fine-tuned model was already deployed as soon as training finished — no manual deployment step needed. It's ready to use immediately.

**Action items**:

1. In the agent configuration panel, find the **Model** dropdown at the top.

2. Select your fine-tuned model from the list. It's already deployed and ready to connect to your agent.

![image](./assets/25.png)

3. Save your agent settings.

**Output**: Your agent is now running on your fine-tuned model. Everything else about the agent — its instructions, its file search tools, its behavior — stays exactly the same. Only the underlying model has changed.

**Up next**: Re-run your Step 1 test to see whether it worked.

---

## Phase 4: See the Improvement

### Step 9: Ask the Same Question Again

**Why now**: Training and the model swap are done, but you don't know yet whether it worked. Repeating the exact test from Step 1 changes only one thing, the model, so any difference you see is down to fine-tuning.

**What you're doing**: Running the exact same test as Step 1 — same question, same contract — to see how the fine-tuned model responds differently.

**Why this matters**: This is the moment of truth. If fine-tuning worked, the response should be noticeably more focused: direct answer first, grounded in the document, no unsolicited risk scores or legal recommendations.

**Action items**:

1. In the agent playground, upload the same sample contract you used in Step 1.

2. Type the exact same question:

> **How long does the Company have to pay an invoice?**

3. Read the response carefully. Compare it to the screenshot you took in Step 1.

![image](./assets/27.png)

**Output**: The fine-tuned model answers the question directly — stating the payment term from the contract — without adding unsolicited risk analysis, recommendations, or scores. The response is shorter, more relevant, and matches what a user actually asked for.

---

## Before and After

| | Before Fine-Tuning | After Fine-Tuning |
|---|---|---|
| **Response length** | Multiple paragraphs | One to two sentences |
| **What it covers** | Payment terms + risk score + recommendations + legal advice | Payment terms from the contract |
| **Grounded in the document?** | Yes, but buried | Yes, front and center |
| **Unsolicited analysis?** | Yes | No |
| **Aligned with the question?** | Partially | Fully |

The agent didn't change. The instructions didn't change. The contract didn't change. Only the model changed — and that change ripples through every response the agent gives, for every question, automatically.

---

## What You Actually Built

You didn't just make one answer shorter. You changed how the model handles an entire class of questions. Every time someone asks a direct factual question about a contract, your fine-tuned model will now default to giving a direct factual answer — not a legal brief.

That's the difference between patching symptoms and fixing root causes.

---

## Let's Learn Some More Fine-Tuning Methods

In this lab you used **Supervised** fine-tuning. Azure AI Foundry has two more methods. All three fix a model's behavior, but each one teaches it in a different way:

| Method | In plain words |
|---|---|
| **1. Supervised (SFT)** | "Here is the right answer. Copy this style." |
| **2. Preference (DPO)** | "This answer is better than that one." |
| **3. Reinforcement (RFT)** | "Try it yourself. I will give you a score." |

### 1. Supervised fine-tuning (SFT): already covered

We have already learned this one: it is what you did in this lab, by showing the model the right answers. So let's move on to the second method.

### 2. Direct preference optimization (DPO): learn by comparison

This is the second method.

**The idea:** DPO trains the model on pairs of responses to the same prompt, one marked as preferred and one as non-preferred. The model learns to make responses like the preferred one more likely and responses like the non-preferred one less likely.

**Dataset:** [`contract_qa_dpo.jsonl`](./datasets/contract_qa_dpo.jsonl) (14 examples)

Each example has the question (`input`), a good answer (`preferred_output`) and a bad answer (`non_preferred_output`).

```json
{"input": {"messages": [
   {"role": "system", "content": "You are a contract analysis assistant..."},
   {"role": "user", "content": "Contract excerpt: ...\n\nQuestion: Who are the borrower and lender?"}]},
 "preferred_output": [{"role": "assistant", "content": "The Borrower is TIDES ON BOCA RATON NORTH OWNER, LLC, and the Lender is ACM CRE FUND I-L, LP."}],
 "non_preferred_output": [{"role": "assistant", "content": "The Borrower is ACM CRE FUND I-L, LP, and the Lender is TIDES ON BOCA RATON NORTH OWNER, LLC."}]}
```

Look closely: the bad answer sounds confident but swaps the two parties. The bad answers in this file were written on purpose, to show mistakes a model could make.

**Use it when** the model is mostly right but keeps repeating a certain kind of mistake.

### 3. Reinforcement fine-tuning (RFT): learn by scoring

**The idea:** RFT does not provide the model with a target response. The model generates an answer, a **grader** scores it against defined criteria, and training adjusts the model to achieve higher scores.

**Dataset:**
- [`contract_qa_rft_train.jsonl`](./datasets/contract_qa_rft_train.jsonl) (10 examples to learn from)
- [`contract_qa_rft_validation.jsonl`](./datasets/contract_qa_rft_validation.jsonl) (4 examples to test on)
- [`rft_python_grader.py`](./datasets/rft_python_grader.py) (the grader)

Each example has a question but no `assistant` answer. Instead, it carries the facts the grader checks:

```json
{"messages": [{"role": "user", "content": "You are a contract analysis assistant... Question: What extension dates are available under Section 2.9?"}],
 "reference_answer": "The Borrower may extend the Stated Maturity Date to June 9, 2026 ... June 9, 2027 ...",
 "key_facts": ["June 9, 2026", "June 9, 2027"],
 "forbidden_phrases": ["without conditions"]}
```

The instructions sit inside the `user` message, because the model used for this method (`o4-mini`) does not take a `system` message here.

**How the grader gives points** (from 0 to 1):

| What it checks | Points |
|---|---|
| Are the key facts in the answer? | Up to 0.7 |
| Is the right section number mentioned, when one is expected? | 0.2 |
| Is the answer short (60 words or fewer)? | 0.1, or 0.05 if longer |

The score is **0** if the answer is empty, has no key facts, uses a forbidden phrase, or starts with the wrong `Yes` or `No`.

**Start with SFT.** Move to DPO if the same mistakes keep coming back. Choose RFT when you can score answers reliably. 


reference:- [Microsoft Foundry fine-tuning documentation](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/fine-tuning)
