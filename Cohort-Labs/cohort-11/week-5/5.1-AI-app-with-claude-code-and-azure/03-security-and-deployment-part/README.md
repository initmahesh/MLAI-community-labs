[← Lab 5.1.2 Building the Application](../02-building-the-application-lesson/README.md) | [Lab 5.1.4 Azure AI Integration →](../04-integration-of-your-app-with-azure-ai/README.md)

---

# Lab 5.1.3: Secure and Deploy Your App

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [The Two Parts of This Lab](#the-two-parts-of-this-lab)
- [What You Will Walk Away With](#what-you-will-walk-away-with)

---

## Overview

Your app already works on `http://localhost:3000`, and that was the easy part. This lab covers what has to happen *after* local development, before real users can touch it. First you scan the code for the security mistakes every fast-moving build accumulates and fix them. Then you push the code to GitHub and put the app on a public URL.

**Security scan and fixes → verify → push to GitHub → deploy to Netlify → point Supabase at the live URL**

Both parts start in Claude Code Desktop. The security part stays inside Claude Code. In the deployment part, Claude handles the git work, and you deploy from the Netlify dashboard and set the redirect URLs in the Supabase dashboard.

---

## Prerequisites

✅ **Lab 5.1.2 completed.** `npm run dev` inside `contractiq/` must give you a working ContractIQ app at `http://localhost:3000`, connected to Supabase.

✅ **Claude Code Desktop** open on your `dev-os` folder.

✅ **Your `dev-os` fork on GitHub**, from Lab 5.1.1.

✅ **A Netlify account.** You can create one at [netlify.com](https://www.netlify.com) by signing up with GitHub.

---

## The Two Parts of This Lab

| Part | Lab | What You Do |
|---|---|---|
| 1 | [Lab 5.1.3 A: Security Foundation](./01-security-foundation-lesson/README.md) | Run the `security-foundation` skill to scan the codebase and fix hardcoded secrets, missing auth checks, leaky errors and other common vulnerabilities |
| 2 | [Lab 5.1.3 B: Deployment](./02-deployment-lesson/README.md) | Push your code to GitHub and deploy the live app to Netlify, with environment variables and Supabase redirect URLs configured correctly |

Do them in order. You never want to deploy code you have not scanned.

---

## What You Will Walk Away With

- A codebase with no hardcoded secrets, protected API routes, safe error handling and security headers in place.
- Your code pushed to your GitHub fork.
- A live, publicly accessible app at `https://your-app-name.netlify.app`.
- Automatic redeployment on every future `git push` to `main`.

---

Start with [Lab 5.1.3 A: Security Foundation →](./01-security-foundation-lesson/README.md)
