[← Lab 5.1.3 A: Security Foundation](../01-security-foundation-lesson/README.md) | [Lab 5.1.3 Overview](../README.md)

---

# Lab 5.1.3 B: Deployment

![banner](./images/banner.png)

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Part 1: Push Your Code to GitHub](#part-1-push-your-code-to-github)
- [Part 2: Deploy with Netlify](#part-2-deploy-with-netlify)
- [Part 3: Update Supabase URLs](#part-3-update-supabase-urls)
- [Part 4: Set the App URL and Test the Live Site](#part-4-set-the-app-url-and-test-the-live-site)
- [What You Learned](#what-you-learned)
- [Troubleshooting](#troubleshooting)

---

## Overview

Your app works, but only on `http://localhost:3000`, which nobody else can reach. In this lab you put ContractIQ online.

**Push to GitHub → deploy from the Netlify dashboard → make it public → update Supabase → test live**

By the end, you'll have a live ContractIQ site on a public URL that redeploys on every `git push`.

Claude Code handles the git work: you paste a prompt and Claude runs the commands. You create and deploy the Netlify project yourself in the Netlify dashboard, so you see exactly where your environment variables go. The Supabase settings are also yours to apply in the Supabase dashboard.

> 🔒 **Keep secrets private.** Add your environment variable values only in the Netlify dashboard. Never paste them into the Claude chat. The prompts below ask Claude to work with variable **names** only. If Claude ever prints a key value, treat that key as exposed and rotate it.

---

## Prerequisites

✅ **Lab 5.1.3 A completed.** The security fixes are applied and verified.

✅ **Claude Code Desktop** open on your `dev-os` folder.

✅ **Your `dev-os` fork on GitHub**, with the repo cloned on your computer.

✅ **A Netlify account.** Create one at [netlify.com](https://www.netlify.com) by signing up with GitHub.

✅ **Your Supabase project** (`contractIQ-db`) and the keys in `contractiq/.env.local`, from Lab 5.1.2.

---

## Part 1: Push Your Code to GitHub

Netlify deploys from your GitHub repository, so your code has to be there first. Claude runs the git commands for you.

### Step 1: Check That Secrets Are Ignored

Your `.env.local` file holds your API keys and must never reach GitHub. Ask Claude to confirm it is ignored:

```
Before I push to GitHub, check that no secrets will be committed. Run git status and confirm contractiq/.env.local and any other .env files are ignored and not staged. Confirm contractiq/.gitignore lists .env.local, node_modules and .next. Do not print any secret values. If anything is wrong, fix the .gitignore and tell me what you changed.
```

![Claude confirms secrets are ignored](./images/1.png)

> ✅ **Checkpoint:** Claude reports that `.env.local` is ignored and nothing secret is staged.

### Step 2: Commit and Push

```
Stage all changes, commit them with the message "Build full-stack AI contract review app with Supabase", and push to origin main (use master if that is the default branch). Show me the push result and the GitHub URL of the repo.
```

![Claude pushes to GitHub](./images/2.png)

> ✅ **Checkpoint:** your fork on GitHub shows the `contractiq/` folder, and there is no `.env.local` in it.

---

## Part 2: Deploy with Netlify

You deploy from the Netlify dashboard. Netlify reads your code from GitHub, builds it, and keeps your secret keys on its own servers. You do it in two passes: first the private keys, then the public ones.

### Step 3: Prepare the Repo for Netlify

ContractIQ lives in the `contractiq` subfolder, so Netlify needs to know where to build. Ask Claude to check the build and add the Netlify settings file:

```
Before I deploy from the Netlify dashboard, run the app locally with npm run dev from the contractiq folder and make sure it starts without errors. Then run npm run build and fix any build issues without changing the existing app logic. Make sure a netlify.toml at the repo root sets base = "contractiq" and uses the @netlify/plugin-nextjs plugin. Commit and push any changes to origin main. Do not deploy and do not print any secret values.
```

> ✅ **Checkpoint:** the local build passes, and your latest code, including `netlify.toml`, is on GitHub.

### Step 4: Create the Project and Add Your Secret Keys

Open the [Netlify dashboard](https://app.netlify.com) and click **Add new project**.

![Add new project](./images/3.png)

Under **Import a Git repository**, click **GitHub**.

![Import from GitHub](./images/4.png)

If Netlify asks for permission to access your GitHub repositories, click **Authorize**. Then search for **dev-os** and select your repository.

![Search for dev-os](./images/5.png)

Give your project a name. This becomes your site address, `https://your-project-name.netlify.app`, so choose something short.

![Name your project](./images/6.png)

Scroll down to **Environment variables**, click **Add environment variables** and choose **Import from a .env file**.

![Import from a .env file](./images/7.png)

Now add the **secret** values:

1. Open `contractiq/.env.local` on your computer.
2. Copy every line that does **not** contain `NEXT_PUBLIC`. That is `SUPABASE_SERVICE_ROLE_KEY`, `AZURE_API_KEY`, `AZURE_PROJECT_ENDPOINT`, `AZURE_AGENT_NAME` and any other private values.
3. Paste them into the **Contents of .env file** box.
4. Tick **Contains secret values**.

![Tick Contains secret values](./images/8.png)

5. Scroll to the bottom and click **Deploy**.

> 🔒 Paste these values only into the Netlify box. Never paste them into the Claude chat, and never commit them to GitHub.

This first deploy can fail or show an error, because the public variables are not added yet. That is expected. You add them next.

> ✅ **Checkpoint:** the project exists in Netlify, and its first deploy has started.

### Step 5: Add the Public Variables and Redeploy

Open your new project, then go to **Project configuration** → **Environment variables**. Click **Add a variable** and choose **Import from a .env file**.

![Add a variable, then Import from a .env file](./images/9.png)

1. Copy every line from `contractiq/.env.local` that **does** contain `NEXT_PUBLIC` (`NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_ANON_KEY` and `NEXT_PUBLIC_APP_URL`).
2. Paste them into the **Contents of .env file** box.
3. Leave **Contains secret values** **unticked** this time. Public variables must stay readable so the browser can use them.
4. Click **Import variables** at the bottom.

![Paste the NEXT_PUBLIC variables](./images/10.png)

> `NEXT_PUBLIC_APP_URL` may still say `http://localhost:3000`. That is fine for now. You set it to your live URL in Step 10.

Now deploy again. Open **Deploys**, click **Trigger deploy** and choose **Deploy project**.

![Trigger deploy](./images/11.png)

Wait for the new production deploy to finish. When every stage of the deploy log shows **Complete**, the site is deployed.

![Deploy complete](./images/12.png)

> ✅ **Checkpoint:** the latest production deploy shows **Published**, and every stage in the deploy log is **Complete**.

### Step 6: Make the Site Public

New Netlify projects are private. Open your project's **Project overview** and click **Make public**.

![Click Make public](./images/13.png)

Choose **Public (Anyone on the internet)** and click **Make public** again. Then open your site address, `https://your-project-name.netlify.app`, in a browser.

![Choose Public](./images/14.png)

![Live app landing page](./images/15.png)

> ✅ **Checkpoint:** your Netlify URL loads in a private/incognito window without a Netlify login, and the ContractIQ landing page appears.

---

## Part 3: Update Supabase URLs

### Step 7: Open URL Configuration

Open your Supabase project `contractIQ-db`, click **Authentication** in the left sidebar, then **URL Configuration** under **Configuration**.

### Step 8: Update the Site URL

Replace **Site URL** with your Netlify URL:

```
https://your-app-name.netlify.app
```

![Update site URL](./images/16.png)

### Step 9: Add Redirect URLs

Under **Redirect URLs**, click **Add URL**, add both entries and click **Save**:

```
https://your-app-name.netlify.app/**
https://your-app-name.netlify.app/auth/callback
```

![Supabase URL Configuration](./images/17.png)

> ✅ **Checkpoint:** **Site URL** shows your Netlify address, and **Redirect URLs** lists both entries (`Total URLs: 2`).

---

## Part 4: Set the App URL and Test the Live Site

### Step 10: Set NEXT_PUBLIC_APP_URL

`NEXT_PUBLIC_APP_URL` tells the app its own public address. Locally it is `http://localhost:3000`. On the live site it must be your Netlify URL.

1. In Netlify, open your project and go to **Project configuration** → **Environment variables**.
2. Find `NEXT_PUBLIC_APP_URL`, open its menu and click **Edit**.
3. Set the value to your live Netlify URL (https only, no trailing slash) and save:

```
https://your-project-name.netlify.app
```

![NEXT_PUBLIC_APP_URL in Netlify](./images/18.png)

4. Open **Deploys**, click **Trigger deploy** and choose **Deploy project**, so the new value takes effect.

Then update your local file the same way. Open `contractiq/.env.local` and change `NEXT_PUBLIC_APP_URL` to the same URL.

![NEXT_PUBLIC_APP_URL in .env.local](./images/19.png)

> ✅ **Checkpoint:** `NEXT_PUBLIC_APP_URL` shows your Netlify URL in Netlify, and the new production deploy has finished.

### Step 11: Test the Live App

Open your live Netlify URL in your browser and test the full flow yourself, since sign-in and upload need a real session:

1. Sign up with a test account and log in. You should land on the dashboard, not `localhost`.
2. Upload the sample MSA and open the extracted key terms.
3. Reload the page and confirm the contract is still on the dashboard.

![Live dashboard on Netlify](./images/20.png)

> ✅ **Checkpoint:** you signed up, uploaded a contract and saw it on the dashboard at your Netlify URL.

---

## What You Learned

| Topic | What you learned |
|---|---|
| **Prompt-driven preparation** | How to run git checks, local builds, commits and pushes with Claude Code. |
| **Deploying from the dashboard** | How to import a GitHub repo into Netlify, add secret and public environment variables, trigger a deploy and make the site public. |
| **Keeping secrets safe** | How to keep secrets out of GitHub and the browser, and set them as environment variables on the host. |
| **Supabase redirect URLs** | Why Supabase needs your production URL, and how to set the Site URL and Redirect URLs. |
| **Continuous deployment** | How every `git push` to `main` now redeploys the app automatically. |
| **Testing the live site** | How to confirm the full flow (sign up, upload, reload) on your live URL in a browser. |

You shipped it. A founder who spent 90 minutes on a 30-page contract now has a tool with real authentication, a live database and a public URL anyone can open. In the next lab you replace the OpenAI backend with an Azure AI Foundry agent.

---

## Troubleshooting

Start by reproducing the problem locally:

```
My deployed ContractIQ app has a problem: [describe what you see]. Check whether the dev server is already running and give me the local URL, or start it from the contractiq folder with npm run dev. Reproduce the issue locally and tell me whether it also happens there.
```

Once Claude applies a fix, push it to GitHub and redeploy: in Netlify, open **Deploys** and click **Trigger deploy** → **Deploy project** (Step 5).

**Check your environment variables first.** Most post-deployment issues come from a missing or incorrect variable:

```
List the names (not the values) of the environment variables in contractiq/.env.local and contractiq/.env.local.example, and tell me which ones I need to set on Netlify. Never print secret values.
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

Then open your project in Netlify, go to **Project configuration** → **Environment variables** and compare. Add anything missing, then open **Deploys** and click **Trigger deploy** → **Deploy project**.

![Netlify environment variables](./images/21.png)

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
