[← Lab 5.1.1 Planning & Architecture](../01-planning-and-architecture-lesson/README.md) | [Lab 5.1.3 Security & Deployment →](../03-security-and-deployment-part/README.md)

---

# Lab 5.1.2: Build the Application from Your Specs

![banner](./images/banner.png)

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Before You Start: Why the Database Comes First](#before-you-start-why-the-database-comes-first)
- [Step 1: Create Your Supabase Account](#step-1-create-your-supabase-account)
- [Step 2: Create an Organization](#step-2-create-an-organization)
- [Step 3: Create a New Project](#step-3-create-a-new-project)
- [Step 4: Copy Your Credentials](#step-4-copy-your-credentials)
- [Step 5: Set Up the Frontend](#step-5-set-up-the-frontend)
- [Step 6: Add Your Credentials](#step-6-add-your-credentials)
- [Step 7: Implement the Application](#step-7-implement-the-application)
- [Step 8: Run the Development Server](#step-8-run-the-development-server)
- [Step 9: Load the Schema into Supabase](#step-9-load-the-schema-into-supabase)
- [Step 10: Test the Application Locally](#step-10-test-the-application-locally)
- [What You Learned](#what-you-learned)

---

## Overview

In [Lab 5.1.1](../01-planning-and-architecture-lesson/README.md) you wrote the plan: an architecture document and one spec per feature. Now the team builds from it. Claude will not improvise this time. It follows your specs, file by file.

In this lab you will set up the database, scaffold the frontend, let Claude implement ContractIQ from your specs, and test it in your browser.

**Supabase project → copy credentials → scaffold the frontend → implement from specs → load the schema → test locally**

By the end, you'll have a live Supabase database, a running Next.js app, and the core features of ContractIQ working in your browser.

---

## Prerequisites

✅ **Lab 5.1.1 completed.** Your `dev-os` folder must contain `hld.md` and `lld.md` in `docs/engineering/`, and `docs/specs/` including `supabase-schema.sql`.

✅ **Claude Code Desktop** open on the `dev-os` folder.

✅ **Node.js** installed, to run the app locally.

✅ **A GitHub account** (the quickest way to sign up for Supabase).

✅ **A sample MSA contract to test with.** Download it here and save it somewhere you can find it, like your Desktop:

👉 [Download the sample MSA (PDF)](https://pragyaallc-my.sharepoint.com/:b:/g/personal/anushka_srivastava_legalgraph_ai/cQo8XiznvDUkRZmdvdDTX62MEgUBqAnC_pV6gKv7mN5JcaMnAw)

---

## Before You Start: Why the Database Comes First

Every action in ContractIQ stores something: a user signs up, uploads a contract, gets an analysis, asks a follow-up and comes back a week later. If you build the UI first, you will rewrite components later because they assumed the wrong data shape. So the lab starts with the database: Steps 1–4 create the Supabase project and collect its credentials, and the app is then built against the schema your specs already define (it is loaded into the project in Step 9).

### SQL, NoSQL and relational databases

A **database** is where your app keeps its data permanently. There are two main families:

| | **SQL (relational)** | **NoSQL (non-relational)** |
|---|---|---|
| **How data is stored** | In **tables** with rows and columns, and strict rules about how tables connect. | As flexible **documents**, with no fixed shape. |
| **Best for** | Data where records relate to each other. | Unstructured or changing data, like event streams. |
| **Example** | A user *has many* contracts, and a contract *has many* analyses. | A feed of raw events from a device. |

A **relational database** is a SQL database where tables are linked by IDs. Each contract row stores the ID of the user who owns it, so the database always knows which contracts belong to whom. ContractIQ's data is exactly this kind of linked data, so we use SQL.

### Why Supabase?

Setting up Postgres, authentication, file storage and APIs separately takes weeks. **Supabase** gives you Postgres plus everything else the app needs in one place:

- **Authentication:** sign-up, login and sessions, built in.
- **Row Level Security (RLS):** database rules so each user only sees their own rows.
- **Storage:** a place to keep the PDF files.
- **Auto-generated APIs:** your tables are available to the app as endpoints right away.

The full schema (every table, column and access rule) is already written in the specs from Lab 5.1.1. In this lab you create the project, then load that schema into it.

> **Learn more:** [Supabase documentation →](https://supabase.com/docs)

---

## Step 1: Create Your Supabase Account

1. Go to [supabase.com](https://supabase.com/) and click **Start your project**.

![Supabase homepage](./images/1.png)

2. Sign up with **GitHub** (fastest) or with your email.

![Sign up](./images/2.png)

---

## Step 2: Create an Organization

An organization is the workspace that holds your Supabase projects. When Supabase prompts you:

1. Enter a name (your name or team name works).
2. Select the **Free** plan.
3. Click **Create organization**.

![Create organization](./images/3.png)

---

## Step 3: Create a New Project

1. Inside your organization, click **New project**.
2. Enter a **Project Name**, such as `contractIQ-db`.
3. Set a strong **Database Password** and save it somewhere safe.
4. Choose the **Region** closest to you.
5. Click **Create new project**.

Provisioning takes 1–2 minutes. Wait for it to finish before moving on.

![Create project](./images/4.png)

> ✅ **Checkpoint:** your project dashboard opens with no "setting up" banner.

---

## Step 4: Copy Your Credentials

Your app needs three values from Supabase to talk to the database. Here is where to find each one.

**Project URL.** On your project overview, copy the URL at the top. It looks like `https://xyzxyzxyz.supabase.co`.

![Project URL](./images/5.png)

**API keys.**

1. Click **Project Settings** in the left sidebar, then click **API Keys**.
2. Supabase now shows its new key types first. This app uses the legacy keys, so click **View legacy API keys**.

![View legacy API keys](./images/6.png)

3. Copy the **`anon public`** key (the **anon key**). Then, next to **`service_role`**, click **Reveal** and copy it (the **service role key**).

![Anon and service role keys](./images/7.png)

The two keys differ like this:

- The **anon key** is safe in your frontend. It identifies your project but only reaches rows the user is allowed to see. Think of it as a lobby pass.
- The **service role key** bypasses all access rules and has full access to your database. It must never appear in frontend code or be committed to GitHub.

> Keep these three values handy. You'll need them in Step 6.

---

## Step 5: Set Up the Frontend

The `frontend-setup` skill from your `dev-os` project scaffolds the Next.js app with the design system already built in. In Claude Code, with the `dev-os` folder open, paste:

```
Use @skills/frontend-setup/SKILL.md to set up the frontend foundation for this project.
```

![Frontend setup prompt](./images/8.png)

Claude does not ask any question. It always creates the app in a `contractiq/` folder, installs the dependencies, and checks that the app type-checks, lints and builds before it reports back. This takes a few minutes.

![Claude creates the contractiq folder](./images/9.png)

When the skill finishes, you will have this structure:

```
contractiq/
├── app/
│   ├── (auth)/
│   │   ├── login/
│   │   └── signup/
│   ├── (dashboard)/
│   │   └── dashboard/
│   └── layout.tsx
├── components/
│   ├── ui/
│   └── shared/
├── lib/
│   ├── supabase/
│   └── utils/
├── types/
├── styles/
├── public/
├── middleware.ts
├── .env.local.example
├── next.config.mjs
├── tailwind.config.ts
└── package.json
```

This is the skeleton of the app, with no feature logic yet. It already has the design system wired into Tailwind, the Supabase clients in `lib/supabase/`, and the protected-route middleware. (The config file is `next.config.mjs`, because Next.js 14 does not read `next.config.ts`.)

> ✅ **Checkpoint:** a `contractiq/` folder with the structure above appears in your project.

---

## Step 6: Add Your Credentials

Inside `contractiq`, rename `.env.local.example` to `.env.local`. You can do it yourself or ask Claude:

```
Rename contractiq/.env.local.example to contractiq/.env.local
```

Then open `.env.local` yourself and paste in your real values (never paste secrets into the chat). It should look like this:

```
NEXT_PUBLIC_SUPABASE_URL=https://xyzxyzxyz.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key-here
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key-here
OPENAI_API_KEY=sk-...
MAX_CHAT_HISTORY=100
```

`OPENAI_API_KEY` comes from [platform.openai.com](https://platform.openai.com/api-keys). Use these exact variable names: the code reads them as written.

![Rename .env.local and open it](./images/10.png)

**Why `NEXT_PUBLIC_`?** Next.js keeps environment variables on the server by default. The prefix opts a variable into the browser, which the Supabase URL and anon key need. The service role key has no prefix, so Next.js keeps it server-side.

---

## Step 7: Implement the Application

Claude now has everything it needs: a folder to build into, the HLD and LLD, and a spec for every feature. This is the moment the plan becomes code. Paste:

```
Based on the HLD, the LLD and all of my specs files, start implementing the application.

Before writing any code:
- Read and understand docs/engineering/hld.md and docs/engineering/lld.md.
- Read and understand all feature specifications.
- Identify dependencies between features.
- Create an implementation plan and execution order.

Implementation Rules:
- Follow the architecture defined in the HLD.
- Follow the design system defined in docs/design.md (use /design-system and the Tailwind tokens in contractiq/tailwind.config.ts).
- Work only inside the contractiq/ folder and use the environment variable names from contractiq/.env.local.example.
- Follow all folder structure and naming conventions.
- Use TypeScript throughout the application.
- Create reusable and maintainable components.
- Write production-ready code only.
- Do not leave TODO comments or placeholder implementations.
- Implement proper loading, error, and empty states.
- Implement validation and security requirements defined in the specs.
- Keep code modular and scalable.
- When finished, run `npx tsc --noEmit`, `npm run lint` and `npm run build` inside contractiq/ and fix every error before you report.
```

![Implementation prompt](./images/11.png)

**Why read first, code second?** If Claude writes a component before it understands the full data model, it makes assumptions, and those show up three files later as errors that are hard to trace. Reading the documents first lets it build in the right order, so nothing references a file that doesn't exist yet.

This step takes the longest. If Claude asks clarifying questions, answer them fully, and don't interrupt unless something is clearly wrong.

> ✅ **Checkpoint:** Claude reports that the implementation is complete and that type-check, lint and build all pass.

---

## Step 8: Run the Development Server

Ask Claude Code to start the app and give you the link. Paste this prompt:

```
Run the ContractIQ app locally: go into the contractiq folder, install dependencies if needed, start the development server with npm run dev, and give me the local URL to open in my browser.
```

Claude starts the server and replies with the URL, usually `http://localhost:3000`. Click it or open it in your browser.

![Dev server running](./images/12.png)

> ✅ **Checkpoint:** the ContractIQ home page loads. Sign-up won't work yet because the database is still empty. The next step fixes that.

---

## Step 9: Load the Schema into Supabase

The app code exists, but the database has no tables yet. Your specs already include the schema as a ready-to-run SQL file.

1. In Claude Code, open the Files panel and click `docs/specs/supabase-schema.sql`. Select all (`Cmd+A` / `Ctrl+A`) and copy (`Cmd+C` / `Ctrl+C`).

![Copy the schema file](./images/13.png)

2. In your Supabase project, click **SQL Editor** in the left sidebar and paste the SQL into the editor.
3. Click **Run** (or press `Cmd+Enter` / `Ctrl+Enter`).

![Paste into the SQL Editor](./images/14.png)

If you see an error, the message usually names the failing line. Paste it into Claude Code and it will fix it.

> ✅ **Checkpoint:** click **Table Editor** in the left sidebar. You should see every table from the schema.

![Tables created](./images/15.png)

---

## Step 10: Test the Application Locally

Test the full flow locally before anything goes to production. Mistakes here affect no real users and no live data. You will sign up, upload a contract and watch ContractIQ analyse it.

**Test contract:** use the sample MSA from the prerequisites. [Download the sample MSA (PDF)](https://pragyaallc-my.sharepoint.com/:b:/g/personal/anushka_srivastava_legalgraph_ai/cQo8XiznvDUkRZmdvdDTX62MEgUBqAnC_pV6gKv7mN5JcaMnAw) if you haven't yet.

1. **Home page.** Open `http://localhost:3000`. The ContractIQ landing page should load with no blank screen and no console errors.

![Home page](./images/16.png)

2. **Sign up.** Click **Get started free**, then create a test account with your email and a password of at least 8 characters.

![Create your account](./images/17.png)

> 💡 **Sign-up tip:** Supabase asks new users to confirm their email by default. For local testing, open your Supabase project, go to **Authentication > Providers > Email** and turn **Confirm email** off, so a new account can log in immediately.

Then open **Authentication > Users** in Supabase and confirm your new user is listed.

3. **Dashboard.** After signing in, you land on the dashboard. It is empty because you haven't reviewed a contract yet.

![Dashboard](./images/18.png)

4. **Upload the sample MSA.** Click **Review a contract**, select **MSA** as the contract type, and drag in the sample MSA you downloaded (or click **browse**). ContractIQ accepts text PDFs only, up to 10 MB and 20 pages. Click **Upload and continue**.

![Review a contract](./images/19.png)

ContractIQ then lists the standard MSA terms it will look for, and you can add up to 5 of your own, such as "Auto-renewal". Click **Process contract**.

![Ready to analyse](./images/20.png)

5. **Analysis.** ContractIQ reads the document, analyses it with AI and compiles the results. This usually takes under 30 seconds. When it finishes, you see each key term with its page number, the exact sentence it came from, and a confidence score.

![Analysing your contract](./images/21.png)

6. **Database writes.** In Supabase **Table Editor**, open the `contracts` and `key_terms` tables and confirm the data from your upload was saved.

> ✅ **Checkpoint:** you signed up, uploaded the sample MSA, saw the extracted key terms, and found the rows in Supabase.

If something fails, open the browser console (`F12`) and read the error. Most problems at this stage are a missing environment variable or a column name mismatch between the schema and the code. Paste the error and the file path into Claude Code and it will fix it.

---

## What You Learned

- How to set up a Supabase project and find its URL and API keys.
- How to scaffold a Next.js app from a skill, with the design system built in.
- How to have Claude implement a whole app by reading your specs first.
- How to load a database schema from a SQL file and test the full flow locally.

The build is no longer a document, it's a running product. In the next lab you secure it and deploy it.

[Next: Lab 5.1.3, Security & Deployment →](../03-security-and-deployment-part/README.md)
