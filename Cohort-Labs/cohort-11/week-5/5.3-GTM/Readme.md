# Lab 5.3 — GTM Strategy with Claude

![images](./images/Banner.png)

## Overview

In this lab you will use Claude to build a full Go-To-Market (GTM) strategy for a B2B SaaS product. You will load a Claude plugin that turns Claude into a Senior GTM Strategist, then run a set of hands-on prompts that walk you through every piece of a real GTM plan — from finding your ideal customer to writing your sales pitch.

By the end of this lab you will have a repeatable process for building a GTM strategy using AI, and a set of prompts you can reuse for any product you work on.

---

## Prerequisites

Before you start, make sure you have:

- A **Claude account** — sign in at [claude.ai](https://claude.ai)
- The **GTM Strategy plugin file** — [gtm-plugin](https://pragyaallc-my.sharepoint.com/:u:/g/personal/anushka_srivastava_legalgraph_ai/cQrUUZTRixVNTrTn8n2K424jEgUBo5UvRNKfAxCHfsgKy_WIXQ)
- (Optional but recommended) A **PRD document** for your own product — you will use it in the advanced test cases at the end

---

## Hands-On Steps

### Step 1 — Download the plugin

Make sure you have downloaded the GTM plugin file before moving on.

> **What is a Claude plugin?**
> A Claude plugin is a small file that gives Claude a specific role and set of instructions. When you load it, Claude stops behaving like a general assistant and starts acting like a specialist — in this case, a Senior GTM Strategist. It shapes how Claude thinks about your prompts so you get more focused, structured answers.

---

### Step 2 — Open Claude APP

Go to [claude.ai](https://claude.ai) and sign in to your account.

![images](./images/1.png)

---

### Step 3 — Upload the plugin

1. In the left sidebar, click **Plugins**
2. Click **Add**

![images](./images/2.png)

3. Click **Upload plugin**

![images](./images/3.png)

4. Select the GTM plugin file you downloaded in Step 1

---

### Step 4 — Enable the plugin

Once the plugin appears in your list, click on it to activate it. You will see it listed as active before you start a conversation.

> **Note — Connecting the plugin to other tools**
>
> The GTM plugin does not just work on its own — you can connect it to a set of tools to actually execute parts of your GTM plan. For example, you can connect it to an email sending platform to run outbound campaigns, or to a list-building tool to find your ICP contacts automatically.
>
> Each tool needs an API key. You get the key from the tool's dashboard (links below), then paste it into the plugin's settings when prompted.
>
> Here is a full list of tools the plugin supports, what each one does, and where to sign up:
>
> | Tool | What it does | Sign up |
> |---|---|---|
> | **Smartlead** | Sends your cold email campaigns | [smartlead.ai](https://smartlead.ai/) |
> | **Instantly** | Alternative cold email sending platform | [instantly.ai](https://instantly.ai/) |
> | **Prospeo** | Builds lead lists — finds emails from companies and job titles | [prospeo.io](https://prospeo.io/) |
> | **GetLeads** | Finds and exports contacts, first stop in the email waterfall | [getleads.io](https://getleads.io/) |
> | **Blitz** | Turns a domain into a list of contacts | [useblitz.com](https://www.useblitz.com/) |
> | **Dynadot** | Buys sending domains for your outbound infrastructure | [dynadot.com](https://www.dynadot.com/) |
> | **Zapmail** | Creates and manages sending inboxes on those domains | [zapmail.ai](https://zapmail.ai/) |
> | **MillionVerifier** | Validates email addresses so you don't bounce | [millionverifier.com](https://www.millionverifier.com/) |
> | **LeadMagic** | Email validation + detects the type of email gateway a company uses | [leadmagic.io](https://leadmagic.io/) |
> | **Deepline** | Runs the email-finding waterfall across multiple providers via CLI | [code.deepline.com](https://code.deepline.com/INSTALL.md) |
> | **OpenAI** | Scores companies against your ICP at scale (qualification) | [platform.openai.com](https://platform.openai.com/api-keys) |
> | **OpenRouter** | Cheap AI model for writing personalised first lines in emails | [openrouter.ai](https://openrouter.ai/) |
> | **Exa** | Finds companies similar to your best customers using website content | [exa.ai](https://exa.ai/) |
> | **Parallel.ai** | Natural language company search — finds lookalike accounts | [parallel.ai](https://parallel.ai/) |
> | **RapidAPI** | Google Maps scraping and LinkedIn data for list building | [rapidapi.com](https://rapidapi.com/) |
> | **OpenWebNinja** | Pulls company news and blog content for personalisation | [openwebninja.com](https://www.openwebninja.com/) |
> | **Clay** | Builds GTM workflows that enrich and score leads automatically | [clay.com](https://clay.com/) |
> | **Apify** | Scrapes LinkedIn engagement, ad libraries, and social posts | [apify.com](https://apify.com/) |
> | **Zenrows** | Renders JavaScript-heavy pages that block normal scrapers | [zenrows.com](https://www.zenrows.com/) |
>
> You do not need all of these to get started. The minimum set for your first campaign is **Smartlead + Prospeo + Dynadot + Zapmail**. Add the others as your workflow grows.

![images](./images/4.png)

---

### Step 5 — Run your first test case

Now let's try a sample prompt together so you can see what Claude produces.

> **Note:** If you have a PRD for your own product, attach it before running the prompt. Claude will use it as the source of truth instead of making assumptions.

Copy and paste the prompt below into Claude:

---

**Prompt:**

```
I am planning to launch a new B2B SaaS product.

Act as a Senior GTM Strategist and create a comprehensive Go-To-Market strategy.

Cover:
- Market opportunity
- Ideal Customer Profile (ICP)
- Target customer segments
- Buyer personas
- Value proposition
- Product positioning
- Competitive analysis
- Pricing strategy
- Distribution channels
- Customer acquisition strategy
- Launch timeline
- KPIs and success metrics

Provide a practical 90-day GTM roadmap.
```

![images](./images/5.png)

---

Read through what Claude gives you. Notice how it structures the output — each section maps to a real piece of a GTM plan. In the next section you will run more targeted prompts to go deeper on each area.

---

## What You Have Learned

You now know how to load a Claude plugin and use it to generate a GTM strategy from scratch. The prompts below let you go deeper on each piece of the plan — run them one at a time and build up a complete GTM document as you go.

---

### Test Cases You Can Run

These are 9 standalone prompts. You can run them in any order, but they are grouped from broad to specific.

---

#### Prompt 1 — Create a complete GTM strategy

```
I am planning to launch a new B2B SaaS product.

Act as a Senior GTM Strategist and create a comprehensive Go-To-Market strategy.

Cover:
- Market opportunity
- Ideal Customer Profile (ICP)
- Target customer segments
- Buyer personas
- Value proposition
- Product positioning
- Competitive analysis
- Pricing strategy
- Distribution channels
- Customer acquisition strategy
- Launch timeline
- KPIs and success metrics

Provide a practical 90-day GTM roadmap.
```

---

#### Prompt 2 — Ideal Customer Profile (ICP) identification

```
Help me identify the Ideal Customer Profile for my product.

Analyze potential customer segments based on:
- Industry
- Company size
- Geography
- Annual revenue
- Technology adoption
- Business challenges
- Buying behavior

Create 3 ICP segments and rank them based on market opportunity, willingness to pay, and ease of acquisition.

Recommend which ICP we should target first and explain why.
```

---

#### Prompt 3 — Competitor and market positioning

```
I want to understand how my product should position itself in the market.

Conduct a competitive positioning exercise.

Identify:
- Direct competitors
- Indirect competitors
- Competitor strengths and weaknesses
- Pricing comparisons
- Feature differentiation
- Market gaps
- Competitive advantages

Create a competitor comparison matrix and recommend a positioning strategy that differentiates my product.
```

---

#### Prompt 4 — Pricing and packaging strategy

```
Develop a pricing and packaging strategy for my SaaS product.

Consider:
- Freemium model
- Starter plan
- Professional plan
- Enterprise plan

Identify suitable pricing metrics, feature restrictions, usage limits, and upgrade triggers.

Recommend pricing based on customer value, competitor positioning, and willingness to pay.

Explain the reasoning behind the pricing structure.
```

---

#### Prompt 5 — GTM channel and customer acquisition strategy

```
Develop a customer acquisition strategy for my product.

Evaluate the following channels:
- LinkedIn outbound
- Email marketing
- Content marketing
- SEO
- Paid advertisements
- Partnerships
- Product-led growth

For each channel, provide:
- Target audience
- Execution strategy
- Estimated acquisition cost assumptions
- Expected conversion funnel
- Success metrics

Prioritize the top 3 channels for an early-stage startup with a limited marketing budget.
```

---

#### Prompt 6 — 90-day product launch plan

```
Create a detailed 90-day GTM execution roadmap.

Divide the roadmap into:
- Pre-launch
- Launch
- Post-launch

Include:
- Marketing activities
- Sales enablement
- Content strategy
- Customer outreach
- Partnerships
- Product launch campaigns
- Customer feedback collection

Create weekly milestones, ownership, dependencies, and measurable KPIs.
```

---

#### Prompt 7 — GTM messaging and sales enablement

```
Act as a Product Marketing Manager.

Develop a complete messaging and sales enablement framework for my product.

Create:
- Product messaging framework
- One-line positioning statement
- Elevator pitch
- Website landing page copy
- LinkedIn launch announcement
- Cold email outreach sequence
- Sales pitch
- Frequently asked questions
- Objection-handling guide

Ensure the messaging focuses on customer pain points, business outcomes, and product differentiation.
```

---

### Advanced Test Cases — Attach your PRD

For the prompts below, attach your PRD document before running them. Claude will read your actual product requirements and base its output on what is in the document rather than making things up.

---

#### Prompt 8 — PRD to complete GTM strategy

```
I have attached my product requirement document.

Act as a Senior Product Manager and GTM Strategist.

Analyze the attached PRD and transform it into a comprehensive Go-To-Market strategy.

Use the PRD as the primary source of truth.

Perform the following:

1. Product Understanding
   - Identify the product vision
   - Extract core features and capabilities
   - Identify the problems being solved
   - Identify the product's unique value proposition

2. Market Analysis
   - Identify the target market
   - Define potential customer segments
   - Identify the ideal customer profile
   - Identify buyer personas

3. Positioning
   - Develop product positioning
   - Identify differentiation opportunities
   - Create messaging pillars
   - Define competitive advantages

4. GTM Strategy
   - Recommend launch channels
   - Develop customer acquisition strategies
   - Recommend pricing and packaging
   - Define distribution strategies

5. Execution Plan
   - Create a 90-day GTM roadmap
   - Define launch milestones
   - Assign recommended ownership
   - Define KPIs and success metrics

6. Risks and Recommendations
   - Identify GTM risks
   - Highlight missing information in the PRD
   - List assumptions that need validation

Do not invent product capabilities or customer data. Clearly distinguish between PRD facts, assumptions, and recommendations.
```

---

#### Prompt 9 — PRD to GTM execution plan

```
I have attached my product requirement document.

Act as a GTM Operations Lead and create an execution-ready launch plan.

Based on the attached PRD, generate:

1. Market Segmentation
   - TAM, SAM, and SOM assumptions
   - Target industries
   - Customer segments
   - ICP prioritization

2. Go-To-Market Motion
   - Product-led, sales-led, or hybrid approach
   - Recommended acquisition channels
   - Lead generation strategy
   - Sales funnel

3. Campaign Planning
   - Pre-launch campaigns
   - Launch campaigns
   - Post-launch campaigns
   - LinkedIn and email campaign copy

4. Sales Enablement
   - Sales deck outline
   - Battle cards
   - Objection-handling guide
   - Demo script

5. Launch Metrics
   - North Star metric
   - Weekly KPIs for the first 90 days
   - Leading and lagging indicators
   - Reporting cadence

Be specific. Use data from the PRD wherever possible and flag any gaps that need to be filled before launch.
```

---

## Plugin Skills Reference

The GTM plugin comes with 15 built-in skills. Each skill is a focused action you can trigger inside Claude. The table below shows what every skill does, which stage of GTM it belongs to, and when to use it.

| # | Skill | Stage | What it does | Use it when |
|---|---|---|---|---|
| 1 | `cold-email-kickoff` | Start | Guided entry point — checks your infrastructure, builds your sender profile, creates a lead magnet, writes a strategy and a campaign plan | You are starting cold email from scratch |
| 2 | `icp-onboarding` | Strategy | Scrapes your website and interviews you to write an ICP file covering your offer, filters, and banned industries | You have no ICP or offer written down yet |
| 3 | `lead-magnet-brainstorm` | Strategy | Scores 10 types of free offers and picks the top 2–3 for your audience | Your call-to-action is too direct or you need a better hook |
| 4 | `campaign-strategy` | Strategy | Generates 15–25 campaign ideas with list filters, personalisation angles, and value props | You are deciding which campaigns to run |
| 5 | `list-builder` | Lists | Builds the largest qualified lead list across Prospeo, GetLeads, Blitz, and lookalikes — with AI qualification against your ICP | You need leads for a specific segment |
| 6 | `competitor-engagers` | Lists | Finds people engaging with competitors' LinkedIn posts, then qualifies them against your ICP | You want people already interested in vendors like you |
| 7 | `buying-committee-mapper` | Lists | Maps which job titles to contact at each account — decision maker, champion, and blocker | More than one person per account needs to be reached |
| 8 | `list-quality-scorecard` | Lists | Grades a lead list on duplicates, job titles, catch-all addresses, email verification, and ICP fit | Before uploading a list to your sending platform |
| 9 | `b2b-cold-email-copywriting` | Copy | Writes or rewrites cold email sequences — 5 frameworks, interest-based CTAs, follow-up arc, and a pre-send quality check | You need sequences written or reply rates are low |
| 10 | `experiment-design` | Copy | Plans list-only, copy-only, or combined A/B tests with the right sample sizes | You want to know if a change actually worked |
| 11 | `email-deliverability-audit` | Operate | Checks SPF, DKIM, DMARC, domain reputation, and spam placement — flags domains under 1% reply rate | Replies drop, bounces spike, or before scaling volume |
| 12 | `positive-reply-scoring` | Measure | Classifies replies from your sending platform and calculates your positive reply rate against the 1% benchmark | Judging whether a campaign is working |
| 13 | `abm-target-accounts` | ABM | Sizes, scores, and tiers a target account list into A/B/C/D — then pushes audiences to LinkedIn, Meta, or Google | Starting an account-based marketing program |
| 14 | `abm-retargeting` | ABM | Plans account-level retargeting — stage moves, frequency caps, creative rotation, and multi-channel plays | Following up on accounts that have already engaged |
| 15 | `abm-measurement` | ABM | Measures your ABM program at account level — coverage, pipeline, attribution, ROI, and CAC | Reporting ABM results to stakeholders |