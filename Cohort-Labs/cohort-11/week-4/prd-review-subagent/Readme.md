# Lab: Sub Agents — Build and Run a PRD Review Board

![banner](./images/banner.png)

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Problem](#problem)
- [Solution: A Skill with a Team of Agents](#solution-a-skill-with-a-team-of-agents)
- [Part 1: Build Your First Agent](#part-1-build-your-first-agent)
- [Part 2: Skills: Tell Your Agents How to Work](#part-2-skills-tell-your-agents-how-to-work)
- [Part 3: Inside the Board: How the Skill Runs Your Agents](#part-3-inside-the-board-how-the-skill-runs-your-agents)
- [Part 4: Test the Skill](#part-4-test-the-skill)
- [What You Learned](#what-you-learned)

---

## Overview

You have probably asked Claude to "review my PRD" before. You got one answer, from one reader, trying to check everything at once. It usually misses things, and you can't tell which things.

In this lab you will do it differently. You will first learn what an **agent** and a **skill** are, and how to build each one. Then you will build a skill called **PRD Review Board**. When you give it a PRD, it doesn't review the PRD itself. It hands the PRD to **four specialist agents** who read it at the same time, each asking one question. Then a fifth agent, the **Lead**, checks their work and merges it into one ranked list of gaps.

---

## Prerequisites

✅ **Claude Code Desktop** installed and signed in.

✅ **A PRD to review.** Any PRD you have written (or a sample one) as a file or as text you can paste.

✅ **The ready-made skill file (for the import path in Part 2).** Download it here:

👉 [Download prd-review-board.skill](https://pragyaallc-my.sharepoint.com/:u:/g/personal/anushka_srivastava_legalgraph_ai/IQBWg6nKaSeYR6uGImaRTzZyAT-vVGsz8UU0cixWBPnvmWY?e=zescpc)

Save it somewhere you can find it, like your Desktop.

---

## Problem

Picture the usual way a PM gets a PRD checked with AI: paste the document into Claude and type "review this." Claude takes it from there and decides, entirely on its own, what to look at and how.

The trouble is that "review" can mean many things. Can we build it? How can it fail? Is the user clear? Will we know it worked? When Claude decides all of that on its own, you get one long answer where it's hard to tell what was checked, what was skipped, and whether the review was structured at all. You also can't tell which gaps matter most.

---

## Solution: A Skill with a Team of Agents

![architecture](./images/architecture.svg)

### What is an agent?

An **agent** (Claude Code also calls it a **subagent**) is a specialist helper with its own job and its own rules, written in a plain text file. Claude hands it one piece of work, the agent does only that in its own separate workspace, and sends back a short report. Your main chat stays clean, and because every agent works on its own, several can run **at the same time**.

### The five agents in this lab

| Agent | Question it answers | What it does |
|-------|---------------------|--------------|
| **Engineer**  | Can we build it? | Checks that requirements are specific enough to build and test, and that data, dependencies, performance and integrations are named. |
| **Quality and Safety** | How can it fail? | Looks for missing error states, fallbacks, privacy and security rules, misuse, risky AI output and a way to roll back. |
| **Launch** | Who is it for? | Checks the target user, evidence of the problem, rollout plan, other teams involved, communication and support after launch. |
| **Metrics** | How will we know it worked? | Checks for success metrics with a baseline, a target and a time frame, and for claims with no evidence behind them. |
| **Lead** | Is the work correct? | Never reviews the PRD. Checks that every quote is real, removes anything outside a reviewer's lane, merges duplicates, ranks the gaps and runs QA. |

Each reviewer only does its own job and never sees another reviewer's work. That is what gives you four independent opinions on every PRD.

**Let's build one for ourselves and see how an agent actually works.**

---

## Part 1: Build Your First Agent

We will build the **Engineer**, the first agent in the table.

### What is inside an agent file

An agent file has two parts: a **header** for its settings and a **body** for its instructions.

```
---
name: prd-engineer-reviewer
description: Reviews a PRD for one question: can we build it?
tools: Read
model: sonnet
color: blue
---

Behavior, return format and guardrails go here, in plain English.
```

| Part | Field | What it does |
|------|-------|--------------|
| Header | `name` | What you call the agent by. |
| Header | `description` | Tells Claude what the agent is for. |
| Header | `tools` | What it is allowed to use. `Read` means it can't edit files or browse. |
| Header | `model` | Which Claude model runs it: `sonnet` for simple jobs, `opus` for harder ones. |
| Header | `color` | How you tell agents apart in the app. |
| Body | Behavior | The steps it follows. |
| Body | Return format | Exactly what it sends back, so the reader knows where everything is. |
| Body | Guardrails | What it must never do. |

### Create the agent

You don't have to write the file by hand. Ask Claude Code to create it for you.

**Step 1: Create your lab folder.**

1. Open **Claude Code Desktop** and start a new session.
2. Below the message box, click the folder button (it says **New folder**) and choose **Open a folder**.

![image](./images/7.png)

3. In the window that opens, select **Desktop** in the sidebar and click **New Folder**. Name it `prd-review` and click **Create**, then click **Open**. This is your lab folder, and the agent will be saved inside it.

![image](./images/8.png)

**Step 2: Create the agent.**

Agents live in `.claude/agents/` inside your lab folder. Paste this prompt and send it:

```
Create a project-level subagent at `.claude/agents/prd-engineer-reviewer.md`.

Configure it with:
- **Name:** prd-engineer-reviewer
- **Model:** Sonnet
- **Color:** Blue
- **Tools:** Read only
- **Description:** Reviews a PRD for build risk: can we build it? Checks
  requirement clarity, dependencies, data and integrations, performance and
  technical constraints. Use only as part of the prd-review-board skill.

**Role:**
- It is the Engineer reviewer on a PRD review board. Its one question is:
  "Can we build it?"
- It works alongside three other reviewers but cannot see their work.

**Behavior:**
- Read the whole PRD, and review it only for its own question.
- Go through an 8-point checklist and mark each row covered, partly or not in PRD:
  specific, testable requirements; named inputs, outputs and data sources with
  owners; dependencies with owners; performance and scale; integrations and
  authentication; technical constraints and non-goals; version 1 scope clear
  enough to estimate; open technical questions listed.
- Write one finding for every gap, including missing content.
- Each finding has: Issue (one sentence), Severity, Quote (copied exactly from the
  PRD, or "not in PRD" plus the nearest heading), and Fix (a concrete edit or
  question, never just "improve").
- Severity: High = cannot be built, launched or measured safely as written, or
  makes a misleading claim. Medium = a real gap that will cause rework. Low = a
  clarity or polish issue. Most severe first.

**Return format:** exactly four headings: FINDINGS, LENS SUMMARY, CHECKLIST, COUNTS.
If there are no findings, write "No findings" and still return the other three.

**Restrictions:**
- Never judge the market or the business case, and never approve or reject a launch.
- Never rewrite the PRD or change its scope.
- Never repeat the other reviewers' work, start other agents or ask the user questions.
- If the text is not a complete PRD, return only: NEEDS HUMAN: input is not a complete PRD.
- At most 12 findings and 300 words of summary.
```

You'll see `prd-review` at the bottom of the message box, which confirms you're working inside your lab folder.

![image](./images/9.png)

Claude creates the file and tells you what it set up.

![image](./images/10.png)

**Step 3: Check the agent file.**

Open the side panel, click **Files**, then open `.claude` and then `agents`. You'll find `prd-engineer-reviewer.md` there. Open it and read it. You'll recognise the header and the three body parts from above.

![image](./images/11.png)

> **Note:** Always open Claude Code in `prd-review`. In a different folder you won't see the agent, even though it was created.

### Try it

Attach a PRD to the message box (click **+** and choose your PRD file), then call the agent by name:

```
Use the prd-engineer-reviewer agent to review the attached PRD.
```

You'll see a line like **Running subagent: Engineer review of PRD**. That is your agent working in its own context. When it finishes, its report with findings comes back to the chat.

![image](./images/12.png)

When it finishes, look at the screen in two halves.

- **Right side (the agent's own workspace):** click **Report from subagent** to open it. You'll see the task Claude handed over, the PRD the agent read, and its full findings in the four headings you asked for.
- **Left side (your chat):** only a short summary came back, like "found 12 issues: 7 High and 5 Medium".

![image](./images/13.png)

This is the idea of an agent, now on your screen. The agent did the reading and the thinking in its own context, and only the result reached your main chat.

That is a complete agent. It does one job, and nothing else.

> **Tip:** if Claude says it can't find the agent, start a **new session** in the `prd-review` folder. Claude Code reads new agent files when a session starts.

---

## Part 2: Skills: Tell Your Agents How to Work

You now have one working agent, the Engineer. The full board needs four reviewers and a Lead, so the next step is to build the rest of the team. But a team of agents also needs direction: which agents to call, whether together or one by one, what to give each of them, and what to do with their reports. If you type those instructions again for every review, you will eventually leave a step out.

A **skill** solves this. It is those instructions written down once, in a file. Claude reads the skill's description, and whenever your request matches, it follows the same steps in the same order, every time. A skill can call agents, so it acts as the manager of your team.

### What is inside SKILL.md

`SKILL.md` has two parts, just like an agent file.

**1. A header**:

```
---
name: prd-review-board
description: Reviews a pasted PRD with a board of subagents ... Use this skill
  whenever the user pastes a PRD and says "review this PRD" ... Not for writing
  a PRD, reviewing code, or approving a launch.
---
```

The `description` matters most. It's how Claude decides when to use the skill, so say what the skill is for, the phrases that should trigger it, and what it is **not** for.

**2. A body**:

- **A short intro:** who the user is and what they get at the end.
- **Steps**, in order, so Claude knows what to do first, next and last.
- **Exact outputs,** like "finish with at most three lines: the link, the QA result, the top three fixes".
- **Guardrails:** a short list of what Claude must **never** do.

> **Tip:** you don't have to write a skill by hand. Describe the job and the steps you follow today, ask Claude to create the skill, then read it and edit what it writes.

### Build the PRD Review Board

Now let's make a skill that manages our agents. It will tell Claude which agents to call, in what order, what to hand each one, and what to do with their reports, so you never have to explain it again.

#### Two Ways to Get It

| | **Import the Skill** | **Build from Scratch** |
|---|---|---|
| **Best for** | Getting up and running fast | Understanding every file and setting |
| **What you do** | Upload the ready-made `.skill` file | Paste one prompt and let Claude create every file |

Both give you the same board. Pick one:

- **Short on time?** Follow [Path 1: Import the Skill](#path-1-import-the-skill), then go straight to [Part 4: Test the Skill](#part-4-test-the-skill).
- **First time?** Go to [Path 2: Build from Scratch](#path-2-build-from-scratch). Writing down the agents, steps and guardrails yourself is how it really sinks in.

#### Path 1: Import the Skill

1. Open **Claude Code Desktop** and click **Plugins**.
2. Click **Add**, then choose **Add plugins**.

![image](./images/1.png)

3. When the upload window opens, select the `prd-review-board.skill` file you downloaded in the prerequisites, then click **Upload skill**.

![image](./images/2.png)

That's it. **Skip Path 2** and go straight to 👉 [Part 4: Test the Skill](#part-4-test-the-skill). You can read [Part 3](#part-3-inside-the-board-how-the-skill-runs-your-agents) afterwards to see what is inside the skill you uploaded.

#### Path 2: Build from Scratch

This prompt makes one skill that contains the agents and a `SKILL.md` to manage them. Start a **new session** in your `prd-review` folder and paste the prompt below. Claude will create every file for you. When it's done, move on to [Part 3](#part-3-inside-the-board-how-the-skill-runs-your-agents) and then [Part 4: Test the Skill](#part-4-test-the-skill).

````
Create a project skill called prd-review-board in .claude/skills/prd-review-board/.

PURPOSE
The user is a non-technical PM. They paste a PRD. The skill does not review the PRD
itself. It splits the review into four questions, gives each one to its own agent,
runs the four agents at the same time, then calls a fifth agent (the Lead) to check
and merge their work. The result is one Artifact page with a ranked list of gaps.

FILES TO CREATE
.claude/skills/prd-review-board/
├── SKILL.md
└── agents/
    ├── engineer.md
    ├── quality-safety.md
    ├── launch.md
    ├── metrics.md
    └── lead.md

SKILL.md HEADER
name: prd-review-board
description: Reviews a pasted PRD with a board of subagents (four specialist
reviewers running in parallel plus a Lead that merges and checks their work) and
publishes one Artifact page with the ranked gaps and each agent's own review,
every finding tied to an exact PRD quote with a severity and a fix. Use whenever
the user pastes a PRD or product spec and says "review this PRD", "run the PRD
review board", "find gaps in this PRD", "stress-test this spec" or "second opinion
on this requirements doc". Not for writing or rewriting a PRD, for reviewing code,
contracts or slide decks, or for approving a launch (it reports gaps and never
approves).

THE FIVE AGENTS (one file each, with a header: name, description, tools, model, color)
1. prd-engineer-reviewer (engineer.md), tools: Read, model: sonnet, color: blue.
   Question: "Can we build it?" Checklist: requirements specific enough to build and
   test; inputs, outputs and data sources named with owners; dependencies listed
   with an owner; performance and scale stated; integrations and authentication
   identified; technical constraints and non-goals stated; version 1 scope clear
   enough to estimate; open technical questions listed.
2. prd-quality-safety-reviewer (quality-safety.md), tools: Read, model: opus,
   color: red. Question: "How can it fail?" Checklist: error, empty and bad-input
   states; fallback if a dependency or model fails; privacy, personal data and
   retention; security and access control; misuse and abuse; wrong or harmful AI
   output with human review; rollback or kill switch; compliance or legal limits.
3. prd-launch-reviewer (launch.md), tools: Read, model: sonnet, color: green.
   Question: "Who is it for?" Checklist: target user with evidence the problem is
   real; rollout plan; other teams and their tasks; communication, documentation
   and training; competitive or market context; launch risks and a go/no-go owner;
   support path after launch.
4. prd-metrics-reviewer (metrics.md), tools: Read, model: sonnet, color: orange.
   Question: "How will we know it worked?" Checklist: at least one success metric
   tied to the goal; baseline, target and time frame for each metric; measurement
   method; guardrail metrics; every numeric claim backed by a source or marked as
   an assumption; leading and lagging indicators; a review date.
5. prd-review-lead (lead.md), tools: Read, model: opus, color: purple. Never reviews
   the PRD and never adds findings of its own.

EVERY REVIEWER (agents 1 to 4) MUST
- Read the whole PRD, review it only for its own question, and go through its
  checklist marking each row covered, partly or not in PRD.
- Write one finding per gap with: Issue (one sentence), Severity, Quote (words
  copied exactly from the PRD, or "not in PRD" plus the nearest heading if the
  content is missing), and Fix (a concrete edit or question, never just "improve").
- Rate severity: High = cannot be built, launched or measured safely as written, or
  makes a claim that would mislead. Medium = a real gap that will cause rework or a
  wrong decision, but work can start. Low = a clarity or polish issue.
- Return exactly four headings: FINDINGS, LENS SUMMARY, CHECKLIST, COUNTS. If there
  are no findings, write "No findings" and still return the other three.
- Guardrails: stay in its own lens; never see or repeat another reviewer's work;
  never rewrite the PRD, change its scope, or approve or reject a launch; never
  start other agents or ask the user questions; at most 12 findings; if the input
  is not a complete PRD, return only "NEEDS HUMAN: input is not a complete PRD".

THE LEAD MUST, IN ORDER
1. Check roles: move a finding to the right lens if it is in the wrong one; delete
   any sentence that approves or rejects a launch.
2. Check quotes: search the PRD word for word. Found = verified. "not in PRD" =
   verified (missing content). Anything else = unsupported, but keep it visible.
3. Merge findings that make the same point and list every reviewer who raised it.
4. Rank: High, then Medium, then Low; more reviewers first within a severity.
5. Write one status line per lens: reviewed with N findings, no findings, or
   NOT REVIEWED with the reason.
6. Run QA, at most 2 attempts: every finding has a quote or is tagged unsupported;
   every finding has a severity; every finding has a concrete fix; no guardrail
   breaches; all four lenses present; no duplicates; no go/no-go wording.
7. Write the top three fixes, one plain sentence each.
Return headings: LENS STATUS, RANKED FINDINGS, TOP THREE FIXES, QA, COUNTS,
NOTES FOR THE PAGE.

THE STEPS IN SKILL.md (run in one go, ask nothing except in Step 0)
- Step 0, check the input: if the user asked for something else, say in one line
  that this skill only finds gaps in a pasted PRD and stop. If no PRD was pasted or
  it is under 150 words, ask once for the full text and stop. Otherwise continue.
- Step 1, prepare the PRD: keep it exactly as pasted. If over 6,000 words, split it
  by heading into parts, repeating the title and goal paragraph in each part. Tell
  the user: "Starting the review board: four reviewers will read your PRD at the
  same time."
- Step 2, call the four specialists AT THE SAME TIME: make four Agent calls in one
  message, each with a short description such as "Engineer review: can we build
  it?". Each gets only the PRD text. Never give a reviewer another reviewer's work.
  If one fails or returns NEEDS HUMAN, retry it once, then record
  "NOT REVIEWED: reason". Wait for all four before moving on and never guess a
  result. Then tell the user: "Reviewers are done. The Lead is now checking and
  merging their findings."
- Step 3, call the Lead once: give it the PRD plus the four reports word for word.
  Never call it early or twice.
- Step 4, build and publish one private, self-contained Artifact page (plain words,
  works on a phone and in dark mode, severity shown by a label as well as colour),
  with these sections in order: Start here (two or three plain sentences plus
  "Gaps found: N High, N Medium, N Low", never a go or no-go); Header (PRD title,
  date, word count, review status); Ranked gap list (a card each: rank, issue,
  severity, PRD quote, fix, who raised it, unsupported tag); Each agent's review
  (four coloured cards: blue, red, green, orange, never blank); QA report; What to
  do next (top three fixes, then "Then run the review again on the updated PRD.");
  Footer ("Gaps only. This review does not approve a launch.").
- Step 5, reply in at most three lines: the Artifact link, the QA result, the top
  three fixes.

HOW TO CALL AN AGENT (write this into SKILL.md)
Use the Agent tool, once per agent. Read the agent's file from the agents/ folder.
If the agent's name is in the list of available agent types, call it by that name
and send only the task. If it is not, call a general-purpose agent, set its model
to the one in the file's header, and use the file's Behavior and Guardrails text as
the prompt, followed by the task.

SKILL GUARDRAILS (write these into SKILL.md)
- Never review the PRD in the skill's own voice.
- Never keep a finding without an exact PRD quote or "not in PRD".
- Never approve or reject a launch, rewrite the PRD or change its scope.
- Never drop or blank a lens or a page section.
- Never call agents in a loop: each specialist once with one retry, the Lead once.
- No secrets or personal data on the page beyond the quotes needed.
- The page is private by default. Do not share it.

Write all six files in plain English, with no code. When you are done, list the
files you created.
````

When Claude finishes, it tells you it created 6 files. Open the **Files** panel, then `.claude` and `skills` and `prd-review-board`, and check that you have `SKILL.md` and five files inside `agents/`.

![image](./images/16.png)

Read `SKILL.md` once, top to bottom. If a step is missing or reads wrong, tell Claude what to change. Editing the text is how you tune a skill.

> **Optional:** copy the five agent files into `.claude/agents/` as well. Then each one shows up with its own colour in the app and can be called by name on its own, like the Engineer you built in Part 1. If you don't, the skill still works: it falls back to a general-purpose agent with the same instructions.

---

## Part 3: Inside the Board: How the Skill Runs Your Agents

The **PRD Review Board** skill is the architecture from the top of this lab, now real: it splits the review into four questions, gives each one to its own agent, and adds a fifth agent to check and merge their work.

### The structure of the skill

```
prd-review-board/
├── SKILL.md                 ← the skill itself: the steps Claude follows
└── agents/
    ├── engineer.md          ← reviewer 1: can we build it?
    ├── quality-safety.md    ← reviewer 2: how can it fail?
    ├── launch.md            ← reviewer 3: who is it for?
    ├── metrics.md           ← reviewer 4: how will we know it worked?
    └── lead.md              ← the Lead: checks and merges
```

`SKILL.md` is the one that matters most. It's the **orchestrator**: it never reviews anything, it decides who reviews and in what order. The five files in `agents/` are the team it manages.

### How they work together

Inside `SKILL.md`, the work is a numbered list of steps. Claude runs them in order without asking you anything.

| Step | What happens |
|------|--------------|
| **Step 0: Check the input** | If you didn't paste a PRD, or it's under 150 words, the skill asks once and stops. This is the only question it ever asks. |
| **Step 1: Prepare the PRD** | Keeps your PRD exactly as pasted. If it's very long, splits it into parts by heading. |
| **Step 2: Call the four specialists** | Calls Engineer, Quality and Safety, Launch and Metrics **all at once**. Each gets only the PRD. |
| **Step 3: Call the Lead** | Hands the Lead the PRD plus all four reports, word for word. The Lead checks and merges them. |
| **Step 4: Build the page** | Publishes one Artifact page with the ranked gaps and each agent's own review. |
| **Step 5: Reply** | Three lines: the link, the QA result, the top three fixes. |

Put simply:

1. **The skill is the manager.** It receives your PRD and decides the order of work. It never reviews anything.
2. **The four reviewers work side by side.** Each reads the whole PRD but looks through one lens only, and none can see the others' reports. That is why you get four independent opinions.
3. **The Lead is the editor.** It reads all four reports, checks every quote against your PRD, merges duplicates, and ranks the gaps. It adds no opinions of its own.
4. **The page is the handover.** You get one ranked list, plus each reviewer's own report so you can see who found what.

---

## Part 4: Test the Skill

Now let's see it work. We'll call the skill with your own PRD and watch the agents run.

### 1. Load the skill

Whichever path you took in Part 2, open a **new session**: click **+ New** (plus new). A fresh session is what makes Claude pick up the skill. If you built it from scratch, make sure the session is in your `prd-review` folder.

### 2. Call the skill with the PRD

1. In the message box, **upload your own PRD**: attach the PRD file you want reviewed.
2. **Invoke the skill** by typing `/prd-review-board` and sending it together with the PRD, like this:

```
/prd-review-board Run the PRD review board on the attached PRD.
```

![image](./images/3.png)

### 3. Watch the agents run

Now the skill takes over. You don't have to do anything.

1. **Claude starts the review board.** You'll see one line saying four reviewers will read your PRD at the same time.

2. **Four agents start together.** Four agent cards appear at once in the chat, one for each reviewer (blue, red, green, orange), each with a short description like "Engineer review: can we build it?". This is Step 2 of the skill, running in parallel.

![image](./images/4.png)

3. **The agents report back.** Each finishes at a different time. When the fourth is done, Claude says the reviewers are finished and the Lead is checking.

4. **The Lead runs.** A fifth, purple agent appears. It checks every quote against the PRD, merges duplicates and ranks the findings.

![image](./images/5.png)

### 4. Read the final result

When the Lead is done, Claude publishes an **Artifact page** and gives you the link. Open it.

![image](./images/6.png)

The page follows Step 4 of the skill, in this order:

- **Start here:** a short explanation and the totals, like "Gaps found: 4 High, 6 Medium, 2 Low". It never says go or no-go — the board reports gaps only.
- **Gap list:** every gap as a card with its severity, the **exact quote** from your PRD, a fix, and which reviewer raised it.
- **Each agent's review:** one coloured card per reviewer, with its own findings and checklist.
- **QA report:** the Lead's check on its own work.
- **What to do next:** the top three fixes.

Try matching a few things back to your PRD 🔍

- Pick a vague line in your PRD, like "should be fast" or "improve a lot". It should show up as a gap, because it has no number. That's the Engineer's and Metrics reviewers' checklists at work.
- Look for a success claim with no baseline, target or date. It should come from the Metrics reviewer.
- When two reviewers flag the same line, the Lead merges them into one card and lists both under **Raised by**.

When you've fixed the gaps, run the board again on the updated PRD. That's the loop this skill is built for.

---

## What You Learned

| # | Takeaway | What it means |
|---|----------|---------------|
| 1 | **"Review" alone leaves the structure to chance** | When one assistant does everything in one go, you can't tell what was checked. Writing down what a review means is what makes it repeatable. |
| 2 | **An agent is a text file** | A header (name, description, tools, model, colour) and a body (Behavior, return format, Guardrails). The Engineer asks one question, uses one tool and follows one checklist. You can create one by asking Claude in plain English. |
| 3 | **A skill is written instructions** | `SKILL.md` has a description that tells Claude when to use it, a set of steps, and guardrails. There was no code in it, and Claude can write the first draft for you. |
| 4 | **A skill can call agents** | The skill never reviews anything itself. It uses the Agent tool to hand work to agents, one call per agent, and then waits for them to report back. |
| 5 | **One prompt can build a whole team** | A clear description of the agents, their checklists, the steps and the guardrails was enough for Claude to create the skill and all five agents. |
| 6 | **Agents can run in parallel** | Putting four calls in one message made four reviewers work at the same time instead of one after another. |
| 7 | **Splitting the work gives a second opinion** | Four reviewers with different questions catch more than one reviewer with all of them. A Lead who only checks and merges keeps the result neutral. |
| 8 | **Guardrails keep the team under control** | Fixed return formats, "stay in your lens", "never call agents in a loop" and "never approve a launch" keep five agents doing the job you asked for and nothing else. |
