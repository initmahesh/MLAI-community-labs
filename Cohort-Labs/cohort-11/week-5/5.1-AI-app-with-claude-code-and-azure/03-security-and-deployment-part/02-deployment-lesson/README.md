[← Lab 5.1.3 A: Security Foundation](../01-security-foundation-lesson/README.md) | [Lab 5.1.3 Overview](../README.md)

---

# Lab 5.1.3 B: Deployment

![banner](./images/banner.png)

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Part 1: Connect Netlify to Claude Code](#part-1-connect-netlify-to-claude-code)
- [Part 2: Push Your Code to GitHub](#part-2-push-your-code-to-github)
- [Part 3: Deploy with Claude](#part-3-deploy-with-claude)
- [Part 4: Make Your Site Public](#part-4-make-your-site-public)
- [Part 5: Update Supabase URLs](#part-5-update-supabase-urls)
- [Part 6: Set the App URL and Test the Live Site](#part-6-set-the-app-url-and-test-the-live-site)
- [What You Learned](#what-you-learned)
- [Troubleshooting](#troubleshooting)

---

## Overview

Your app works, but only on `http://localhost:3000`, which nobody else can reach. In this lab you put ContractIQ online.

**Connect Netlify → push to GitHub → deploy → make it public → update Supabase → test live**

By the end, you'll have a live ContractIQ site on a public URL that redeploys on every `git push`.

You run almost all of it from Claude Code: each step gives you one prompt to paste, and Claude runs the commands and uses the Netlify connector. A few settings exist only in the Netlify and Supabase dashboards. For those, Claude gives you the exact values and you apply them yourself.

> 🔒 **Keep secrets private.** The prompts below ask Claude to work with environment variable **names** only. If Claude ever prints a key value in the chat, treat that key as exposed and rotate it.

---

## Prerequisites

✅ **Lab 5.1.3 A completed.** The security fixes are applied and verified.

✅ **Claude Code Desktop** open on your `dev-os` folder.

✅ **Your `dev-os` fork on GitHub**, with the repo cloned on your computer.

✅ **Your Supabase project** (`contractIQ-db`) and the keys in `contractiq/.env.local`, from Lab 5.1.2.

---

## Part 1: Connect Netlify to Claude Code

Before deploying, connect Netlify as a connector inside Claude Code. This is what lets Claude talk directly to Netlify: setting environment variables, triggering builds and confirming the production URL, all from a single prompt.

### Step 1: Open Plugins and Search for Netlify

In Claude Code, click **Plugins** in the left sidebar. In the search box, type **Netlify**.

![Open Plugins and search for Netlify](./images/1.png)

### Step 2: Select Netlify

From the search results, select the **Netlify** connector (by Netlify).

![Select the Netlify connector](./images/2.png)

### Step 3: Click Connect

On the Netlify page, the connector shows **Not connected**. Click **Connect**.

![Click Connect](./images/3.png)

### Step 4: Continue with GitHub

Netlify opens a login page. Click **Continue with GitHub**, using the GitHub account where you forked the `dev-os` repo. This links Netlify directly to your repositories so it can deploy from them.

![Continue with GitHub](./images/4.png)

GitHub then asks you to authorize Netlify. Click **Authorize netlify**.

![Authorize Netlify on GitHub](./images/5.png)

### Step 5: Go Back to Claude and Click Connect Again

Return to Claude Code. On the Netlify page, click **Connect** again, the same button as in Step 3. This opens an authorization page in your browser.

### Step 6: Authorize in the Browser

On the Netlify page that opens, click **Authorize**. This lets Claude reach the teams and projects your Netlify account can already access.

![Authorize Claude on Netlify](./images/6.png)

### Step 7: Authorize Claude

Netlify sends you to a final confirmation page for Claude. Check that the **Claude account** is yours, then click **Connect and open desktop app**.

![One last check](./images/7.png)

Back in Claude Code, the Netlify connector now shows **Connected**.

![Netlify connector connected](./images/8.png)

> ✅ **Checkpoint:** **Netlify** shows **Connected** in Claude Code, and your Netlify account is linked to your GitHub account.

> **Learn more:** [Claude Code →](https://docs.anthropic.com/en/docs/claude-code)

---

## Part 2: Push Your Code to GitHub

Netlify deploys from your GitHub repository, so your code has to be there first. Claude runs the git commands for you.

### Step 8: Check That Secrets Are Ignored

Your `.env.local` file holds your API keys and must never reach GitHub. Ask Claude to confirm it is ignored:

```
Before I push to GitHub, check that no secrets will be committed. Run git status and confirm contractiq/.env.local and any other .env files are ignored and not staged. Confirm contractiq/.gitignore lists .env.local, node_modules and .next. Do not print any secret values. If anything is wrong, fix the .gitignore and tell me what you changed.
```

> ✅ **Checkpoint:** Claude reports that `.env.local` is ignored and nothing secret is staged.

### Step 9: Commit and Push

```
Stage all changes, commit them with the message "Build full-stack AI contract review app with Supabase", and push to origin main (use master if that is the default branch). Show me the push result and the GitHub URL of the repo.
```

> ✅ **Checkpoint:** your fork on GitHub shows the `contractiq/` folder, and there is no `.env.local` in it.

---

## Part 3: Deploy with Claude

### Step 10: Run the Deploy Prompt

Paste this prompt into Claude Code:

```
Before deployment, run the app locally using npm run dev from the contractiq folder and make sure it starts without errors. Then run npm run build and fix any build issues without changing the existing app logic. The app lives in the contractiq subfolder, so make sure a netlify.toml at the repo root sets base = "contractiq". Once both work successfully, deploy the app to my already connected Netlify site using the Netlify connector, set my environment variables from contractiq/.env.local on the site, and verify the production URL.
```

Claude tests the app locally, fixes any build errors, adds a `netlify.toml` so Netlify builds the `contractiq` folder, deploys through the connector, sets your environment variables and returns a live URL like `https://your-app-name.netlify.app`.

![Live app landing page](./images/9.png)

> ✅ **Checkpoint:** Claude reports a production URL, and the ContractIQ landing page loads when you open it.

---

## Part 4: Make Your Site Public

### Step 11: Make the Site Public

New Netlify projects are private. Ask Claude to open the site up:

```
Using the Netlify connector, check whether my ContractIQ site is public or private. If you can make it public, do it. If the connector can't change site access, tell me the exact steps for the Netlify dashboard.
```

If Claude can't change it, open your project in the Netlify dashboard, click **Make public**, choose **Public (anyone on the internet)** and confirm.

![Make public](./images/10.png)

> ✅ **Checkpoint:** your Netlify URL loads in a private/incognito window without a Netlify login.

---

## Part 5: Update Supabase URLs

Supabase still thinks your app lives on `localhost`. It needs your production URL to redirect users back correctly after they sign up or log in. Ask Claude for the exact values:

```
Using my live Netlify URL, give me the exact values for the Supabase URL Configuration of my contractIQ-db project: the Site URL, and the two Redirect URLs (the /** wildcard and /auth/callback). If you can apply them, do it. Otherwise give me copy-paste blocks and tell me where to click.
```

If Claude can't apply them, follow Steps 12 to 14 in the Supabase dashboard.

### Step 12: Open URL Configuration

Open your Supabase project `contractIQ-db`, click **Authentication** in the left sidebar, then **URL Configuration** under **Configuration**.

### Step 13: Update the Site URL

Replace **Site URL** with your Netlify URL:

```
https://your-app-name.netlify.app
```

![Update site URL](./images/11.png)

### Step 14: Add Redirect URLs

Under **Redirect URLs**, click **Add URL**, add both entries and click **Save**:

```
https://your-app-name.netlify.app/**
https://your-app-name.netlify.app/auth/callback
```

![Supabase URL Configuration](./images/12.png)

> ✅ **Checkpoint:** **Site URL** shows your Netlify address, and **Redirect URLs** lists both entries (`Total URLs: 2`).

---

## Part 6: Set the App URL and Test the Live Site

### Step 15: Set NEXT_PUBLIC_APP_URL

`NEXT_PUBLIC_APP_URL` tells the app its own public address. Locally it is `http://localhost:3000`. On the live site it must be your Netlify URL.

```
Set NEXT_PUBLIC_APP_URL to my live Netlify URL. Update it in contractiq/.env.local, then add or update it on my Netlify site using the Netlify connector, with the same value for all deploy contexts. Trigger a new production deploy and tell me when it finishes. Do not print any other environment variable values.
```

Claude updates the local file:

![NEXT_PUBLIC_APP_URL in .env.local](./images/13.png)

And the variable on Netlify, under **Project configuration** → **Environment variables**:

![NEXT_PUBLIC_APP_URL in Netlify](./images/14.png)

> ✅ **Checkpoint:** `NEXT_PUBLIC_APP_URL` is set on Netlify, and the latest deploy finished after you added it.

### Step 16: Test the Live App

Start with a smoke test:

```
Smoke test my live ContractIQ site at https://your-app-name.netlify.app. Check that the home page returns 200, that a protected API route such as /api/contracts returns 401 without a login, that the response headers include X-Frame-Options and X-Content-Type-Options, and that no page redirects to localhost. Report each result as pass or fail.
```

Then test the full flow in your browser, since sign-in and upload need a real session:

1. Sign up with a test account and log in. You should land on the dashboard, not `localhost`.
2. Upload the sample MSA and open the extracted key terms.
3. Reload the page and confirm the contract is still on the dashboard.

![Live dashboard on Netlify](./images/15.png)

> ✅ **Checkpoint:** the smoke test passes, and you signed up, uploaded a contract and saw it on the dashboard at your Netlify URL.

---

## What You Learned

| Topic | What you learned |
|---|---|
| **Connecting Netlify** | How to connect Netlify to Claude Code with a connector and deploy through it. |
| **Prompt-driven deployment** | How to run git checks, commits, pushes, deployments and environment variable changes with prompts. |
| **Keeping secrets safe** | How to keep secrets out of GitHub and the browser, and set them as environment variables on the host. |
| **Supabase redirect URLs** | Why Supabase needs your production URL, and how to set the Site URL and Redirect URLs. |
| **Continuous deployment** | How every `git push` to `main` now redeploys the app automatically. |
| **Smoke testing** | How to check a live site with a prompt, then confirm the full flow in a browser. |

You shipped it. A founder who spent 90 minutes on a 30-page contract now has a tool with real authentication, a live database and a public URL anyone can open. In the next lab you replace the OpenAI backend with an Azure AI Foundry agent.

---

## Troubleshooting

Start by reproducing the problem locally:

```
My deployed ContractIQ app has a problem: [describe what you see]. Check whether the dev server is already running and give me the local URL, or start it from the contractiq folder with npm run dev. Reproduce the issue locally and tell me whether it also happens there.
```

Once Claude applies a fix, redeploy with the prompt from Step 10.

**Check your environment variables first.** Most post-deployment issues come from a missing or incorrect variable:

```
Using the Netlify connector, list the names (not the values) of the environment variables set on my ContractIQ site. Compare them with contractiq/.env.local and contractiq/.env.local.example, tell me which are missing, add any that are missing, and trigger a redeploy. Never print secret values.
```

These must be set:

```
NEXT_PUBLIC_SUPABASE_URL
NEXT_PUBLIC_SUPABASE_ANON_KEY
SUPABASE_SERVICE_ROLE_KEY
OPENAI_API_KEY
MAX_CHAT_HISTORY
NEXT_PUBLIC_APP_URL
```

To check by hand, open your project in Netlify and go to **Project configuration** → **Environment variables**.

![Netlify environment variables](./images/16.png)

**Build failed**

```
My Netlify deploy failed with this error: [paste the full error from the build log]. Fix it so the build succeeds.
```

**Blank page or crash after deploying**

```
My app deploys on Netlify but shows a blank page or crashes. The browser console shows: [paste the error]. It works locally. Diagnose what is different in production and fix it.
```

**Login redirects to localhost**

```
After logging in on the live Netlify site, the app redirects to localhost:3000. Check the Supabase URL Configuration and confirm the Site URL and Redirect URLs are correct for https://my-app.netlify.app.
```

**A feature works locally but breaks on the live site**

```
This feature works locally but is broken on the live Netlify site: [describe the feature]. The browser console shows: [paste the error]. Diagnose what differs between local and production and fix it.
```

---

[← Back to Lab 5.1.3 Overview](../README.md) | [Next: Lab 5.1.4, Azure AI Integration →](../../04-integration-of-your-app-with-azure-ai/README.md)
