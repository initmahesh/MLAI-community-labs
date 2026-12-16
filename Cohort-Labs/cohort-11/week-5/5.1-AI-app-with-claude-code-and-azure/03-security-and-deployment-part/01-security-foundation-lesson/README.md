[← Lab 5.1.3 Overview](../README.md) | [Lab 5.1.3 B: Deployment →](../02-deployment-lesson/README.md)

---

# Lab 5.1.3 A: Security Foundation

![banner](./images/banner.png)

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Why Security Breaks Happen](#why-security-breaks-happen)
- [What the Skill Does](#what-the-skill-does)
- [What the Skill Changes](#what-the-skill-changes)
- [How Real Engineering Teams Think About Security](#how-real-engineering-teams-think-about-security)
- [What You Learned](#what-you-learned)
- [Troubleshooting: Let Claude Fix It](#troubleshooting-let-claude-fix-it)

---

## Overview

Your app works, and that makes it easy to forget one thing: a security gap is invisible in the browser. Everything looks fine. It just isn't.

In this lab you run the `security-foundation` skill from your `dev-os` project. It scans the whole codebase for the vulnerabilities AI-built apps almost always have, fixes them in one pass and gives you a list of anything it could not fix on its own.

**Understand the risks → run the skill → review the changes → verify**

By the end, you'll have a codebase with no hardcoded secrets, protected API routes, safe error handling and browser security headers, and you will have proved each of those yourself.

---

## Prerequisites

✅ **Lab 5.1.2 completed.** ContractIQ runs at `http://localhost:3000` with Supabase connected.

✅ **Claude Code Desktop** open on your `dev-os` folder. The `skills/security-foundation/SKILL.md` file must be in it.

---

## Why Security Breaks Happen

Claude builds what you ask for. Ask for a chat API route and you get a working one, but not one with authentication, scrubbed error messages or browser security headers, because those weren't in the prompt. A missing feature is obvious on screen. A missing security control is not: the app looks fine and is still exposed.

The gaps are also predictable. The same eight show up in almost every AI-built app:

| # | Vulnerability | Risk |
|---|---|---|
| 1 | **Hardcoded secrets** in source files | One push to a public repo exposes every key |
| 2 | **Secrets in `console.log`** output | Server logs become a credentials dump |
| 3 | **Secrets behind `NEXT_PUBLIC_`** | The key ships to every browser and is readable in the page source |
| 4 | **API routes without auth checks** | Anyone on the internet can call your backend directly |
| 5 | **Stack traces in error responses** | Attackers learn your file paths, library versions and database structure |
| 6 | **Missing security headers** | Opens the door to clickjacking, MIME sniffing and reflected XSS |
| 7 | **Unsafe `eval` / `innerHTML`** | A user can run JavaScript in other users' browsers |
| 8 | **`.env.local` not in `.gitignore`** | One `git add .` commits every secret in the project |

These are common in production AI apps, and none of them is visible from the browser. That is why you scan for them instead of waiting to notice.

---

## What the Skill Does

The `security-foundation` skill runs one check for each vulnerability above and fixes what it finds along the way:

- **Secrets (checks 1–3):** Keys are read from environment variables and listed in `.env.local.example`. Logs that print sensitive data are removed, and secret keys no longer use the `NEXT_PUBLIC_` prefix.
- **API routes and errors (checks 4–5):** Every unprotected API route now requires a signed-in user through `requireAuth()`. Users see a generic "Internal server error" message, and the full error details stay in the server log.
- **Browser protection (checks 6–7):** Security headers are added to `next.config.mjs`. Unsafe `eval()` calls are removed, and any HTML rendered from user content is sanitized with `DOMPurify`.
- **Repository safety (check 8):** Environment files are added to `.gitignore` so they are never committed.

When it finishes, the skill shows a summary of each check and the files it changed, along with a **Manual Actions Required** list for anything that needs your decision.

---

## Step 1: Run the Security Skill

Paste this prompt into Claude Code:

```
Use @skills/security-foundation/SKILL.md to scan the codebase and fix all security issues.
```

Press **Enter** and let the skill run completely.

When it finishes, Claude reports what it found. **Part A** is the scan result for all eight checks, marked **Clean** (nothing to fix) or **Fixed**. **Part B** lists the new security controls it added. Your results will differ slightly from the screenshot, since they depend on what your code contained.

![Security scan summary: Part A, what the scan found](./images/1.png)

> **Note:** The skill applies fixes automatically. Review each diff before approving. Pay close attention to any items listed under **Manual Actions Required** at the end. These are issues the skill found but could not fix without your input.

> ✅ **Checkpoint:** the skill finishes with a summary table showing the status of all eight checks.

> **Learn more:** [Skills guide →](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf)

---

## What the Skill Changes

The skill patches existing files and adds the security services under `contractiq/lib/security/` (auth guard, rate limiter, prompt-injection guard, token limits, chat and upload checks). It also writes `docs/security/security-plan.md` and `contractiq/supabase/rls-policies.sql`. The files most commonly changed are:

```
next.config.mjs        ← security headers added; poweredByHeader set to false
.gitignore             ← .env.local and .env*.local entries added
app/api/**/route.ts    ← auth checks inserted at the top of unprotected handlers
.env.local.example     ← any newly referenced env vars documented
lib/security/*         ← new security services
```

Individual source files are updated wherever hardcoded secrets, unsafe console logs or dangerous HTML patterns are found.

---

## Step 2: Verify the Fixes

Don't take the skill's word for it. First, get the app running. Paste this prompt into Claude Code:

```
Check whether the ContractIQ development server is already running. If it is, give me its local URL. If it is not, go into the contractiq folder, install dependencies if needed, start it with npm run dev, and give me the local URL to open in my browser.
```

Claude reuses the server if it is already running, or starts a new one, and replies with the URL, usually `http://localhost:3000`.

Walk through this verification sequence:

| Test | How to check | Expected result |
|---|---|---|
| Security headers present | DevTools → Network → any request → Response Headers | `X-Frame-Options`, `X-Content-Type-Options`, `X-XSS-Protection` visible |
| Unauthorized API call | In a new terminal, call any `/api/...` route without being logged in, for example `curl -i http://localhost:3000/api/contracts` | `401 Unauthorized` response |
| No secrets in page source | View page source and search for your API key value | Key is not present anywhere in the source |
| `.gitignore` covers env files | Run `git status`. `.env.local` should not appear as untracked | File is ignored |

If any test fails, paste the description into Claude Code and it will diagnose and fix the specific issue.

> ✅ **Checkpoint:** all four tests pass and the app still works end to end. Log in and open a contract to confirm the auth checks did not break the normal flow.

> **Learn more:** [Claude Code →](https://docs.anthropic.com/en/docs/claude-code)

---

## How Real Engineering Teams Think About Security

Security is a property of the whole system, not a feature added at the end. Strong teams treat a security scan like a compiler check: code that hasn't been scanned doesn't ship. The `security-foundation` skill gives you that gate in one prompt, running the same checks a security engineer would run in a code review. Remember one rule above all: `NEXT_PUBLIC_` means "ship to every browser", so server-side secrets must never carry it.

---

## What You Learned

| Topic | What you learned | Learn more |
|---|---|---|
| **Why gaps appear** | AI-built apps share the same eight predictable vulnerabilities, and none of them is visible in the browser. | [Claude Code →](https://docs.anthropic.com/en/docs/claude-code) |
| **Skills for security scanning** | One prompt runs the `security-foundation` skill, which scans the codebase, applies the fixes and reports anything that needs your input. | [Skills guide →](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf) |
| **Verifying the fixes** | You confirmed the security headers, a `401` on unauthenticated API calls, no secrets in the page source and a clean `.gitignore`. | [Claude Code →](https://docs.anthropic.com/en/docs/claude-code) |
| **The `NEXT_PUBLIC_` rule** | Anything that must stay on the server, such as API keys and service role credentials, never carries that prefix. | [Next.js env docs →](https://nextjs.org/docs/app/guides/environment-variables) |
| **Iterative debugging** | When a fix breaks something, paste the failure into Claude Code and it diagnoses and repairs it. | [Claude Code →](https://docs.anthropic.com/en/docs/claude-code) |

Your app now has no hardcoded secrets, protected API routes, safe error handling, browser security headers and a `.gitignore` that keeps environment files out of version control. It is secure but still only on your machine. In the next lab you deploy it to a live URL.

---

## Troubleshooting: Let Claude Fix It

If a security fix breaks something or a check didn't apply correctly, paste the issue into Claude Code.

---

**Security headers are not appearing in responses**

```
The security headers (X-Frame-Options, X-Content-Type-Options, etc.) are not
appearing in response headers. Check the headers() export in contractiq/next.config.mjs and
confirm the config is structured correctly. Fix whatever is preventing the headers
from being applied.
```

---

**An API route is still accessible without authentication**

```
The route [paste the route path] is returning a 200 response when called without
an auth token. The security-foundation skill should have added a requireAuth() check at the
top of the handler. Find out why the check is missing or not running and add it
correctly.
```

---

**A valid feature broke after the auth check was added**

```
After the security-foundation skill added an auth check to [route path], this feature
stopped working: [describe the feature]. The error is: [paste the error]. The auth
check should not block this flow. Diagnose why it is and fix it without removing
the check.
```

---

**`.env.local` is still showing as untracked in git**

```
Running git status shows .env.local as an untracked file even after the security-foundation
skill ran. Check contractiq/.gitignore and add the correct entries so all env files are ignored.
```

---

**The skill reported a Manual Action Required item you're not sure how to handle**

```
The security-foundation skill flagged this as a manual action required: [paste the item].
Explain what the issue is, why it could not be auto-fixed, and give me the exact
steps or code changes needed to resolve it.
```

---

[Next: Lab 5.1.3 B: Deployment →](../02-deployment-lesson/README.md)
