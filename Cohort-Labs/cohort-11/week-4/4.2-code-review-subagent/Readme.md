# Lab 4.2: Review Your App Using Claude's Sub Agent

## From Working to Well-Built — Give Your App a Standing Code Reviewer

You built `contract-review-app` in week 1, updated its backend in week 2, wired it to a feedback form and Supabase in [Lab 3.1](../../week-3/3.1-connectors-feedback-form/Readme.md), and measured the quality of its answers in [Lab 3.2](../../week-3/3.2-microsoft-foundry-eval-plugin/Readme.md). It works — you've tested it end to end — upload, ingest, ask, answer, all of it. But "it works" and "it's built well" aren't the same thing. Nobody's actually looked at the code itself and asked: is this handling errors properly? Is anything here a security risk? Is any of this more complicated than it needs to be?

That's what this lab fixes. You're going to install a plugin called **Superpowers**, use one of its skills to build yourself a dedicated **code review agent**, and point that agent at your own project.

Here's the flow for this lab:

- **Review the code.** We'll turn Superpowers' code review skill into a standing agent, `code-reviewer`, and run it against `contract-review-app` to see every issue it finds.

---

## Table of Contents

- [Prerequisites](#prerequisites)
- [Part 1: Review the Code](#part-1-review-the-code)
- [Part 2: Install the Superpowers Plugin](#part-2-install-the-superpowers-plugin)
- [Part 3: Build Your Code Reviewer Agent](#part-3-build-your-code-reviewer-agent)
- [Part 4: Run Your First Review](#part-4-run-your-first-review)

---

## Prerequisites

✅ **Lab 3.1 done** — you have a working `contract-review-app` with a feedback form connected to Supabase. [Lab 3.2](../../week-3/3.2-microsoft-foundry-eval-plugin/Readme.md) is not required for this lab, but it is a good companion: it tells you how good the answers are, and this lab tells you how well the code behind them is built.

✅ **Claude Code Desktop** installed and signed in.

---

## Part 1: Review the Code

Your app works, and you've confirmed it end to end — upload, ingest, ask, answer, all of it. But "it works" and "it's built well" aren't the same thing. Nobody's actually looked at the code itself and asked: is this handling errors properly? Is anything here a security risk? Is any of this more complicated than it needs to be?

The honest answer is: you probably can't tell either. Knowing what a thorough code review looks like — what to check, what actually counts as an issue versus nitpicking — takes its own expertise. So instead of guessing, we're going to borrow that judgment from somewhere it's already been built and tested.

---

## Part 2: Install the Superpowers Plugin

For a structured, repeatable code review, we're going to use a plugin called **Superpowers**. It's a library of pre-built skills — including one made specifically for reviewing code — so you get a proper checklist instantly instead of writing your own from scratch.

### What's a Plugin

Right now, Claude Code only knows how to do what it comes with out of the box. A **plugin** is how you extend that — it's a packaged bundle of extra skills that someone else has already built, tested, and shared, that you can just add to your own Claude Code setup instead of building from scratch.

Why install one instead of teaching Claude everything yourself? Two reasons:

- **You don't have to reinvent it.** Someone already figured out what a good code review checklist looks like, tested it, and packaged it as a skill. Installing the plugin means you get that expertise instantly, instead of writing your own from a blank page.
- **It stays with your setup.** Once installed, the plugin's skills are available any time you open Claude Code — not just for this one project — so you only ever do this install step once.

Let's install the plugin

1. In Claude Code Desktop, click **Customize** in the left sidebar.
2. Open the **Plugins** tab.
3. Click **Add**.
4. Choose **Add marketplace**
![image](./images/1.png)

5. Click on the **Select a repository** box.

Now paste this GitHub URL in the search box:

   ```
   https://github.com/obra/superpowers-marketplace
   ```

![image](./images/2.png)

and click on -> Use "https://github.com/obra/superpowers-marketplace"

![image](./images/3.png)

6. Click **Sync**.

![image](./images/4.png)

7. A marketplace called **superpowers-marketplace** will show up under the **Discover** section. You'll see a plugin card:

   > **Superpowers**
   > v6.3.0 · Core skills library: TDD, debugging, collaboration patterns, and proven techniques

   Click **Add to this computer** on it.

![image](./images/5.png)

8. A pop-up will ask you to confirm. Click **Continue**.

![image](./images/6.png)

9. Now switch to the **Yours** tab. Under **From marketplaces you added**, you should see **Superpowers** listed — installed and ready to use.

![image](./images/7.png)

---

## Part 3: Build Your Code Reviewer Sub-Agent

Superpowers is installed, but it's just sitting there until something calls on it. And realistically, you're not going to remember to type out exactly the right request, with the right instructions, every single time you want a review. So instead, we're going to turn it into a standing agent — something you can call on by name, that already knows exactly what to check and how to report back.

### What's a Sub-Agent

Right now, every time you talk to Claude Code, you're talking to one general-purpose assistant — it can do anything you ask, but it also has to figure out what you want from scratch, in every single message. An **agent** (Claude Code calls it a **subagent**) is different: it's a separate assistant you configure once, with a name, a job description, and a fixed set of instructions, that you can then call on whenever that specific job needs doing.

Why build one instead of just typing "review my code" every time? Two reasons:

- **Consistency.** A subagent's instructions don't drift. Every review follows the same checklist, checks the same categories, and reports back in the same format — instead of getting a slightly different review depending on how you happened to phrase the request that day.
- **Boundaries.** The agent only does the one job it was built for. Here, that's read-only code review — it's explicitly told not to touch files, not to guess, and not to fix anything until you say so. Putting that rule inside the agent itself, instead of relying on you to remember to say it every time, means it can't slip.

You're about to build one called `code-reviewer`. Its entire personality — literally, the text you're about to paste — is nothing but Superpowers' code review skill plus a strict set of rules about when it's allowed to touch your code.

**Quit Claude Code Desktop and open a new session pointing your web-app** (or just start a fresh session — either works, as long as the plugin has had a chance to load). Then paste this exact prompt:

```
Create a project-level subagent at `.claude/agents/code-reviewer.md`.

Configure it with:
- **Name:** code-reviewer
- **Model:** Sonnet
- **Color:** Blue
- **Description:** Reviews code changes using the Superpowers `requesting-code-review` code review skill.
- **Tools:** Read, Grep, Glob, Edit, Skill, AskUserQuestion.

**Behavior:**
- Automatically use the relevant Superpowers review skill when invoked.
- Review only HTML, CSS, and JavaScript changes.
- Provide concise, real-time progress updates.
- Report only concrete issues that can be fixed within the allowed scope.
- Ask: "Do you want to fix the issues found?" with Yes/No options.
- If Yes, fix issues directly in existing files. If No, summarize findings without changes.

**Restrictions:** 
- Never create new files, modify `.gitignore`, or touch unrelated code.
- Never report issues outside HTML, CSS, and JS.
```

Claude will create the `code-reviewer` subagent from this exact spec.

![image](./images/18.png)

**Want to confirm it actually got created?** Click the **three dots (⋮)** in the top-right corner and select **Files**. You'll see a `.claude` folder — open it, then open **agents**, and you'll find your `code-reviewer` agent sitting right there as a file.

![image](./images/19.png)

> **Note:** Make sure you're doing this inside the same `contract-review-app` folder you've been working in this whole time — if you're in a different folder, you won't see the agent, even though it was created successfully.

---

## Part 4: Run Your First Review

1. Open a new session again — the same way you did before building the agent. This is what makes Claude Code pick up the new `code-reviewer` agent you just created. Point this new session at your `contract-review-app` folder.
2. Ask it to review the project using your new agent — for example:

   ```
   Use the code-reviewer agent to review this project and launch three agent in parallel one to check for js and one for css and the last one for HTML
   ```

3. The agent will work through the code and report back every issue it found, grouped file by file    
   -`app.js`
   -`index.html`
   -`styles.css` 

It won't have changed a single file yet.

![image](./images/23.png)

4. Claude will then stop and ask you: **"Would you like me to fix these issues?"** Say yes.

![image](./images/22.png)

5. Watch what happens — issues get fixed.

![fix-choice](./images/21.png)

![image](./images/24.png)

You now have a way to check your project's code quality. Next time, you can run it again and choose to decline the fix altogether and just keep the review as a read-only reference.

![image](./images/25.png)

---

### Plugins vs. Connectors — When to Use Which

Between [Lab 3.1](../../week-3/3.1-connectors-feedback-form/Readme.md) and this lab, you've now used both a connector and a plugin — and they solve two different problems. Here's how to tell them apart:

| | Plugin | Connector |
|---|---|---|
| **What it gives Claude** | A new skill or way of working — like knowing how to run a proper code review | Access to an external account or tool you already have — like your real Supabase database |
| **Where it lives** | Attached to Claude Code itself, so it's available in every project you open, not just this one | Attached to your Claude account, so Claude can reach outside into that specific service |
| **When to reach for it** | You want Claude to know *how* to do something it doesn't do by default | You want Claude to actually read or write real data somewhere else, not just know that tool exists |

---

## What You Learned

- **Plugins give Claude new capabilities.** Out of the box, Claude doesn't know how to run a structured code review — installing Superpowers is what handed it that capability, packaged as a skill you can actually call on.

- **Agents are what make a capability reusable.** A skill just sitting in a plugin isn't enough — you had to wrap it in an agent (`code-reviewer`) with a fixed job, a fixed process, and fixed rules about what it's allowed to touch. That's what turned "Claude knows how to review code" into "I have a reviewer I can run anytime, with the same standards every time."

- **A proper code review tells you things a working demo can't.** Your app passed every test in earlier labs — upload, ingest, ask, answer, all of it. None of that told you whether the code underneath was actually sound. Running it through the `code-reviewer` agent surfaced real issues — bugs, security gaps, sloppy error handling — that only show up when someone actually reads the code, not just uses the app.

---
