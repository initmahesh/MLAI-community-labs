# Certification Colab Labs

Five hands-on labs for the Claude certification track. Click a badge to open a lab in Colab and run the cells from top to bottom. Lab 5 is a reading lab: click its link to open it.

| # | Lab | What you'll do | Open |
|---|-----|----------------|---------------|
| 1 | MSO Foundations | Learn how LLMs behave, then call Claude with the Messages API and the Agent SDK on real contracts | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/initmahesh/MLAI-community-labs/blob/main/Cohort-Labs/cohort-11/claude-dev-certification-labs/mso-foundation-colab.ipynb) |
| 2 | Production-Grade Prompting, Agents & Tool Use | Fix the problems that only show up in production: prompts, thinking, tools, streaming, context, agents, memory and batches | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/initmahesh/MLAI-community-labs/blob/main/Cohort-Labs/cohort-11/claude-dev-certification-labs/production-grade-prompting-agents-tool-use-colab.ipynb) |
| 3 | Claude Code, MCP & Integration | Use the Agent SDK to set up permissions, hooks, skills, plugins and an MCP server, and make them safe to share | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/initmahesh/MLAI-community-labs/blob/main/Cohort-Labs/cohort-11/claude-dev-certification-labs/claude-code-mcp-integration-colab.ipynb) |
| 4 | Production Engineering, Evals & Security | Measure and protect a Claude feature built with the Agent SDK: evals and LLM judges, hook-based tracing, retries, model choice, caching, prompt injection, access control and compliance | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/initmahesh/MLAI-community-labs/blob/main/Cohort-Labs/cohort-11/claude-dev-certification-labs/production-engineering-evals-security-colab.ipynb) |
| 5 | Accelerators, IP & Deployment | Package a contract-review accelerator, check it for the Cookbook, test feasibility, compare platforms, pin model versions and set trust boundaries | [Read the lab](accelerators-ip-deployment.md) |

## Before you start

- Have your **Anthropic API key** ready. Each lab asks for it once.
- Lab 1 asks you to upload two contracts (the download links are in the notebook). Lab 2 uses the short AWS contract. Labs 3 and 4 ask you to upload the AWS contract (the download link is in each notebook). Lab 5 is read-only, so there is nothing to upload.
- Do the labs in order. Lab 2 builds on Lab 1, and Lab 3 builds on Lab 2. Lab 4 (evals and security) builds on the ideas from Labs 2 and 3. Lab 5 stands on its own, but it reuses the contract-review idea from the earlier labs.
- Labs 3 and 4 run Claude through the Agent SDK, which Colab installs for you in the first cell.
- In the Colab labs, run the cells from top to bottom. Don't skip ahead.
