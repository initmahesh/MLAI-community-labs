# Lab 5.3: Build Your GTM Research Workspace from a PRD

![banner](./images/banner.png)

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Part 1: Set Up Composio and Connect It to Claude](#part-1-set-up-composio-and-connect-it-to-claude)
- [Part 2: Get the GTM Skill](#part-2-get-the-gtm-skill)
- [Part 3: Test the Skill](#part-3-test-the-skill)
- [What You Learned](#what-you-learned)

---

## Overview

In Week 4 the [PRD Review Board](../../week-4/prd-review-subagent/Readme.md) found the gaps in your PRD, and you fixed them. The product and the problem are now clear. The next question follows straight away: **who do we sell this to, and where do we find them?**

Answering it by hand takes days. You search for matching companies, the people who would buy, competitors and their pricing, the rules that apply, and the places your customers gather. The results end up scattered across tabs and spreadsheets, and weeks later nobody remembers where a number came from.

In this lab you will build a **GTM Research Workspace**. Give Claude your PRD and it works out who the buyer is, researches the market, and returns **one page with five tabs**: target companies, decision-makers, competitors and pricing, pain points and rules, and where to find customers. Every row links to its source, and anything Claude had to guess is labelled as a guess.

Two things make this possible: **Composio**, which lets Claude reach outside tools, and a **skill**, which makes it research the same way every time.

---

## Prerequisites

✅ **Claude** installed and signed in.

✅ **Your reviewed PRD from the [PRD Review Board lab](../../week-4/prd-review-subagent/Readme.md).** Use the version where you fixed the gaps (or any PRD you have, as a file). The better the PRD describes the customer, the better the research.

✅ **The ready-made skill file (for the import path in Part 2).** Download it here:

👉 [Download ai-gtm-copilot.skill](https://pragyaallc-my.sharepoint.com/:u:/g/personal/anushka_srivastava_legalgraph_ai/cQr4qQwXISRMQYXr3riGqLJVEgUBr5za4jtlzhJX_epRkPr6Hw)

Save it somewhere you can find it, like your Desktop.

---

## Part 1: Set Up Composio and Connect It to Claude

### What is Composio?

Claude on its own can search the web, but it can't look inside business tools like Apollo and Prospeo, which hold data on companies and people. **Composio** is a service that holds many of those tools in one place. You connect Composio to Claude once, and Claude can use every tool inside it. This is the same idea as the connector you used in Lab 3.1, except that one connection now gives you many tools.

Some of those tools charge a few cents per lookup. New Composio accounts come with a small amount of free credit, and the skill you will use asks for your approval before it spends any of it.

### Step 1: Create your Composio account

1. Go to [composio.dev](https://composio.dev) and click **Get started for free**.

![image](./images/1.png)

2. Sign up with Google, GitHub or an email address.

![image](./images/2.png)

3. When Composio asks **How do you want to use Composio?**, choose **Use with my Claude, Codex, Cursor etc.**

![image](./images/3.png)

4. Another window appears. Click **Claim $2 and connect your agent** to add your free credit.

![image](./images/4.png)

### Step 2: Copy your MCP server link

An **MCP server link** is a web address that tells Claude where your Composio tools live. Think of it as the address of the shop, so Claude knows where to go.

1. In the left menu, click **Connect Agents**.
2. In the **MCP** box, click the copy button next to the URL.

![image](./images/5.png)

### Step 3: Add it to Claude as a custom connector

1. Open **Claude** and click **Plugins** in the left menu.
2. Click **Add**, then choose **Add custom connector**.

![image](./images/7.png)

3. Give it a name, such as `Composio MCP`, paste the link you copied, and click **Add**.
4. Click **Connect** and sign in to Composio when asked. Allow access, then on the **One last check** screen click **Connect and open desktop app**.

![image](./images/18.png)

![image](./images/8.png)

When it's done, **Composio MCP** shows as **Connected**.

![image](./images/9.png)

> **Note:** treat the MCP link like a password. Anyone who has it can use your Composio tools, so don't paste it in public places.

---

## Part 2: Get the GTM Skill

A **skill** is a set of written instructions that Claude follows every time you ask for a certain kind of work. You wrote one in the PRD Review lab. This one is called **AI GTM Copilot**, and it tells Claude how to turn a PRD into the five-tab research page.

It builds the five tabs of your workspace. Each one answers a question your team will ask after the PRD:

| Tab | What it is | How it helps you | Cost |
|-----|------------|------------------|------|
| **Target companies** | 15 to 20 companies that match your customer, with the buying signal (such as a recent funding round), why each fits, headcount, funding, tech used and a source link. | Gives you the list of who to talk to first, so you start customer conversations with real names instead of a guess. | Web search is free. Headcount, funding and tech used come from Apollo, about **$0.20** for the 10 best-fit companies. |
| **Decision-makers** | Named people at those companies, with their title, their role in the buying decision and, optionally, a verified work email. | Tells you who to reach at each company, so your outreach lands with the right person. | Names from Apollo people search are **$0**. Prospeo work emails for the 10 best contacts are about **$0.24**, and extra names about **$0.05**. |
| **Competitors & pricing** | The alternatives your customers use today, what each does and its published price. | Shows what you are up against and what customers already pay, so you can position and price with evidence. | **Free.** It comes from public web research. |
| **Pain points & rules** | Published research on the problem, and the laws or rules that apply, each tagged finding, assumption or hypothesis. | Confirms the problem is real, flags legal or compliance limits early, and shows which claims still need to be tested in interviews. | **Free.** It comes from public web research. |
| **Where to find customers** | Communities, events, newsletters and directories where your customers already spend time, and why each is worth a visit. | Tells you where to recruit interviewees and where to market first. | **Free.** It comes from public web research. |

Every row has a source link, and anything Claude had to guess is labelled **assumption** or **hypothesis**. All paid lookups together stay under a **$0.60** limit per run, and Claude asks for your approval before spending anything. Free web research always runs first.

#### Two Ways to Get It

| | **Import the Skill** | **Build from Scratch** |
|---|---|---|
| **Best for** | Getting up and running fast | Understanding every instruction |
| **What you do** | Upload the ready-made `.skill` file | Paste one prompt and let Claude write the skill |

Both give you the same workspace. Pick one:

- **Short on time?** Follow [Path 1: Import the Skill](#path-1-import-the-skill), then go straight to [Part 3: Test the Skill](#part-3-test-the-skill).
- **First time?** Go to [Path 2: Build from Scratch](#path-2-build-from-scratch). Describing the job yourself is how it really sinks in.

### Path 1: Import the Skill

1. In **Claude**, open **Plugins**, click **Add**, then choose **Upload plugin**.
2. Select the [`ai-gtm-copilot.skill`](https://pragyaallc-my.sharepoint.com/:u:/g/personal/anushka_srivastava_legalgraph_ai/cQr4qQwXISRMQYXr3riGqLJVEgUBr5za4jtlzhJX_epRkPr6Hw) file you downloaded in the prerequisites, then click **Upload**.

![image](./images/10.png)

**Ai gtm copilot** now appears in your plugins list, marked as a skill.

![image](./images/11.png)

That's it. **Skip Path 2** and go straight to 👉 [Part 3: Test the Skill](#part-3-test-the-skill).

### Path 2: Build from Scratch

Open a **new chat** in Claude and paste the prompt below. It explains the job, the five sections, the rules and the page you want, and Claude writes the skill from it.

````
Create a skill called ai-gtm-copilot and give me the finished .skill file.

PURPOSE
I am a PM. I give it a PRD. It researches the market and builds ONE page,
gtm_workspace.html, with exactly five tabs and nothing else (no outreach drafts,
scoring or market sizing):
1. Target companies (15-20): location, buying signal, why it fits, headcount,
   funding, tech used, data source, source link.
2. Decision-makers: name, title, company, buyer role, work email, data source,
   source link.
3. Competitors and pricing: what each does, published price, source link.
4. Pain points and rules: published research and applicable laws, each tagged
   finding, assumption or hypothesis.
5. Where to find customers: communities, events, newsletters, directories, why
   each, source link.

HARD RULES (put in SKILL.md)
- Spend only existing free credit, within a $0.60 limit per run. No top-ups,
  subscriptions or other paid APIs. Never pass on an "add credits" link.
- Never create or manage Composio connections.
- Never make things up. Every claim needs a source link; anything inferred is
  labelled assumption or hypothesis; unknown stays blank.
- Never fetch phone numbers, personal emails or quote-only prices. Work emails
  only, for shortlisted decision-makers.
- Never send, publish or share anything except the private page.

WORKFLOW (put in SKILL.md)
1. Read the PRD and work out product, problem, buyer, market and geography. If
   something essential is missing, ask once (max 3 questions, each with a
   default). Say in one line what you will search.
2. Search the web first, one section at a time. It is free. Never pad a section.
3. Add data through Composio, checking each tool's live price first: Apollo
   people search (up to 3 calls, $0), Apollo organization enrichment for the 10
   best companies (about $0.20), Prospeo work emails for the 10 best contacts
   (about $0.24, mobile off), Prospeo people search (2 pages, about $0.05).
   Before the FIRST paid call, ask me once with the calls, the estimated total
   and the limit, with three options: "Run it" (names and work emails),
   "Names only" (Prospeo people search only) and "Free only". No answer means
   free only. Keep a running total and stop before the limit. If a tool refuses, mark
   it "unavailable" and do not retry.
4. Save everything to research.json, including each tool used, its status and
   cost.
5. Run a Python script you write (scripts/build_artifact.py, standard library
   only). It checks research.json (a row without a source link, or spend over
   the limit, is an error) and writes the page. Status is Complete when all five
   sections are filled and no search failed, Partial if a section is empty or a
   search failed, and Not completed if nothing was found.
6. Publish the page as one private Artifact with downloads on, and do not share
   it. Reply briefly: the link, status, rows per section, findings versus
   assumptions, unavailable sources and credit spent.

THE PAGE
A coloured banner (label "AI GTM COPILOT" with the date, product name, one-line
summary, "Research status" pill), then five tabs. Tabs 1 and 2 have a "Filter
rows..." box and a "Download CSV" button. Every table has a source link column
and shows "not found" for empty fields. At the bottom: the credit used out of the
limit, and a yellow note for any source that was unavailable. Works on a phone.

Write SKILL.md in plain English. When done, list the files you created.
````

When Claude finishes, it hands you a skill file with a card to install it. Click **Save skill** (or download it and upload it as in Path 1). Then read the skill once, top to bottom. If a rule is missing or reads wrong, tell Claude what to change. Editing the text is how you tune a skill.

---

## Part 3: Test the Skill

Now let's see it work with your own PRD.

### 1. Load the skill

Open a **new chat** in Claude. A fresh chat is what makes Claude pick up the skill. Check that the **Composio MCP** connector is switched on for the chat.

### 2. Call the skill with your PRD

1. **Upload your PRD:** click **+** and attach the PRD file.
2. **Invoke the skill** by typing `/ai-gtm-copilot` and sending it together with the PRD:

```
/ai-gtm-copilot Build the GTM workspace for the attached PRD.
```

![image](./images/12.png)

### 3. Watch it work

1. **Claude reads the PRD and plans.** It adds three tasks to a progress list: free web research for the five sections, Apollo and Prospeo data within $0.60 (after approval), and build and publish the page. Open the progress panel on the right to follow along.
2. **It searches the web,** one section at a time. You can expand the steps to see each search.

![image](./images/13.png)

3. **It asks before spending.** Once the web research is done, Claude shows what it found and offers three choices:

   - **Run it:** full names and up to 10 work emails for your best contacts, for about $0.29 of the $0.60 limit.
   - **Names only:** full names without emails, for about $0.05.
   - **Free only:** first names and titles, with no emails, at no cost.

   Pick one. This is the approval step. **Run it** gives the richest page, and **Free only** still gives you a complete workspace.

![image](./images/14.png)

4. **It builds and publishes the page,** then replies with a table of how many rows each section has, what the sources show, and what is still a guess.

![image](./images/15.png)

If Composio ever asks to add credits or open a new connection, **don't**. The skill is built to skip that, carry on with what it already has, and list the source as unavailable.

### 4. Read your GTM dashboard

Open the page Claude published. It is private to you.

![image](./images/16.png)

| Tab | What you get |
|-----|--------------|
| **Target companies** | 15 to 20 companies that match your customer, with the buying signal, why each fits, headcount, funding and the source. Use **Filter rows** to search, and **Download CSV** to take the list to a spreadsheet. |
| **Decision-makers** | Named people at those companies, with their role in the buying decision and, if you chose **Run it**, a verified work email. This tab has a **Download CSV** button too. |
| **Competitors & pricing** | The alternatives your customers have today, what each does and its published price. |
| **Pain points & rules** | Published research on the problem, and the laws or rules that apply, each tagged **finding**, **assumption** or **hypothesis**. |
| **Where to find customers** | Communities, events, newsletters and directories where your customers already are, and why each is worth a visit. |

---

## What You Learned

| # | Takeaway | What it means |
|---|----------|---------------|
| 1 | **A PRD already contains your research brief** | Customer, geography, roles and problem are all in the PRD. A skill can read them and turn them into searches. |
| 2 | **Composio connects Claude to many tools at once** | One link gives Claude access to a whole toolbox, so you don't set up each tool one by one. |
| 3 | **A custom connector is just an address** | Paste the MCP server link, name it, and Claude can use what's behind it. |
| 4 | **A skill makes research repeatable** | The five sections, the order of the steps and the rules are written once, so every run follows the same plan. |
| 5 | **You stay in control of spending** | The skill uses free research first, shows the cost before any paid lookup, and stops at a limit you can see. |
| 6 | **Sources make research trustworthy** | Every row has a link, and every guess is tagged. You can tell what was found from what was assumed. |
| 7 | **The output is a working page, not a wall of text** | You get tabs, filters and CSV downloads you can hand to a team on the same day. |
