# Lab: Sub Agents — Run a PRD Review Board

![banner](./images/banner.png)

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Problem](#problem)
- [Solution: A Skill with a Team of Agents](#solution-a-skill-with-a-team-of-agents)
- [Part 1: The Structure of the Skill](#part-1-the-structure-of-the-skill)
- [Part 2: What Is a Skill, and How to Build One](#part-2-what-is-a-skill-and-how-to-build-one)
- [Part 3: What Is an Agent, and How to Build One](#part-3-what-is-an-agent-and-how-to-build-one)
- [Part 4: Test the Skill](#part-4-test-the-skill)
- [What You Learned](#what-you-learned)

---

## Overview

You have probably asked Claude to "review my PRD" before. You got one answer, from one reader, trying to check everything at once. It usually misses things, and you can't tell which things.

In this lab you will do it differently. You will install a skill called **PRD Review Board**. When you give it a PRD, it doesn't review the PRD itself. It hands the PRD to **four specialist agents** who read it at the same time, each asking one question. Then a fifth agent, the **Lead**, checks their work and merges it into one ranked list of gaps.

---

## Prerequisites

✅ **Claude Code Desktop** installed and signed in.

✅ **The PRD Review Board skill file.** Download it here:

👉 [Download prd-review-board.skill](https://pragyaallc-my.sharepoint.com/:u:/g/personal/anushka_srivastava_legalgraph_ai/IQBWg6nKaSeYR6uGImaRTzZyAT-vVGsz8UU0cixWBPnvmWY?e=zescpc)

Save it somewhere you can find it, like your Desktop. Don't upload it yet — first let's look at what's inside.

---

## Problem

Picture the usual way a PM gets a PRD checked with AI: paste the document into Claude and type "review this." Claude takes it from there and decides, entirely on its own, what to look at and how.

The trouble is that "review" can mean many things. Can we build it? How can it fail? Is the user clear? Will we know it worked? When Claude decides all of that on its own, you get one long answer where it's hard to tell what was checked, what was skipped, and whether the review was structured at all. You also can't tell which gaps matter most.

---

## Solution: A Skill with a Team of Agents

Instead of leaving it to chance, we write down **what "reviewing a PRD" means** and give each part of it to its own specialist. That is what a **skill** is for.

The **[PRD Review Board](https://pragyaallc-my.sharepoint.com/:u:/g/personal/anushka_srivastava_legalgraph_ai/IQBWg6nKaSeYR6uGImaRTzZyAT-vVGsz8UU0cixWBPnvmWY?e=zescpc)** skill does exactly that. It splits the review into four questions, gives each one to its own agent, and adds a fifth agent to check and merge their work.

The `.skill` file is a small folder with six files:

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


### The five agents

| Agent | Question it answers | What it does |
|-------|---------------------|--------------|
| **Engineer** | Can we build it? | Checks that requirements are specific enough to build and test, and that data, dependencies, performance and integrations are named. |
| **Quality and Safety** | How can it fail? | Looks for missing error states, fallbacks, privacy and security rules, misuse, risky AI output and a way to roll back. |
| **Launch** | Who is it for? | Checks the target user, evidence of the problem, rollout plan, other teams involved, communication and support after launch. |
| **Metrics** | How will we know it worked? | Checks for success metrics with a baseline, a target and a time frame, and for claims with no evidence behind them. |
| **Lead** | Is the work correct? | Never reviews the PRD. Checks that every quote is real, removes anything outside a reviewer's lane, merges duplicates, ranks the gaps and runs QA. |

Each reviewer only does its own job and never sees another reviewer's work. That's what gives you structure, and a second opinion on every PRD.

---

## Part 1: How the skill runs

Inside `SKILL.md`, the work is a numbered list of steps. Claude runs them in order without asking you anything.

| Step | What happens |
|------|--------------|
| **Step 0: Check the input** | If you didn't paste a PRD, or it's under 150 words, the skill asks once and stops. This is the only question it ever asks. |
| **Step 1: Prepare the PRD** | Keeps your PRD exactly as pasted. If it's very long, splits it into parts by heading. |
| **Step 2: Call the four specialists** | Calls Engineer, Quality and Safety, Launch and Metrics **all at once**. Each gets only the PRD. |
| **Step 3: Call the Lead** | Hands the Lead the PRD plus all four reports, word for word. The Lead checks and merges them. |
| **Step 4: Build the page** | Publishes one Artifact page with the ranked gaps and each agent's own review. |
| **Step 5: Reply** | Three lines: the link, the QA result, the top three fixes. |

```
          PRD
           │
   ┌───────┼───────┬────────┐
   ▼       ▼       ▼        ▼
Engineer Quality  Launch  Metrics      ← Step 2: four reviewers at the same time
   │       │       │        │
   └───────┴───┬───┴────────┘
               ▼
             Lead                       ← Step 3: checks and merges their work
               │
               ▼
        Artifact page                   ← Step 4: one ranked list of gaps
```

## Part 2: What Is a Skill

You've just read a skill. Now let's step back and look at what a skill is, so you can write your own.

A **skill** is a set of written instructions that Claude follows when you ask for a certain kind of job. You write down what the job is, which steps to follow, and what Claude must never do. Claude reads the skill's description, and when your request matches, it follows the skill.

A skill is a folder with one required file, `SKILL.md`. To use it in one project, put the folder in `.claude/skills/` inside that project. To use it everywhere, put it in `~/.claude/skills/`.

```
.claude/skills/my-skill/
└── SKILL.md
```

`SKILL.md` has two parts.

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

> **Tip:** you don't have to write the first draft by hand. Ask Claude: *"Create a skill that does X. Here are the steps I follow today…"*, then edit what it writes.

---

## Part 3: What Is an Agent

An **agent** (Claude Code also calls it a **subagent**) is a separate assistant with its own name, its own job and its own rules. A skill hands a piece of work to an agent, and the agent does only that piece and reports back.

Think of it as a **specialist**. It has one job, a fixed set of tools, and rules about what it must not touch. And like a skill, an agent is just a **text file**.

To use an agent in one project, save it as a single `.md` file in `.claude/agents/`. To use it everywhere, save it in `~/.claude/agents/`.

```
.claude/agents/my-agent.md
```

An agent file has two parts: a **header** and a **body**.

### The header

```
---
name: prd-engineer-reviewer
description: "Reviews a PRD for build risk: can we build it? Checks requirement
  clarity, dependencies, data and integrations, performance and technical
  constraints. Use only as part of the prd-review-board skill."
tools: Read
model: sonnet
color: blue
---
```

| Field | What it does |
|-------|--------------|
| `name` | The name the skill uses to call this agent. |
| `description` | Tells Claude what the agent is for. It ends with "use only as part of the prd-review-board skill" so the agent isn't picked for other jobs. |
| `tools` | The tools the agent is allowed to use. This one only has `Read` — it can't edit files or browse the web. Fewer tools means fewer ways to go wrong. |
| `model` | Which Claude model runs it. The Engineer uses `sonnet`. The Quality and Safety reviewer and the Lead use `opus`, because spotting failure risks and merging reports are harder jobs. |
| `color` | The colour you'll see for this agent in the app, so you can tell agents apart. Blue for the Engineer. |

### The body

The body is written in plain English too, and it has three parts:

- **Behavior:** what the agent does, step by step. It reads the whole PRD, reviews it only for its own question, goes through its checklist, writes one finding for every gap, and rates each finding High, Medium or Low.
- **Return format:** exactly what the agent sends back. Every reviewer returns the same four headings, so the Lead can read and merge four reports without any guessing.
- **Guardrails:** a short list of what the agent must **never** do. It stays in its own lane, backs every finding with an exact quote from the PRD, never rewrites the PRD, and never asks the user questions.

---

## Part 4: Test the Skill

Now let's see it work. We'll upload the skill, call it with your own PRD, and watch the agents run.

### 1. Upload the skill

1. Open **Claude Code Desktop** and click **Plugins**.
2. Click **Add**, then choose **Add plugins**.

![image](./images/1.png)

3. When the upload window opens, select the `prd-review-board.skill` file you downloaded, then click **Upload skill**.

![image](./images/2.png)


### 2. Call the skill with the PRD

1. Open a **new session**: click **+ New** (plus new). A fresh session is what makes Claude pick up the skill you just uploaded.
2. In the message box, **upload your own PRD**: attach the PRD file you want reviewed.
3. **Invoke the skill** by typing `/prd-review-board` and sending it together with the PRD, like this:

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

- **Asking Claude to "review" leaves the structure to chance.** When one assistant does everything in one go, you can't tell what was checked. Writing down what a review means is what makes it repeatable.

- **A skill is written instructions.** `SKILL.md` has a description that tells Claude when to use it, a set of steps, and guardrails. There was no code in it.

- **A skill can call agents.** The skill never reviews anything itself. It uses the Agent tool to hand work to agents, one call per agent, and then waits for them to report back.

- **Agents can run in parallel.** Putting four calls in one message made four reviewers work at the same time instead of one after another.

- **An agent is a text file.** A header (name, description, tools, model, colour) and a body (Behavior, return format, Guardrails). The Engineer asks one question, uses one tool and follows one checklist.

- **Splitting the work gives you a second opinion.** Four reviewers with different questions catch more than one reviewer with all of them, and a Lead who only checks and merges keeps the result neutral.

- **Guardrails keep a team of agents under control.** Fixed return formats, "stay in your lens", "never call agents in a loop" and "never approve a launch" are what keep five agents doing the job you asked for and nothing else.
