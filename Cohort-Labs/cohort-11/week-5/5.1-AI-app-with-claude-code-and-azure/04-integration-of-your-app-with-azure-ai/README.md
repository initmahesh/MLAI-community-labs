[← Lab 5.1.3 B: Deployment](../03-security-and-deployment-part/02-deployment-lesson/README.md) | [Course Overview](../README.md)

---

# Lab 5.1.4: Connect Your App to an Azure AI Foundry Agent

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Before You Start: Continuing from the Previous Labs](#before-you-start-continuing-from-the-previous-labs)
- [Part 1: Give Claude the Azure Skill](#part-1-give-claude-the-azure-skill)
- [Part 2: Replace the OpenAI Backend](#part-2-replace-the-openai-backend)
- [Part 3: Test and Deploy](#part-3-test-and-deploy)
- [Part 4: Watch Your Agent Work in Real Time](#part-4-watch-your-agent-work-in-real-time)
- [What You Learned](#what-you-learned)
- [Troubleshooting](#troubleshooting)

---

## Overview

You have an AI agent in Azure AI Foundry and a live web app, but right now they live in separate worlds. Your app still calls OpenAI, and your agent has no idea your app exists. In this lab you build the bridge between them.

**Load the Azure skill → replace the OpenAI backend → add your Azure keys → test locally → deploy → watch the Traces**

By the end, ContractIQ talks to your Azure AI agent, and you can watch every conversation in real time, including how many tokens it used and what it cost.

You run almost all of it from Claude Code: each step gives you one prompt to paste, and Claude edits the code and pushes it to GitHub. The only things you do yourself are copying three values from the Azure AI Foundry dashboard into your `.env.local` file, adding them to Netlify and triggering the deploy, and checking the results.

> 🔒 **Keep secrets private.** Never paste your Azure keys into the chat. You add them to `.env.local` yourself in Step 5, and the prompts below ask Claude to work with environment variable **names** only. If Claude ever prints a key value in the chat, treat that key as exposed and rotate it.

---

## Prerequisites

✅ **Lab 5.1.3 completed.** ContractIQ is live on Netlify and redeploys on every `git push`.

✅ **Week 4, Lab 01 completed.** This is where you created your AI agent in Azure AI Foundry.

✅ **Claude Code Desktop** open on your `dev-os` folder, and your Netlify project from Lab 5.1.3 B.

✅ **Your ContractIQ app** running correctly with the OpenAI backend. If it is not, go back and finish the earlier labs first.

Think of the live app and the agent as the two ends of a bridge. This lab is the final connection.

---

## Before You Start: Continuing from the Previous Labs

This lab continues directly from the previous labs. In them you built your AI agent in Azure AI Foundry (Week 4, Lab 01) and your ContractIQ app, which is now live on Netlify. Those two pieces are still separate: the app calls OpenAI, and your agent doesn't know the app exists.

This lab connects them. You swap the OpenAI backend for your Azure agent, then use Azure AI Foundry's Traces to see every conversation, with its token usage and cost.

---

## Part 1: Give Claude the Azure Skill

A skill is a file of instructions that tells Claude exactly how to do a task. This one teaches Claude how to wire an app to an Azure AI Foundry agent.

### Step 1: Open Your Project

Open **Claude Code Desktop** and load the project you built.

![Open your project in Claude Code Desktop](./images/1.png)

### Step 2: Download the Skill File

Download the skill file for this lab, then move it into your project's main folder, the same folder where your app code lives.

➡️ **[Download `skill.md`](https://pragyaallc-my.sharepoint.com/:t:/g/personal/anushka_srivastava_legalgraph_ai/cQquNaLvxZbFQ6Dhh47lydiTEgUBs_MltsKQi2GY1HXZSfziqQ)**

### Step 3: Create the Right Folder for the Skill

In Claude Code, attach the skill file you downloaded and paste this prompt:

```
Place the attached skill file into skills/azure-ai-foundry/skill.md, creating the folder if it does not exist.
```

Claude creates the folder and puts the file in the right location.

![Claude places the skill file](./images/2.png)

> **Why does the folder name matter?** Claude Code looks for skills in specific locations. Putting the file in the right place is how Claude knows which skill to use when you ask it for help.

> ✅ **Checkpoint:** `skills/azure-ai-foundry/skill.md` exists in your project.

---

## Part 2: Replace the OpenAI Backend

### Step 4: Run Claude and Let It Do the Work

Paste this prompt into Claude Code exactly as written:

```
Use the @skills/azure-ai-foundry/skill.md file to replace the existing OpenAI backend pipeline with the Azure AI Foundry agent.
```

Claude asks for your Azure values, one question at a time. You will not paste them into the chat. You add them to `.env.local` yourself in Step 5, so keeping them out of the chat keeps them private.

For the first question, **What is your AZURE_API_KEY?**, select **I'll add it myself later**.

![Claude asks for AZURE_API_KEY](./images/3.png)

For every question that follows (the endpoint and agent details), select **I'll add it myself later** again, then click **Send all**.

![Select I'll add it myself later and click Send all](./images/4.png)

Claude then reads the skill and updates your codebase. This is the moment the bridge gets built, so let it run without interrupting it.

> ✅ **Checkpoint:** Claude finishes and lists the files it changed, with the OpenAI calls replaced by calls to your Azure agent.

### Step 5: Update Your Keys

When Claude finishes, it adds the Azure variables to `contractiq/.env.local.example`. You copy them into your real `.env.local` file and fill in the values from Azure AI Foundry.

**Copy the variable names**

1. In Claude Code, open the **Files** panel, expand the `contractiq` folder and open **`.env.local.example`**.
2. Find the **Azure AI Foundry agent** block and copy its three lines:

```
AZURE_API_KEY=
AZURE_PROJECT_ENDPOINT=
AZURE_AGENT_NAME=
```

![The Azure block in .env.local.example](./images/5.png)

3. Open **`contractiq/.env.local`** and paste the three lines at the end of the file.

**Get the values from Azure AI Foundry**

4. Open the **Azure AI Foundry** dashboard and your project. On the **Home** page you will see the **API key** and **Project endpoint** boxes. Click the copy icon on the **API key** box.

![Copy the API key](./images/6.png)

5. Paste it after `AZURE_API_KEY=` in `.env.local`.
6. Back on the **Home** page, click the copy icon on the **Project endpoint** box and paste it after `AZURE_PROJECT_ENDPOINT=`. It looks like `https://<resource>.services.ai.azure.com/api/projects/<project>`.
7. Go to **Agents** and find your agent. Its name is the value for `AZURE_AGENT_NAME`. To check the exact spelling, click **View endpoint**.

![View the agent endpoint](./images/7.png)

![The agent name in the pop-up](./images/8.png)

8. Paste the exact agent name after `AZURE_AGENT_NAME=` in `.env.local` and save the file.

Your three lines now look like this, with your own values:

```
AZURE_API_KEY=your-key-here
AZURE_PROJECT_ENDPOINT=your-project-endpoint-here
AZURE_AGENT_NAME=your-agent-name-here
```

> **Tip:** you no longer need `OPENAI_API_KEY`. You can delete that line from `.env.local`.

> ✅ **Checkpoint:** `contractiq/.env.local` contains `AZURE_API_KEY`, `AZURE_PROJECT_ENDPOINT` and `AZURE_AGENT_NAME` with your real values, and the file is saved.

---

## Part 3: Test and Deploy

### Step 6: Test Your App Locally

Test the app on your own computer before it goes live. Ask Claude to start it:

```
Check whether the dev server is already running and give me the local URL, or start it from the contractiq folder with npm run dev. Tell me when the app is ready.
```

Open the app in your browser, click through the features and send a message through your AI agent. The reply should now come from your Azure agent.

If the app does not get a response from your agent, see [Troubleshooting](#troubleshooting).

> ✅ **Checkpoint:** you send a message in the app and get a reply from your Azure AI agent.

### Step 7: Push Your Code and Redeploy on Netlify

First, push your latest changes to GitHub:

```
Stage all changes, commit them with the message "Replace OpenAI backend with Azure AI Foundry agent", and push to origin main (use master if that is the default branch). Make sure no .env files are committed. Show me the push result.
```

Netlify keeps its own copy of your settings and does not read your local `.env.local`, so add the Azure values to it yourself:

1. Open your project in the [Netlify dashboard](https://app.netlify.com) and go to **Project configuration** → **Environment variables**.
2. Click **Add a variable** and choose **Import from a .env file**.

![Add a variable, then Import from a .env file](./images/9.png)

3. Open `contractiq/.env.local`, copy the three Azure lines, with their values, and paste them into the box. They look like this:

```
AZURE_API_KEY=
AZURE_PROJECT_ENDPOINT=
AZURE_AGENT_NAME=
```

4. Tick **Contains secret values**, then click **Import variables** at the bottom.

> 🔒 Paste these values only into the Netlify box. Never paste them into the Claude chat or commit them to GitHub.

Finally, deploy with the new variables. Open **Deploys**, click **Trigger deploy** and choose **Deploy project**. Wait until the latest production deploy shows **Published**.

![Trigger deploy in Netlify](./images/10.png)

Then open your live Netlify URL, open a contract and send a message in the chat. The reply now comes from your Azure agent.

![Chat with the Azure agent on the live site](./images/11.png)

> ✅ **Checkpoint:** `AZURE_API_KEY`, `AZURE_PROJECT_ENDPOINT` and `AZURE_AGENT_NAME` appear in Netlify, the latest deploy finished after you added them, and chat works on your live URL.

---

## Part 4: Watch Your Agent Work in Real Time

### Step 8: Watch Your Agent Work in Real Time

This is the bonus that makes Azure AI Foundry worth using. Open your Azure AI Foundry dashboard and find the **Traces** section.

> **Traces** are a detailed activity log. Every time a user sends a message to your app, Azure records it as a trace: what was sent, what the AI replied, how many tokens were used and what it cost. A **token** is roughly a word or a piece of a word. The more tokens, the higher the cost.

To view your agent's traces:

1. Open the Azure AI Foundry project that contains your agent.
2. Select the agent you created.
3. Go to the **Traces** section.
4. Open a trace to see the details of each request:
   - **Tokens In** and **Tokens Out**
   - **Total Token Usage**
   - **Execution Cost**
   - The full request and response, for debugging

![Traces in Azure AI Foundry](./images/12.png)

This is where you monitor real usage, catch problems early and see what your agent does behind the scenes.

> ✅ **Checkpoint:** after you send a message in the live app, a new trace appears in Azure AI Foundry with its token counts and cost.

---

## What You Learned

| Topic | What you learned |
|---|---|
| **Skills** | How a skill file gives Claude exact instructions for a task, and where Claude Code looks for skills. |
| **Swapping a backend** | How to replace the OpenAI pipeline with an Azure AI Foundry agent using one prompt. |
| **Azure credentials** | Where to find `AZURE_API_KEY`, `AZURE_PROJECT_ENDPOINT` and `AZURE_AGENT_NAME`, and why they stay in `.env.local` and Netlify, never in GitHub. |
| **Local testing** | How to confirm the new backend works on your computer before you deploy it. |
| **Redeploying** | How to push to GitHub, add secret environment variables in the Netlify dashboard and trigger a new deploy. |
| **Traces** | How to monitor every conversation, with token usage and cost, in Azure AI Foundry. |

You shipped it. ContractIQ now has a brain powered by Azure AI Foundry, and you can watch that brain work in real time through the Traces dashboard.

---

## Troubleshooting

**Check your environment variables first.** Most problems come from a missing or incorrect variable:

```
List the names (not the values) of the environment variables in contractiq/.env.local and tell me which ones I need to have set on Netlify, especially AZURE_API_KEY, AZURE_PROJECT_ENDPOINT and AZURE_AGENT_NAME. Never print secret values.
```

Then compare that list with **Project configuration** → **Environment variables** in Netlify. Add anything missing, then open **Deploys** and click **Trigger deploy** → **Deploy project**.

**The app gets no response from the agent**

```
My ContractIQ app is not getting a response from my Azure AI Foundry agent. The error is: [paste the error from the browser console or terminal]. Check the agent integration code and the AZURE_API_KEY, AZURE_PROJECT_ENDPOINT and AZURE_AGENT_NAME names in contractiq/.env.local (do not print the values), then fix the problem.
```

**It works locally but not on the live site**

```
Chat works locally with my Azure agent but fails on the live Netlify site. The browser console shows: [paste the error]. Review the Azure integration code, tell me which environment variables it needs in production (names only), and explain what could differ between local and Netlify.
```

**Build failed**

```
My Netlify deploy failed with this error: [paste the full error from the build log]. Fix it so the build succeeds.
```

**No traces appear in Azure AI Foundry**

Send a new message in the app first, then refresh the **Traces** page. If it stays empty, confirm you are in the same Azure AI Foundry project and agent that your endpoint points to.

**Claude cannot find the skill**

```
Check that skills/azure-ai-foundry/skill.md exists in my project. If it is missing or in the wrong place, move the attached skill file there, then confirm the path.
```

---

[← Back to Course Overview](../README.md)
