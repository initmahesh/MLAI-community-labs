# Lab 5.1.1: Plan Your App Before You Build It

![banner](./images/banner.png)

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Step 1: Fork the Starter Repository](#step-1-fork-the-starter-repository)
- [Step 2: Clone Your Fork](#step-2-clone-your-fork)
- [Step 3: Open the Project in Claude Code](#step-3-open-the-project-in-claude-code)
- [Step 4: Generate the HLD and LLD](#step-4-generate-the-hld-and-lld)
- [Step 5: Generate the Implementation Specs](#step-5-generate-the-implementation-specs)
- [What You Learned](#what-you-learned)

---

## Overview

So far, you have vibe coded your apps: write a prompt, get code, keep going. That works when you are the only builder. On a real team, several people build one product, and without a shared plan everyone makes different assumptions and the pieces stop fitting together.

In this lab you will work the way a real team does and build **ContractIQ** from scratch. ContractIQ lets a user upload a contract PDF and see every key clause, where it appears and how confident the AI is, and then ask questions about it. You start by writing the plan, not the code: Claude turns the PRD into a **high-level design (HLD)** and a **low-level design (LLD)**, and then into **implementation specs** that the build follows.

**PRD → HLD + LLD (design) → Implementation specs → Build (next lab)**

By the end, you'll have `hld.md` and `lld.md` in `docs/engineering/` and one spec per feature in `docs/specs/`. No application code is written in this lab.

---

## Prerequisites

✅ **Claude Code Desktop** installed and signed in.

✅ **Git** installed on your computer.

✅ **A GitHub account.**

---

## Step 1: Fork the Starter Repository

Every team project begins with a shared codebase. Yours is **`dev-os`**, a starter repository that already contains the ContractIQ PRD, the design rules and the skills Claude will use to plan and build the app. Before you do anything else, make it your own: a **fork** is your personal copy under your GitHub account, so you can change anything without touching the original.

1. Open [github.com/sachin0034-tech/dev-os](https://github.com/sachin0034-tech/dev-os).

![Fork the repo](./images/1.png)

2. Click **Fork** in the top-right corner, choose your account, and click **Create fork**.

![Create fork](./images/2.png)

> ✅ **Checkpoint:** your GitHub profile now lists `dev-os` under your repositories.

> **Learn more:** [GitHub forks →](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/fork-a-repo)

---

## Step 2: Clone Your Fork

Your fork lives on GitHub. **Cloning** downloads it to your computer so you can work on it. You will ask Claude Code to do it for you.

1. On your fork's page, click the green **Code** button, select **HTTPS**, and copy the URL.

![Copy clone URL](./images/3.png)

2. Open **Claude Code Desktop**, start a new chat, and send this prompt with your URL:

```
Clone my repo on my Desktop: <paste the URL you copied here>
```

For example: `Clone my repo on my Desktop: https://github.com/your-username/dev-os.git`

![Clone with Claude Code](./images/4.png)

Click **Allow** if Claude asks for permission to run the command.

> ✅ **Checkpoint:** a `dev-os` folder now exists on your Desktop.

> **Learn more:** [Cloning a repository →](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)

---

## Step 3: Open the Project in Claude Code

Claude Code works inside one folder at a time. Point it at `dev-os` so it can read the project files.

1. At the bottom of the chat, click **No folder** and choose **Choose folder...**.

![Choose folder](./images/5.png)

2. Select the `dev-os` folder on your Desktop and click **Open**.

![Select dev-os](./images/6.png)

3. Click the panel icon in the top-right corner, then click **Files**.

![Open the Files panel](./images/7.png)

You will see the project files:

![File tree](./images/8.png)

```
dev-os/
├── CLAUDE.md
├── README.md
├── docs/
│   ├── design.md
│   └── ContractIQ_PRD.md
└── skills/
    ├── engineering-planner/SKILL.md
    ├── implementation-specs/SKILL.md
    ├── security-foundation/SKILL.md
    ├── frontend-setup/SKILL.md
    └── design-system/SKILL.md
```

This project is organised for Claude as much as for you. Claude reads these files before it acts, so you never have to repeat decisions between sessions.

| File | What it does |
|------|--------------|
| `CLAUDE.md` | The project rules. Claude loads it automatically at the start of every session. |
| `docs/ContractIQ_PRD.md` | The product requirements: the problem, users, features and success criteria. |
| `docs/design.md` | The colours, fonts and spacing every screen must follow. |
| `skills/engineering-planner` | Turns a PRD into the HLD and LLD (Step 4). |
| `skills/implementation-specs` | Turns the HLD and LLD into file-by-file build instructions (Step 5). |
| `skills/security-foundation` | Audits the code for vulnerabilities (used in a later lab). |
| `skills/frontend-setup` | Sets up the app with the design system built in (used in a later lab). |
| `skills/design-system` | Applies `design.md` to every UI component (used in a later lab). |

> ✅ **Checkpoint:** you can see `CLAUDE.md`, `docs/` and `skills/` in the Files panel.

---

## Step 4: Generate the HLD and LLD

Your project is set up and Claude can see the PRD, the design file and the skills. Now it puts them to work. The `engineering-planner` skill reads `ContractIQ_PRD.md` and produces two documents:

- **HLD (High-Level Design):** the big picture of the app: components, data models, API contracts and build order.
- **LLD (Low-Level Design):** one detailed block per feature: user flow, database schema, API routes, components and edge cases.

Without them, each prompt would make its own assumptions about how the pieces connect, and the code would not hold together later.

Paste this prompt into Claude Code:

```
/plan Create an end-to-end engineering document based on the provided @docs/ContractIQ_PRD.md. Your task is to meticulously extract all features and specifications from the PRD and translate them into detailed engineering design elements. Use the @skills/engineering-planner/SKILL.md for creating the doc.
```

- `/plan` turns on **Plan Mode**: Claude reads everything and shows you a plan, but creates no files until you approve it.
- `@` followed by a file path makes Claude read that file in full before it answers.

Then:

1. Click **Allow** when Claude asks for permission.

![Permission prompt](./images/9.png)

2. Click **Open Plan** to read the plan, then click **Accept and Auto Mode**.

![Accept and auto mode](./images/10.png)

3. Claude now writes `hld.md` first, then `lld.md`, and checks that every feature in the PRD is covered. This can take a few minutes.

![Claude writing hld.md and lld.md](./images/11.png)

When it is done, both documents are saved in `docs/engineering/`:

```
docs/
└── engineering/
    ├── hld.md
    └── lld.md
```

![Generated hld.md and lld.md](./images/12.png)

> ✅ **Checkpoint:** open `hld.md` and find the architecture, data models and API sections, then open `lld.md` and find one block per feature. Skim them. In a real team, these are the documents you would review together before building.

---

## Step 5: Generate the Implementation Specs

The HLD and LLD describe the design. The **implementation specs** turn it into build instructions: the exact files, functions, API routes, database changes, edge cases and acceptance criteria for every feature, plus the ready-to-run database schema. Claude reads these specs when it writes code, so it doesn't have to guess.

Paste this prompt:

```
Use the @skills/implementation-specs/SKILL.md skill with my HLD and LLD (@docs/engineering/hld.md and @docs/engineering/lld.md) to create a comprehensive implementation specification for my app. Ensure the spec covers all features, workflows, technical requirements, APIs, database changes, frontend and backend implementation details, edge cases, and acceptance criteria.
```

![Specs generation](./images/13.png)

When it finishes, you will have one spec file per feature:

```
docs/
└── specs/
    ├── 01-auth.md
    ├── 02-contract-upload.md
    ├── 03-ai-analysis.md
    ├── 04-dashboard.md
    └── …
```

![Generated specs](./images/14.png)

> ✅ **Checkpoint:** you should also see `supabase-schema.sql` in `docs/specs/`, and `contractiq/.env.local.example` (the list of environment variables the app needs). You will use both in the next lab. Now open one spec, for example `02-contract-upload.md`. You should see its files, API routes, edge cases and acceptance criteria.
>
> 💡 **Try it:** ask Claude *"Which spec covers a user uploading a corrupted PDF?"* It answers from your specs, which shows they hold the decisions.

---

## What You Learned

- How to fork and clone a starter project and open it in Claude Code.
- How `CLAUDE.md`, the PRD, the design file and the skills give Claude permanent context.
- How to use `/plan` and `@` file references to get a plan you can review before Claude acts.
- How to turn a PRD into an **HLD and LLD** and then into **implementation specs**, so every later prompt works from one shared plan.

The planning is done. In the next lab Claude builds the app by following these specs instead of improvising.

[Next: Lab 5.1.2, Building the Application →](../02-building-the-application-lesson/README.md)
