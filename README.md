# 🍳 Lili’s Kitchen

Lili’s Kitchen is an automated open-source discovery and collection project powered by Grok Bot.

> **Grok Bot discovers open-source projects. Lili’s Kitchen organizes them.**

The idea behind Lili’s Kitchen is simple: there are thousands of amazing open-source projects on GitHub, but finding the genuinely useful ones can take a lot of time. This project aims to make that process easier by discovering interesting repositories, organizing them into categories, and keeping them all in one place.

Grok Bot automatically searches for promising open-source projects and discovers new tools worth exploring. Lili’s Kitchen acts as the library, organizing these discoveries into a structured vault so they are easier to browse, revisit, and use.

The collection covers a wide range of areas, including AI agents, agent skills, local AI models, coding assistants, MCP servers, developer tools, automation, databases, cybersecurity, web development, self-hosted applications, and much more.

The vault currently contains hundreds of repositories, from established open-source projects to newer tools that may be worth keeping an eye on. The goal is not simply to collect as many links as possible, but to make useful projects easier to discover and keep the collection organized as it grows.

## 🎯 The Purpose

- **Discover:** Find interesting and useful open-source projects across GitHub.
- **Organize:** Group repositories into clear categories so they are easy to explore.
- **Collect:** Keep useful projects in one central place instead of losing track of them.
- **Update:** Automate daily discoveries and synchronize them with the existing collection.
- **Explore:** Help developers, builders, and AI enthusiasts find tools and ideas for their next project.

Lili’s Kitchen is an ongoing project that grows with every discovery. Whether you're looking for an AI tool, a coding assistant, a self-hosted application, or an interesting project to experiment with, the goal is to give you a useful starting point.

Discover open source. Stay curious. Build something awesome. 🚀

## 🧑‍🍳 Lili’s Kitchen Agent Skill

The vault is also published as a machine-readable catalog ([`catalog/catalog.json`](catalog/catalog.json), plus a small [`catalog/index.json`](catalog/index.json) and per-category files in [`catalog/categories/`](catalog/categories/)) together with an installable [Agent Skill](https://agentskills.io) at [`skills/lilis-kitchen/`](skills/lilis-kitchen/SKILL.md). An agent that needs a tool, library, framework, MCP server or skill can search the collection and get back linked recommendations with description, language and stars.

**Install (Claude Code, or any agent that reads Agent Skills folders):**

```bash
git clone https://github.com/Aceop-001/lilis-kitchen.git
mkdir -p ~/.claude/skills
cp -r lilis-kitchen/skills/lilis-kitchen ~/.claude/skills/   # personal; or .claude/skills/ inside a project
```

**Use it:** ask your agent things like “Find a browser automation tool for my coding agent”, “Is there an MCP server for GitHub?”, or “Which open-source AI agent framework should I use?”. The agent loads the skill and runs its search script. You can also run it directly (Python 3, no dependencies):

```bash
python3 ~/.claude/skills/lilis-kitchen/scripts/search.py "ai agent framework" --limit 3
```

```text
Lili's Kitchen catalog search: 'ai agent framework' (metadata refreshed 2026-10-22T15:03:39+05:30)
Matches span categories: 🤖 AI agents and agent frameworks (2); 📖 RAG, vector search, and knowledge management (1)

1. mastra-ai/mastra  (score 18.3)
   https://github.com/mastra-ai/mastra
   Mastra is the modern TypeScript framework for AI-powered applications and agents.
   Stars: 29,000 · Language: TypeScript · Category: 🤖 AI agents and agent frameworks
...
```

(Abridged: results 2 and 3 follow in the same format. Scores, star counts and the refresh time change as the catalog is updated.)

**How it stays current:** the catalog is regenerated from the vault by the same daily publishing run that refreshes this README, after the vault sync succeeds, and is committed only when it changes.

**Limitations:** the skill needs shell access with `python3` or a web-fetch tool (it cannot reach the internet on its own); search is keyword-based; results cover only this curated collection; star counts are a daily snapshot, rounded like the README (e.g. 28,997 is stored as 29,000). The skill only recommends projects and never installs them. There is no hosted API or MCP server yet.

## 📚 The Vault

**488 unique repositories** across **18 categories**.

**Last metadata refresh:** 2026-12-03 05:33 IST

**Main project areas:** 🤖 AI agents and agent frameworks · 🧩 Agent skills, reusable instructions, and tool integrations · 🧠 LLM inference, local AI, and model serving · 📖 RAG, vector search, and knowledge management · 💻 AI coding assistants and developer productivity · ⚡ Automation, workflows, and scripting · 🔌 APIs, MCP servers, and integrations · 💾 Databases, storage, backups, and synchronization · 🔐 Security, privacy, and reverse engineering · 🧰 Programming languages, compilers, and developer tooling · 🌐 Web development and application frameworks · 🏠 Self-hosted applications and infrastructure · 🔍 Observability, testing, and debugging · 📊 Data engineering and analytics · 🎓 Research tools, documentation, and learning resources · 🐚 Useful command-line tools and small utilities · 🗽 Digital independence and long-term personal infrastructure · 📁 Security, privacy, and reverse engineering

Star counts and primary languages come from GitHub at refresh time. Descriptions come from GitHub; entries marked *(vault note)* use the vault’s own summary because GitHub has none.

### 🗂️ Table of Contents

1. [🤖 AI agents and agent frameworks](#-ai-agents-and-agent-frameworks) (38)
2. [🧩 Agent skills, reusable instructions, and tool integrations](#-agent-skills-reusable-instructions-and-tool-integrations) (17)
3. [🧠 LLM inference, local AI, and model serving](#-llm-inference-local-ai-and-model-serving) (33)
4. [📖 RAG, vector search, and knowledge management](#-rag-vector-search-and-knowledge-management) (19)
5. [💻 AI coding assistants and developer productivity](#-ai-coding-assistants-and-developer-productivity) (24)
6. [⚡ Automation, workflows, and scripting](#-automation-workflows-and-scripting) (14)
7. [🔌 APIs, MCP servers, and integrations](#-apis-mcp-servers-and-integrations) (17)
8. [💾 Databases, storage, backups, and synchronization](#-databases-storage-backups-and-synchronization) (21)
9. [🔐 Security, privacy, and reverse engineering](#-security-privacy-and-reverse-engineering) (55)
10. [🧰 Programming languages, compilers, and developer tooling](#-programming-languages-compilers-and-developer-tooling) (41)
11. [🌐 Web development and application frameworks](#-web-development-and-application-frameworks) (27)
12. [🏠 Self-hosted applications and infrastructure](#-self-hosted-applications-and-infrastructure) (35)
13. [🔍 Observability, testing, and debugging](#-observability-testing-and-debugging) (23)
14. [📊 Data engineering and analytics](#-data-engineering-and-analytics) (20)
15. [🎓 Research tools, documentation, and learning resources](#-research-tools-documentation-and-learning-resources) (29)
16. [🐚 Useful command-line tools and small utilities](#-useful-command-line-tools-and-small-utilities) (48)
17. [🗽 Digital independence and long-term personal infrastructure](#-digital-independence-and-long-term-personal-infrastructure) (26)
18. [📁 Security, privacy, and reverse engineering](#-security-privacy-and-reverse-engineering) (1)

---

## 🤖 AI agents and agent frameworks

Frameworks and toolkits for building autonomous AI agents and multi-agent workflows.

### 1. [agno-agi/agno](https://github.com/agno-agi/agno)

The self-managing agent platform

⭐ Stars: 43.4k  
💻 Language: Python  
🔗 [github.com/agno-agi/agno](https://github.com/agno-agi/agno)

### 2. [browser-use/browser-use](https://github.com/browser-use/browser-use)

Browser Use: open source browser agent infrastructure

⭐ Stars: 122.6k  
💻 Language: Python  
🔗 [github.com/browser-use/browser-use](https://github.com/browser-use/browser-use)

### 3. [codegeek04/agent-desktop-fleet](https://github.com/codegeek04/agent-desktop-fleet)

Run many lightweight sandboxed Linux desktops for AI agents on your own computer: microVMs, MCP tools and a live console

⭐ Stars: 253  
💻 Language: Go  
🔗 [github.com/codegeek04/agent-desktop-fleet](https://github.com/codegeek04/agent-desktop-fleet)

### 4. [crewaiinc/crewai](https://github.com/crewaiinc/crewai)

Framework for orchestrating role-playing, autonomous AI agents. By fostering collaborative intelligence, CrewAI empowers agents to work t…

⭐ Stars: 61.4k  
💻 Language: Python  
🔗 [github.com/crewaiinc/crewai](https://github.com/crewaiinc/crewai)

### 5. [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype)

Towards a More Autonomous Agent System

⭐ Stars: 25k  
💻 Language: TypeScript  
🔗 [github.com/deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype)

### 6. [developing-gamer/agent-sim](https://github.com/developing-gamer/agent-sim)

iOS simulators for AI agents, on Linux VMs (No GPU).

⭐ Stars: 682  
💻 Language: Rust  
🔗 [github.com/developing-gamer/agent-sim](https://github.com/developing-gamer/agent-sim)

### 7. [diggerhq/opencomputer](https://github.com/diggerhq/opencomputer)

An open-source, faster Devin alternative

⭐ Stars: 2k  
💻 Language: TypeScript  
🔗 [github.com/diggerhq/opencomputer](https://github.com/diggerhq/opencomputer)

### 8. [diygod/pinky](https://github.com/diygod/pinky)

Let AI use your iPhone or Android phone, with you in the loop: any MCP agent from macOS, Windows or Linux, or Pinky itself, right on the…

⭐ Stars: 3k  
💻 Language: Go  
🔗 [github.com/diygod/pinky](https://github.com/diygod/pinky)

### 9. [google/adk-python](https://github.com/google/adk-python)

An open-source, code-first Python toolkit for building, evaluating, and deploying sophisticated AI agents with flexibility and control.

⭐ Stars: 22.5k  
💻 Language: Python  
🔗 [github.com/google/adk-python](https://github.com/google/adk-python)

### 10. [govijr/terminal-mac](https://github.com/govijr/terminal-mac)

Entire MacOS running in your terminal.

⭐ Stars: 3k  
💻 Language: Swift  
🔗 [github.com/govijr/terminal-mac](https://github.com/govijr/terminal-mac)

### 11. [heming9/agenterm](https://github.com/heming9/agenterm)

Let agents control any remote computer, anytime, anywhere. Self-hosted AI agent remote assistance via MCP and terminal.

⭐ Stars: 107  
💻 Language: Go  
🔗 [github.com/heming9/agenterm](https://github.com/heming9/agenterm)

### 12. [huggingface/smolagents](https://github.com/huggingface/smolagents)

🤗 smolagents: a barebones library for agents that think in code.

⭐ Stars: 30.6k  
💻 Language: Python  
🔗 [github.com/huggingface/smolagents](https://github.com/huggingface/smolagents)

### 13. [jackwener/dsh-android](https://github.com/jackwener/dsh-android)

免 ROOT 免 Termux，一个 APK 在安卓手机上跑 DeepSeek Harness。引擎内嵌 App 进程 · 读屏操作 App · 改系统设置 · 定时/条件自动化 · 可选 Shizuku

⭐ Stars: 1.1k  
💻 Language: Kotlin  
🔗 [github.com/jackwener/dsh-android](https://github.com/jackwener/dsh-android)

### 14. [JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)

Open, agent- and model-agnostic artifacts, all saved locally as plain files — edit, comment on, and export slides, UI designs, design sys…

⭐ Stars: 901  
💻 Language: TypeScript  
🔗 [github.com/JimLiu/open-artifact](https://github.com/JimLiu/open-artifact)

### 15. [josssphzhou/poki](https://github.com/josssphzhou/poki)

Poki uses your iPhone like you do. An open-source agent app that runs on your iPhone, reads the screen, and taps, types and swipes in rea…

⭐ Stars: 2.4k  
💻 Language: Swift  
🔗 [github.com/josssphzhou/poki](https://github.com/josssphzhou/poki)

### 16. [kkkkhazix/agent-autoloop](https://github.com/kkkkhazix/agent-autoloop)

让你的命令行 Agent 在后台自己接活、自己跟进到底；平时不烦你，遇到拿不准的事才发卡片找你拍板。

⭐ Stars: 7k  
💻 Language: TypeScript  
🔗 [github.com/kkkkhazix/agent-autoloop](https://github.com/kkkkhazix/agent-autoloop)

### 17. [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)

Build resilient agents.

⭐ Stars: 45.7k  
💻 Language: Python  
🔗 [github.com/langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)

### 18. [letta-ai/letta](https://github.com/letta-ai/letta)

Platform for stateful agents: AI with advanced memory that can learn and self-improve over time.

⭐ Stars: 25.6k  
💻 Language: Unknown  
🔗 [github.com/letta-ai/letta](https://github.com/letta-ai/letta)

### 19. [lumineresearch/lumine2](https://github.com/lumineresearch/lumine2)

Open-source generalist game agent claimed to complete full-length AAA games in real time, with model weights, dataset and technical report. *(vault note)*

⭐ Stars: 326  
💻 Language: Python  
🔗 [github.com/lumineresearch/lumine2](https://github.com/lumineresearch/lumine2)

### 20. [mastra-ai/mastra](https://github.com/mastra-ai/mastra)

Mastra is the modern TypeScript framework for AI-powered applications and agents.

⭐ Stars: 30k  
💻 Language: TypeScript  
🔗 [github.com/mastra-ai/mastra](https://github.com/mastra-ai/mastra)

### 21. [mem0ai/mem0](https://github.com/mem0ai/mem0)

The Memory Layer for AI Agents - Drop-in memory infrastructure for AI agents and apps. Context that persists. Built for production.

⭐ Stars: 70k  
💻 Language: Python  
🔗 [github.com/mem0ai/mem0](https://github.com/mem0ai/mem0)

### 22. [microsoft/autogen](https://github.com/microsoft/autogen)

A programming framework for agentic AI *(archived)*

⭐ Stars: 62k  
💻 Language: Python  
🔗 [github.com/microsoft/autogen](https://github.com/microsoft/autogen)

### 23. [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel)

Integrate cutting-edge LLM technology quickly and easily into your apps

⭐ Stars: 28.8k  
💻 Language: C#  
🔗 [github.com/microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel)

### 24. [omnara-ai/omnara](https://github.com/omnara-ai/omnara)

The open-source managed agent platform. A self-hostable alternative to Claude Managed Agents and OpenAI's Agents API.

⭐ Stars: 3.5k  
💻 Language: Go  
🔗 [github.com/omnara-ai/omnara](https://github.com/omnara-ai/omnara)

### 25. [openai/openai-agents-python](https://github.com/openai/openai-agents-python)

A lightweight, powerful framework for multi-agent workflows

⭐ Stars: 31k  
💻 Language: Python  
🔗 [github.com/openai/openai-agents-python](https://github.com/openai/openai-agents-python)

### 26. [openhands/openhands](https://github.com/openhands/openhands)

🙌 OpenHands: AI-Driven Development

⭐ Stars: 94.8k  
💻 Language: TypeScript  
🔗 [github.com/openhands/openhands](https://github.com/openhands/openhands)

### 27. [openmathmodel/open-math-harness](https://github.com/openmathmodel/open-math-harness)

The harness of Open Math OS, infrastructure for Math 2.0. Built for everyday math research.

⭐ Stars: 251  
💻 Language: Rust  
🔗 [github.com/openmathmodel/open-math-harness](https://github.com/openmathmodel/open-math-harness)

### 28. [parcha-ai/agentrun](https://github.com/parcha-ai/agentrun)

AgentRun is an open-source agent operating system that supercharges your agents. It adds self-improvement, durable execution and a contro…

⭐ Stars: 1.3k  
💻 Language: JavaScript  
🔗 [github.com/parcha-ai/agentrun](https://github.com/parcha-ai/agentrun)

### 29. [paul-nameless/agweb](https://github.com/paul-nameless/agweb)

A browser built for agents - no focus stealing, a tiny footprint, all tabs in one view.

⭐ Stars: 304  
💻 Language: Swift  
🔗 [github.com/paul-nameless/agweb](https://github.com/paul-nameless/agweb)

### 30. [pollen-robotics/microduck](https://github.com/pollen-robotics/microduck)

A Tiny biped duck robot 🦆

⭐ Stars: 14.2k  
💻 Language: Rust  
🔗 [github.com/pollen-robotics/microduck](https://github.com/pollen-robotics/microduck)

### 31. [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai)

How Python does AI. Agents, realtime voice, image generation, embeddings. Every model, every interface, typed end to end.

⭐ Stars: 21.5k  
💻 Language: Python  
🔗 [github.com/pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai)

### 32. [rerun-build/rerun](https://github.com/rerun-build/rerun)

AI coworkers that run your work. Self-hostable, AGPL-3.0.

⭐ Stars: 1.2k  
💻 Language: TypeScript  
🔗 [github.com/rerun-build/rerun](https://github.com/rerun-build/rerun)

### 33. [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy)

DSPy: The framework for programming—not prompting—language models

⭐ Stars: 39.4k  
💻 Language: Python  
🔗 [github.com/stanfordnlp/dspy](https://github.com/stanfordnlp/dspy)

### 34. [swe-agent/swe-agent](https://github.com/swe-agent/swe-agent)

SWE-agent takes a GitHub issue and tries to automatically fix it, using your LM of choice. It can also be employed for offensive cybersec…

⭐ Stars: 20.9k  
💻 Language: Python  
🔗 [github.com/swe-agent/swe-agent](https://github.com/swe-agent/swe-agent)

### 35. [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop)

Computer use CLI for AI agents

⭐ Stars: 27.8k  
💻 Language: Rust  
🔗 [github.com/vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop)

### 36. [wangzan101/mika](https://github.com/wangzan101/mika)

An on-device AI agent for Android that operates apps and the web to get things done for you.

⭐ Stars: 10.7k  
💻 Language: Kotlin  
🔗 [github.com/wangzan101/mika](https://github.com/wangzan101/mika)

### 37. [withcoral/coral](https://github.com/withcoral/coral)

Execution rails for agents. Equip your AI to work with sensitive enterprise systems. Give agents precise permissions and custom tools tha…

⭐ Stars: 5k  
💻 Language: Rust  
🔗 [github.com/withcoral/coral](https://github.com/withcoral/coral)

### 38. [xingjian-bai/opal](https://github.com/xingjian-bai/opal)

OPAL: a reactive optimizer. A coding agent rewrites the optimizer while your model trains.

⭐ Stars: 489  
💻 Language: Python  
🔗 [github.com/xingjian-bai/opal](https://github.com/xingjian-bai/opal)


---

## 🧩 Agent skills, reusable instructions, and tool integrations

Reusable agent skills, instruction sets, and tool integrations that extend what agents can do.

### 1. [agentsmd/agents.md](https://github.com/agentsmd/agents.md)

AGENTS.md — a simple, open format for guiding coding agents

⭐ Stars: 25.8k  
💻 Language: TypeScript  
🔗 [github.com/agentsmd/agents.md](https://github.com/agentsmd/agents.md)

### 2. [anthropics/claude-code](https://github.com/anthropics/claude-code)

Claude Code is an agentic coding tool that lives in your terminal, understands your codebase, and helps you code faster by executing rout…

⭐ Stars: 157.9k  
💻 Language: TypeScript  
🔗 [github.com/anthropics/claude-code](https://github.com/anthropics/claude-code)

### 3. [anthropics/skills](https://github.com/anthropics/skills)

Public repository for Agent Skills

⭐ Stars: 203.6k  
💻 Language: Python  
🔗 [github.com/anthropics/skills](https://github.com/anthropics/skills)

### 4. [caru-ini/stack-diagram](https://github.com/caru-ini/stack-diagram)

Agent skill: describe your stack in a sentence, get an architecture diagram with official logos

⭐ Stars: 3.1k  
💻 Language: TypeScript  
🔗 [github.com/caru-ini/stack-diagram](https://github.com/caru-ini/stack-diagram)

### 5. [composiohq/awesome-claude-skills](https://github.com/composiohq/awesome-claude-skills)

A curated list of awesome Claude Skills, resources, and tools for customizing Claude AI workflows

⭐ Stars: 80.9k  
💻 Language: Python  
🔗 [github.com/composiohq/awesome-claude-skills](https://github.com/composiohq/awesome-claude-skills)

### 6. [gokayfem/image-to-sculpt](https://github.com/gokayfem/image-to-sculpt)

Turn one image of anything into a 3D sculpt measured against that image: registered views, map-fitting passes, Blender replay and timelap…

⭐ Stars: 474  
💻 Language: Python  
🔗 [github.com/gokayfem/image-to-sculpt](https://github.com/gokayfem/image-to-sculpt)

### 7. [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)

An open-source AI agent that brings the power of Gemini directly into your terminal.

⭐ Stars: 109.5k  
💻 Language: TypeScript  
🔗 [github.com/google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)

### 8. [googlechrome/modern-web-guidance](https://github.com/googlechrome/modern-web-guidance)

Keep your coding agent up to date with the latest web best practices

⭐ Stars: 28.7k  
💻 Language: Unknown  
🔗 [github.com/googlechrome/modern-web-guidance](https://github.com/googlechrome/modern-web-guidance)

### 9. [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)

A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code, the undisputed champion of coding compan…

⭐ Stars: 59.3k  
💻 Language: Python  
🔗 [github.com/hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)

### 10. [obra/superpowers](https://github.com/obra/superpowers)

An agentic skills framework & software development methodology that works.

⭐ Stars: 331.4k  
💻 Language: Shell  
🔗 [github.com/obra/superpowers](https://github.com/obra/superpowers)

### 11. [openai/codex](https://github.com/openai/codex)

Lightweight coding agent that runs in your terminal

⭐ Stars: 137.1k  
💻 Language: Rust  
🔗 [github.com/openai/codex](https://github.com/openai/codex)

### 12. [patrickjs/awesome-cursorrules](https://github.com/patrickjs/awesome-cursorrules)

📄 Configuration files that enhance Cursor AI editor experience with custom rules and behaviors

⭐ Stars: 41.2k  
💻 Language: JavaScript  
🔗 [github.com/patrickjs/awesome-cursorrules](https://github.com/patrickjs/awesome-cursorrules)

### 13. [sybil-solutions/inference-optimisation-skill](https://github.com/sybil-solutions/inference-optimisation-skill)

Agent skill for hill-climbing local LLM serving speed (decode, speculative decoding, prefill, KV, startup, TTFT) on any hardware and quan…

⭐ Stars: 3.1k  
💻 Language: Python  
🔗 [github.com/sybil-solutions/inference-optimisation-skill](https://github.com/sybil-solutions/inference-optimisation-skill)

### 14. [sybil-solutions/skill-distill](https://github.com/sybil-solutions/skill-distill)

Distill a good Claude Code / Codex session into a skill an open-weight model can follow to reproduce the task

⭐ Stars: 1.1k  
💻 Language: Python  
🔗 [github.com/sybil-solutions/skill-distill](https://github.com/sybil-solutions/skill-distill)

### 15. [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills)

A curated list of awesome Claude Skills, resources, and tools for customizing Claude AI workflows — particularly Claude Code

⭐ Stars: 16k  
💻 Language: Unknown  
🔗 [github.com/travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills)

### 16. [voltagent/awesome-claude-code-subagents](https://github.com/voltagent/awesome-claude-code-subagents)

A collection of 100+ specialized Claude Code subagents covering a wide range of development use cases

⭐ Stars: 26.9k  
💻 Language: Shell  
🔗 [github.com/voltagent/awesome-claude-code-subagents](https://github.com/voltagent/awesome-claude-code-subagents)

### 17. [wshobson/agents](https://github.com/wshobson/agents)

Plugins, agents, skills, and commands for Claude Code, Codex CLI, Cursor, OpenCode, Antigravity CLI, GitHub Copilot, and Pi, written once…

⭐ Stars: 43.2k  
💻 Language: Python  
🔗 [github.com/wshobson/agents](https://github.com/wshobson/agents)


---

## 🧠 LLM inference, local AI, and model serving

Tools for running, serving, and optimizing AI models locally or on your own infrastructure.

### 1. [adventists-ai/sophon-realtime](https://github.com/adventists-ai/sophon-realtime)

Open full-duplex voice models that hear your tone and speak with one. One GPU with vLLM-Omni, or fully offline on a Mac with MLX. Zero-sh…

⭐ Stars: 690  
💻 Language: Python  
🔗 [github.com/adventists-ai/sophon-realtime](https://github.com/adventists-ai/sophon-realtime)

### 2. [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)

Qwen3-0.6B inference (12 KB), bare-metal bootable OS (22 KB), and from-scratch Mini-GPT trainer with live Braille TUI (32 KB) in 100% pur…

⭐ Stars: 5k  
💻 Language: Assembly  
🔗 [github.com/alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)

### 3. [aryamandarda/tamserve](https://github.com/aryamandarda/tamserve)

Live, multi-camera object tracking with SAM3, SAM 2 and EdgeTAM, on one GPU or many. One model per GPU serves every camera: faster than t…

⭐ Stars: 295  
💻 Language: Python  
🔗 [github.com/aryamandarda/tamserve](https://github.com/aryamandarda/tamserve)

### 4. [berriai/litellm](https://github.com/berriai/litellm)

The fastest, litest AI Gateway. Rust core with Python SDK. Call 100+ LLM APIs in OpenAI (or native) format with cost tracking, guardrails…

⭐ Stars: 64.4k  
💻 Language: Python  
🔗 [github.com/berriai/litellm](https://github.com/berriai/litellm)

### 5. [comfy-org/comfyui](https://github.com/comfy-org/comfyui)

The most powerful and modular diffusion model GUI, api and backend with a graph/nodes interface. The fastest local inference engine in th…

⭐ Stars: 149.7k  
💻 Language: Python  
🔗 [github.com/comfy-org/comfyui](https://github.com/comfy-org/comfyui)

### 6. [exo-explore/exo](https://github.com/exo-explore/exo)

Run frontier AI locally.

⭐ Stars: 48.7k  
💻 Language: Python  
🔗 [github.com/exo-explore/exo](https://github.com/exo-explore/exo)

### 7. [frigadehq/yogurt](https://github.com/frigadehq/yogurt)

Private AI meeting notes that stay on your computer. No meeting bot. Free and open source for Mac, Windows and Linux. An alternative to G…

⭐ Stars: 4.1k  
💻 Language: TypeScript  
🔗 [github.com/frigadehq/yogurt](https://github.com/frigadehq/yogurt)

### 8. [ggml-org/ggml](https://github.com/ggml-org/ggml)

Tensor library for machine learning

⭐ Stars: 16.3k  
💻 Language: C++  
🔗 [github.com/ggml-org/ggml](https://github.com/ggml-org/ggml)

### 9. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)

LLM inference in C/C++

⭐ Stars: 137.1k  
💻 Language: C++  
🔗 [github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)

### 10. [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp)

Port of OpenAI's Whisper model in C/C++

⭐ Stars: 55.8k  
💻 Language: C++  
🔗 [github.com/ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp)

### 11. [higurashi-ai/haru](https://github.com/higurashi-ai/haru)

Haru: a low-latency, multilingual, full-duplex spoken dialogue model

⭐ Stars: 939  
💻 Language: Python  
🔗 [github.com/higurashi-ai/haru](https://github.com/higurashi-ai/haru)

### 12. [huggingface/text-generation-inference](https://github.com/huggingface/text-generation-inference)

Large Language Model Text Generation Inference *(archived)*

⭐ Stars: 10.9k  
💻 Language: Python  
🔗 [github.com/huggingface/text-generation-inference](https://github.com/huggingface/text-generation-inference)

### 13. [huggingface/transformers](https://github.com/huggingface/transformers)

🤗 Transformers: the model-definition framework for state-of-the-art machine learning models in text, vision, audio, and multimodal models…

⭐ Stars: 169.5k  
💻 Language: Python  
🔗 [github.com/huggingface/transformers](https://github.com/huggingface/transformers)

### 14. [huggingface/trl](https://github.com/huggingface/trl)

Train transformer language models with reinforcement learning.

⭐ Stars: 19.9k  
💻 Language: Python  
🔗 [github.com/huggingface/trl](https://github.com/huggingface/trl)

### 15. [hyperionaidev/smolmaxxing](https://github.com/hyperionaidev/smolmaxxing)

maxxing the ability to run different LLMs on the smallest devices possible

⭐ Stars: 1.2k  
💻 Language: Objective-C++  
🔗 [github.com/hyperionaidev/smolmaxxing](https://github.com/hyperionaidev/smolmaxxing)

### 16. [justaresearcher/gpu-unlock-ada](https://github.com/justaresearcher/gpu-unlock-ada)

GPU tensor unlock source for RTX 4090 and experimental RTX 4070 Ti SUPER; firmware generated locally

⭐ Stars: 5k  
💻 Language: C  
🔗 [github.com/justaresearcher/gpu-unlock-ada](https://github.com/justaresearcher/gpu-unlock-ada)

### 17. [justvugg/colibri](https://github.com/justvugg/colibri)

A hierarchical inference engine for frontier MoE models: hot experts on the GPU (CUDA, Vulkan), warm ones in RAM, cold ones streamed from…

⭐ Stars: 54.4k  
💻 Language: C  
🔗 [github.com/justvugg/colibri](https://github.com/justvugg/colibri)

### 18. [manuelgscom/inside-llm](https://github.com/manuelgscom/inside-llm)

See inside any GGUF: where two quantizations part ways, token by token, and what each sampler cuts. Live in your browser, powered by llam…

⭐ Stars: 127  
💻 Language: TypeScript  
🔗 [github.com/manuelgscom/inside-llm](https://github.com/manuelgscom/inside-llm)

### 19. [ml-explore/mlx](https://github.com/ml-explore/mlx)

MLX: An array framework for Apple silicon

⭐ Stars: 29.4k  
💻 Language: C++  
🔗 [github.com/ml-explore/mlx](https://github.com/ml-explore/mlx)

### 20. [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)

Run LLMs with MLX

⭐ Stars: 7.8k  
💻 Language: Python  
🔗 [github.com/ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)

### 21. [mozilla-ai/llamafile](https://github.com/mozilla-ai/llamafile)

Distribute and run LLMs with a single file.

⭐ Stars: 26.8k  
💻 Language: C++  
🔗 [github.com/mozilla-ai/llamafile](https://github.com/mozilla-ai/llamafile)

### 22. [n4ze3m/tiny-voca](https://github.com/n4ze3m/tiny-voca)

A 4.5M-parameter two-voice English text-to-speech model, trained from scratch

⭐ Stars: 972  
💻 Language: Python  
🔗 [github.com/n4ze3m/tiny-voca](https://github.com/n4ze3m/tiny-voca)

### 23. [NVIDIA/hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference)

Local LLM inference server for NVIDIA SM120/SM121 GPUs (incl. DGX Spark) that compiles models with PyTorch at build time and serves them… *(vault note)* *(renamed from nvidia/flare-local-inference)*

⭐ Stars: 935  
💻 Language: Rust  
🔗 [github.com/NVIDIA/hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference)

### 24. [nvidia/tensorrt-llm](https://github.com/nvidia/tensorrt-llm)

TensorRT LLM provides users with an easy-to-use Python API to define Large Language Models (LLMs) and supports state-of-the-art optimizat…

⭐ Stars: 15.2k  
💻 Language: Python  
🔗 [github.com/nvidia/tensorrt-llm](https://github.com/nvidia/tensorrt-llm)

### 25. [ollama/ollama](https://github.com/ollama/ollama)

Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other models.

⭐ Stars: 188.9k  
💻 Language: Go  
🔗 [github.com/ollama/ollama](https://github.com/ollama/ollama)

### 26. [open-webui/open-webui](https://github.com/open-webui/open-webui)

User-friendly AI Interface (Supports Ollama, OpenAI API, ...)

⭐ Stars: 160.1k  
💻 Language: Svelte  
🔗 [github.com/open-webui/open-webui](https://github.com/open-webui/open-webui)

### 27. [openbmb/minicpm-ocr](https://github.com/openbmb/minicpm-ocr)

Fast, accurate OCR with correctness assessment.

⭐ Stars: 1.2k  
💻 Language: TypeScript  
🔗 [github.com/openbmb/minicpm-ocr](https://github.com/openbmb/minicpm-ocr)

### 28. [runanywhereai/trnrt](https://github.com/runanywhereai/trnrt)

The open LLM inference engine for AWS Trainium: NKI megakernels, 1M-token context, OpenAI-compatible API. By RunAnywhere.

⭐ Stars: 1.7k  
💻 Language: Python  
🔗 [github.com/runanywhereai/trnrt](https://github.com/runanywhereai/trnrt)

### 29. [sgl-project/sglang](https://github.com/sgl-project/sglang)

SGLang is a high-performance serving framework for large language models and multimodal models.

⭐ Stars: 39.3k  
💻 Language: Python  
🔗 [github.com/sgl-project/sglang](https://github.com/sgl-project/sglang)

### 30. [systran/faster-whisper](https://github.com/systran/faster-whisper)

Faster Whisper transcription with CTranslate2

⭐ Stars: 27.2k  
💻 Language: Python  
🔗 [github.com/systran/faster-whisper](https://github.com/systran/faster-whisper)

### 31. [unslothai/unsloth](https://github.com/unslothai/unsloth)

Local UI to run and train LLMs and diffusion models. Supports GGUF, MLX, Qwen3.8, DeepSeek-V4.1, MiniMax-H3, Gemma 4, FLUX and more.

⭐ Stars: 80.7k  
💻 Language: Python  
🔗 [github.com/unslothai/unsloth](https://github.com/unslothai/unsloth)

### 32. [video-rebirth/hyperflow-h3-flash](https://github.com/video-rebirth/hyperflow-h3-flash)

HyperFlow H3 Flash: Video Rebirth's 13.7B, 4- to 8-step compressed MiniMax-H3 for joint video and audio generation (INT8 and GGUF)

⭐ Stars: 260  
💻 Language: Python  
🔗 [github.com/video-rebirth/hyperflow-h3-flash](https://github.com/video-rebirth/hyperflow-h3-flash)

### 33. [vllm-project/vllm](https://github.com/vllm-project/vllm)

A high-throughput and memory-efficient inference and serving engine for LLMs

⭐ Stars: 98.1k  
💻 Language: Python  
🔗 [github.com/vllm-project/vllm](https://github.com/vllm-project/vllm)


---

## 📖 RAG, vector search, and knowledge management

Retrieval-augmented generation, vector databases, and knowledge-management systems.

### 1. [chroma-core/chroma](https://github.com/chroma-core/chroma)

Search infrastructure for AI

⭐ Stars: 29.8k  
💻 Language: Rust  
🔗 [github.com/chroma-core/chroma](https://github.com/chroma-core/chroma)

### 2. [datalab-to/marker](https://github.com/datalab-to/marker)

Convert PDF to markdown + JSON quickly with high accuracy

⭐ Stars: 41.2k  
💻 Language: Python  
🔗 [github.com/datalab-to/marker](https://github.com/datalab-to/marker)

### 3. [deepset-ai/haystack](https://github.com/deepset-ai/haystack)

Open-source AI orchestration framework for building context-engineered, production-ready LLM applications. Design modular pipelines and a…

⭐ Stars: 27.2k  
💻 Language: Python  
🔗 [github.com/deepset-ai/haystack](https://github.com/deepset-ai/haystack)

### 4. [docling-project/docling](https://github.com/docling-project/docling)

Get your documents ready for gen AI

⭐ Stars: 71.3k  
💻 Language: Python  
🔗 [github.com/docling-project/docling](https://github.com/docling-project/docling)

### 5. [facebookresearch/faiss](https://github.com/facebookresearch/faiss)

A library for efficient similarity search and clustering of dense vectors.

⭐ Stars: 42k  
💻 Language: C++  
🔗 [github.com/facebookresearch/faiss](https://github.com/facebookresearch/faiss)

### 6. [hkuds/lightrag](https://github.com/hkuds/lightrag)

\[EMNLP2025\] LightRAG: Simple and Fast Retrieval-Augmented Generation

⭐ Stars: 41k  
💻 Language: Python  
🔗 [github.com/hkuds/lightrag](https://github.com/hkuds/lightrag)

### 7. [infiniflow/ragflow](https://github.com/infiniflow/ragflow)

RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infrastructure.

⭐ Stars: 95.1k  
💻 Language: Go  
🔗 [github.com/infiniflow/ragflow](https://github.com/infiniflow/ragflow)

### 8. [lancedb/lancedb](https://github.com/lancedb/lancedb)

Developer-friendly OSS embedded retrieval library for multimodal AI. Search More; Manage Less.

⭐ Stars: 12k  
💻 Language: Rust  
🔗 [github.com/lancedb/lancedb](https://github.com/lancedb/lancedb)

### 9. [langchain-ai/langchain](https://github.com/langchain-ai/langchain)

The agent engineering platform.

⭐ Stars: 150.3k  
💻 Language: Python  
🔗 [github.com/langchain-ai/langchain](https://github.com/langchain-ai/langchain)

### 10. [logseq/logseq](https://github.com/logseq/logseq)

A privacy-first, open-source platform for knowledge management and collaboration. Download link: http://github.com/logseq/logseq/releases…

⭐ Stars: 45.8k  
💻 Language: Clojure  
🔗 [github.com/logseq/logseq](https://github.com/logseq/logseq)

### 11. [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch)

A lightning-fast search engine API bringing AI-powered hybrid search to your sites and applications.

⭐ Stars: 60.1k  
💻 Language: Rust  
🔗 [github.com/meilisearch/meilisearch](https://github.com/meilisearch/meilisearch)

### 12. [microsoft/graphrag](https://github.com/microsoft/graphrag)

A modular graph-based Retrieval-Augmented Generation (RAG) system

⭐ Stars: 36.8k  
💻 Language: Python  
🔗 [github.com/microsoft/graphrag](https://github.com/microsoft/graphrag)

### 13. [milvus-io/milvus](https://github.com/milvus-io/milvus)

Milvus is a high-performance, cloud-native vector database built for scalable vector ANN search

⭐ Stars: 46.8k  
💻 Language: Go  
🔗 [github.com/milvus-io/milvus](https://github.com/milvus-io/milvus)

### 14. [pgvector/pgvector](https://github.com/pgvector/pgvector)

Open-source vector similarity search for Postgres

⭐ Stars: 23.9k  
💻 Language: C  
🔗 [github.com/pgvector/pgvector](https://github.com/pgvector/pgvector)

### 15. [qdrant/qdrant](https://github.com/qdrant/qdrant)

Qdrant - High-performance, massive-scale Vector Database and Vector Search Engine for the next generation of AI. Also available in the cl…

⭐ Stars: 35.9k  
💻 Language: Rust  
🔗 [github.com/qdrant/qdrant](https://github.com/qdrant/qdrant)

### 16. [run-llama/llama_index](https://github.com/run-llama/llama_index)

LlamaIndex is the document processing platform for AI

⭐ Stars: 53.1k  
💻 Language: Python  
🔗 [github.com/run-llama/llama_index](https://github.com/run-llama/llama_index)

### 17. [typesense/typesense](https://github.com/typesense/typesense)

Open Source alternative to Algolia + Pinecone and an Easier-to-Use alternative to ElasticSearch ⚡ 🔍 ✨ Fast, typo tolerant, in-memory fuzz…

⭐ Stars: 27.2k  
💻 Language: C++  
🔗 [github.com/typesense/typesense](https://github.com/typesense/typesense)

### 18. [unstructured-io/unstructured](https://github.com/unstructured-io/unstructured)

Convert documents to structured data effortlessly. Unstructured is open-source ETL solution for transforming complex documents into clean…

⭐ Stars: 15.8k  
💻 Language: HTML  
🔗 [github.com/unstructured-io/unstructured](https://github.com/unstructured-io/unstructured)

### 19. [weaviate/weaviate](https://github.com/weaviate/weaviate)

Weaviate is an open-source vector database that stores both objects and vectors, allowing for the combination of vector search with struc…

⭐ Stars: 17k  
💻 Language: Go  
🔗 [github.com/weaviate/weaviate](https://github.com/weaviate/weaviate)


---

## 💻 AI coding assistants and developer productivity

AI coding assistants and tools that make developers more productive.

### 1. [aider-ai/aider](https://github.com/aider-ai/aider)

aider is AI pair programming in your terminal

⭐ Stars: 50.3k  
💻 Language: Python  
🔗 [github.com/aider-ai/aider](https://github.com/aider-ai/aider)

### 2. [anomalyco/opencode](https://github.com/anomalyco/opencode)

The open source coding agent.

⭐ Stars: 230.7k  
💻 Language: TypeScript  
🔗 [github.com/anomalyco/opencode](https://github.com/anomalyco/opencode)

### 3. [balanov/uncut](https://github.com/balanov/uncut)

The lossless, headless coding agent harness. One 7 MB static binary, four tools, plain stdin/stdout, no silent cuts.

⭐ Stars: 101  
💻 Language: Go  
🔗 [github.com/balanov/uncut](https://github.com/balanov/uncut)

### 4. [cline/cline](https://github.com/cline/cline)

Autonomous coding agent as an SDK, IDE extension, or CLI assistant.

⭐ Stars: 72k  
💻 Language: TypeScript  
🔗 [github.com/cline/cline](https://github.com/cline/cline)

### 5. [continuedev/continue](https://github.com/continuedev/continue)

open-source coding agent

⭐ Stars: 36.6k  
💻 Language: TypeScript  
🔗 [github.com/continuedev/continue](https://github.com/continuedev/continue)

### 6. [dandavison/delta](https://github.com/dandavison/delta)

A syntax-highlighting interface for git, diff, blame, and grep/ripgrep

⭐ Stars: 33k  
💻 Language: Rust  
🔗 [github.com/dandavison/delta](https://github.com/dandavison/delta)

### 7. [dominikmartn/harp](https://github.com/dominikmartn/harp)

Run many Claude Code and Codex agents side by side, in one sidebar that tells you which one needs you. An unofficial fork of Warp.

⭐ Stars: 726  
💻 Language: Rust  
🔗 [github.com/dominikmartn/harp](https://github.com/dominikmartn/harp)

### 8. [haydenschmitty/floorplan](https://github.com/haydenschmitty/floorplan)

See how your app actually fits together. An interactive, plain-English map of your codebase, drawn by Claude or Codex.

⭐ Stars: 7.5k  
💻 Language: JavaScript  
🔗 [github.com/haydenschmitty/floorplan](https://github.com/haydenschmitty/floorplan)

### 9. [helix-editor/helix](https://github.com/helix-editor/helix)

A post-modern modal text editor.

⭐ Stars: 47.2k  
💻 Language: Rust  
🔗 [github.com/helix-editor/helix](https://github.com/helix-editor/helix)

### 10. [jesseduffield/lazygit](https://github.com/jesseduffield/lazygit)

simple terminal UI for git commands

⭐ Stars: 84.2k  
💻 Language: Go  
🔗 [github.com/jesseduffield/lazygit](https://github.com/jesseduffield/lazygit)

### 11. [jetbrains/thinkrail](https://github.com/jetbrains/thinkrail)

ThinkRail is the agentic IDE that gets better every time you use it

⭐ Stars: 8.5k  
💻 Language: TypeScript  
🔗 [github.com/jetbrains/thinkrail](https://github.com/jetbrains/thinkrail)

### 12. [koorchik/swarmy](https://github.com/koorchik/swarmy)

Real-time analytics dashboard for coding agents in your terminal: Claude Code, OpenAI Codex and Google Antigravity together. Every agent…

⭐ Stars: 111  
💻 Language: Rust  
🔗 [github.com/koorchik/swarmy](https://github.com/koorchik/swarmy)

### 13. [microsoft/vscode](https://github.com/microsoft/vscode)

Visual Studio Code

⭐ Stars: 195.8k  
💻 Language: TypeScript  
🔗 [github.com/microsoft/vscode](https://github.com/microsoft/vscode)

### 14. [neovim/neovim](https://github.com/neovim/neovim)

Vim-fork focused on extensibility and usability

⭐ Stars: 104.2k  
💻 Language: Vim Script  
🔗 [github.com/neovim/neovim](https://github.com/neovim/neovim)

### 15. [pre-commit/pre-commit](https://github.com/pre-commit/pre-commit)

A framework for managing and maintaining multi-language pre-commit hooks.

⭐ Stars: 15.7k  
💻 Language: Python  
🔗 [github.com/pre-commit/pre-commit](https://github.com/pre-commit/pre-commit)

### 16. [raine/draftmux](https://github.com/raine/draftmux)

Draft GitHub, Slack, rich-text and plain-text messages with an agent, next to a live preview

⭐ Stars: 170  
💻 Language: Rust  
🔗 [github.com/raine/draftmux](https://github.com/raine/draftmux)

### 17. [roocodeinc/roo-code](https://github.com/roocodeinc/roo-code)

Roo Code gives you a whole dev team of AI agents in your code editor. *(archived)*

⭐ Stars: 24.2k  
💻 Language: TypeScript  
🔗 [github.com/roocodeinc/roo-code](https://github.com/roocodeinc/roo-code)

### 18. [rudderlabs/devbox](https://github.com/rudderlabs/devbox)

Open source autonomous engineering harness in your cloud. One sandbox per task, no real secrets inside.

⭐ Stars: 344  
💻 Language: TypeScript  
🔗 [github.com/rudderlabs/devbox](https://github.com/rudderlabs/devbox)

### 19. [sandflow-ai/sand3d](https://github.com/sandflow-ai/sand3d)

3D modeling in Python, built for LLMs.

⭐ Stars: 2.5k  
💻 Language: HTML  
🔗 [github.com/sandflow-ai/sand3d](https://github.com/sandflow-ai/sand3d)

### 20. [skorokithakis/symphony](https://github.com/skorokithakis/symphony)

A self-hosted web UI that runs your coding agent on tickets, in a sandbox, on your own machine.

⭐ Stars: 67  
💻 Language: Python  
🔗 [github.com/skorokithakis/symphony](https://github.com/skorokithakis/symphony)

### 21. [tabbyml/tabby](https://github.com/tabbyml/tabby)

Self-hosted AI coding assistant

⭐ Stars: 33.9k  
💻 Language: Rust  
🔗 [github.com/tabbyml/tabby](https://github.com/tabbyml/tabby)

### 22. [tals/corgi](https://github.com/tals/corgi)

Happy helper for your terminal

⭐ Stars: 215  
💻 Language: TypeScript  
🔗 [github.com/tals/corgi](https://github.com/tals/corgi)

### 23. [yamadashy/repomix](https://github.com/yamadashy/repomix)

📦 Repomix is a powerful tool that packs your entire repository into a single, AI-friendly file. Perfect for when you need to feed your co…

⭐ Stars: 29.6k  
💻 Language: TypeScript  
🔗 [github.com/yamadashy/repomix](https://github.com/yamadashy/repomix)

### 24. [zed-industries/zed](https://github.com/zed-industries/zed)

Code at the speed of thought – Zed is a high-performance, multiplayer code editor from the creators of Atom and Tree-sitter.

⭐ Stars: 96.2k  
💻 Language: Rust  
🔗 [github.com/zed-industries/zed](https://github.com/zed-industries/zed)


---

## ⚡ Automation, workflows, and scripting

Workflow automation, task runners, and scripting tools.

### 1. [activepieces/activepieces](https://github.com/activepieces/activepieces)

AI Agents & MCPs & AI Workflow Automation • (\~400 MCP servers for AI agents) • AI Automation / AI Agent with MCPs • AI Workflows & AI Age…

⭐ Stars: 25.8k  
💻 Language: TypeScript  
🔗 [github.com/activepieces/activepieces](https://github.com/activepieces/activepieces)

### 2. [ansible/ansible](https://github.com/ansible/ansible)

Ansible is a radically simple IT automation platform that makes your applications and systems easier to deploy and maintain. Automate eve…

⭐ Stars: 71.7k  
💻 Language: Python  
🔗 [github.com/ansible/ansible](https://github.com/ansible/ansible)

### 3. [apache/airflow](https://github.com/apache/airflow)

Apache Airflow - A platform to programmatically author, schedule, and monitor workflows

⭐ Stars: 47.8k  
💻 Language: Python  
🔗 [github.com/apache/airflow](https://github.com/apache/airflow)

### 4. [casey/just](https://github.com/casey/just)

🤖 Just a command runner

⭐ Stars: 37k  
💻 Language: Rust  
🔗 [github.com/casey/just](https://github.com/casey/just)

### 5. [go-task/task](https://github.com/go-task/task)

A fast, cross-platform build tool inspired by Make, designed for modern workflows.

⭐ Stars: 16.4k  
💻 Language: Go  
🔗 [github.com/go-task/task](https://github.com/go-task/task)

### 6. [home-assistant/core](https://github.com/home-assistant/core)

:house\_with\_garden: Open source home automation that puts local control and privacy first.

⭐ Stars: 92.7k  
💻 Language: Python  
🔗 [github.com/home-assistant/core](https://github.com/home-assistant/core)

### 7. [huginn/huginn](https://github.com/huginn/huginn)

Create agents that monitor and act on your behalf. Your agents are standing by!

⭐ Stars: 50.7k  
💻 Language: Ruby  
🔗 [github.com/huginn/huginn](https://github.com/huginn/huginn)

### 8. [microsoft/playwright](https://github.com/microsoft/playwright)

Playwright is a framework for Web Testing and Automation. It allows testing Chromium, Firefox and WebKit with a single API.

⭐ Stars: 101.6k  
💻 Language: TypeScript  
🔗 [github.com/microsoft/playwright](https://github.com/microsoft/playwright)

### 9. [n8n-io/n8n](https://github.com/n8n-io/n8n)

Fair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ in…

⭐ Stars: 212.9k  
💻 Language: TypeScript  
🔗 [github.com/n8n-io/n8n](https://github.com/n8n-io/n8n)

### 10. [node-red/node-red](https://github.com/node-red/node-red)

Low-code programming for event-driven applications

⭐ Stars: 23.9k  
💻 Language: JavaScript  
🔗 [github.com/node-red/node-red](https://github.com/node-red/node-red)

### 11. [prefecthq/prefect](https://github.com/prefecthq/prefect)

Prefect is a workflow orchestration framework for building resilient data pipelines in Python.

⭐ Stars: 24.3k  
💻 Language: Python  
🔗 [github.com/prefecthq/prefect](https://github.com/prefecthq/prefect)

### 12. [puppeteer/puppeteer](https://github.com/puppeteer/puppeteer)

JavaScript API for Chrome and Firefox

⭐ Stars: 95.9k  
💻 Language: TypeScript  
🔗 [github.com/puppeteer/puppeteer](https://github.com/puppeteer/puppeteer)

### 13. [temporalio/temporal](https://github.com/temporalio/temporal)

Temporal service

⭐ Stars: 24.8k  
💻 Language: Go  
🔗 [github.com/temporalio/temporal](https://github.com/temporalio/temporal)

### 14. [windmill-labs/windmill](https://github.com/windmill-labs/windmill)

Code-first platform for workflows, apps and AI agents, on the fastest self-hostable orchestrator (benchmarked against Airflow, Prefect an…

⭐ Stars: 18.8k  
💻 Language: Rust  
🔗 [github.com/windmill-labs/windmill](https://github.com/windmill-labs/windmill)


---

## 🔌 APIs, MCP servers, and integrations

API tooling, Model Context Protocol (MCP) servers, and service integrations.

### 1. [4yk5/ghostman](https://github.com/4yk5/ghostman)

A fast, keyboard-driven TUI API client & webhook inspector. No cloud, no Electron, 100% local-first.

⭐ Stars: 194  
💻 Language: Python  
🔗 [github.com/4yk5/ghostman](https://github.com/4yk5/ghostman)

### 2. [enterpilot/gomodel](https://github.com/enterpilot/gomodel)

AI gateway / AI control plane / AI proxy written in Go. Unified OpenAI-compatible and Anthropic-compatible API for OpenAI, Anthropic, Gem…

⭐ Stars: 1.4k  
💻 Language: Go  
🔗 [github.com/enterpilot/gomodel](https://github.com/enterpilot/gomodel)

### 3. [github/github-mcp-server](https://github.com/github/github-mcp-server)

GitHub's official MCP Server

⭐ Stars: 34.9k  
💻 Language: Go  
🔗 [github.com/github/github-mcp-server](https://github.com/github/github-mcp-server)

### 4. [hoppscotch/hoppscotch](https://github.com/hoppscotch/hoppscotch)

Open-Source API Development Ecosystem • https://hoppscotch.io • Offline, On-Prem & Cloud • Web, Desktop & CLI • Open-Source Alternative t…

⭐ Stars: 81k  
💻 Language: TypeScript  
🔗 [github.com/hoppscotch/hoppscotch](https://github.com/hoppscotch/hoppscotch)

### 5. [hridaya423/phonedriver](https://github.com/hridaya423/phonedriver)

MCP server and CLI that lets AI agents (Claude Code, Codex, Cursor) see and control Android phones and iPhones. Reads the screen as text.…

⭐ Stars: 455  
💻 Language: Rust  
🔗 [github.com/hridaya423/phonedriver](https://github.com/hridaya423/phonedriver)

### 6. [kong/kong](https://github.com/kong/kong)

🦍 The API and AI Gateway

⭐ Stars: 44.4k  
💻 Language: Lua  
🔗 [github.com/kong/kong](https://github.com/kong/kong)

### 7. [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)

Playwright MCP server

⭐ Stars: 40.4k  
💻 Language: TypeScript  
🔗 [github.com/microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)

### 8. [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector)

Deterministic testing tools for MCP servers

⭐ Stars: 11.4k  
💻 Language: TypeScript  
🔗 [github.com/modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector)

### 9. [modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol)

Specification and documentation for the Model Context Protocol

⭐ Stars: 9.8k  
💻 Language: TypeScript  
🔗 [github.com/modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol)

### 10. [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk)

The official Python SDK for Model Context Protocol servers and clients

⭐ Stars: 25k  
💻 Language: Python  
🔗 [github.com/modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk)

### 11. [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)

Model Context Protocol Reference Servers

⭐ Stars: 92.5k  
💻 Language: TypeScript  
🔗 [github.com/modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)

### 12. [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk)

The official TypeScript SDK for Model Context Protocol servers and clients

⭐ Stars: 13.9k  
💻 Language: TypeScript  
🔗 [github.com/modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk)

### 13. [oai/openapi-specification](https://github.com/oai/openapi-specification)

The OpenAPI Specification Repository

⭐ Stars: 31.3k  
💻 Language: Markdown  
🔗 [github.com/oai/openapi-specification](https://github.com/oai/openapi-specification)

### 14. [prefecthq/fastmcp](https://github.com/prefecthq/fastmcp)

🚀 The fast, Pythonic way to build MCP servers and clients.

⭐ Stars: 28.9k  
💻 Language: Python  
🔗 [github.com/prefecthq/fastmcp](https://github.com/prefecthq/fastmcp)

### 15. [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)

A collection of MCP servers.

⭐ Stars: 98.7k  
💻 Language: Unknown  
🔗 [github.com/punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)

### 16. [usebruno/bruno](https://github.com/usebruno/bruno)

Opensource IDE For Exploring and Testing API's (lightweight alternative to Postman/Insomnia)

⭐ Stars: 48.7k  
💻 Language: JavaScript  
🔗 [github.com/usebruno/bruno](https://github.com/usebruno/bruno)

### 17. [wrong-nebula/forma](https://github.com/wrong-nebula/forma)

A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server

⭐ Stars: 650  
💻 Language: Rust  
🔗 [github.com/wrong-nebula/forma](https://github.com/wrong-nebula/forma)


---

## 💾 Databases, storage, backups, and synchronization

Databases, storage engines, backup tools, and file synchronization.

### 1. [benbjohnson/litestream](https://github.com/benbjohnson/litestream)

Streaming replication for SQLite.

⭐ Stars: 14.8k  
💻 Language: Go  
🔗 [github.com/benbjohnson/litestream](https://github.com/benbjohnson/litestream)

### 2. [borgbackup/borg](https://github.com/borgbackup/borg)

Deduplicating archiver with compression and authenticated encryption.

⭐ Stars: 14k  
💻 Language: Python  
🔗 [github.com/borgbackup/borg](https://github.com/borgbackup/borg)

### 3. [clickhouse/clickhouse](https://github.com/clickhouse/clickhouse)

ClickHouse® is a real-time analytics database management system

⭐ Stars: 51.3k  
💻 Language: C++  
🔗 [github.com/clickhouse/clickhouse](https://github.com/clickhouse/clickhouse)

### 4. [duckdb/duckdb](https://github.com/duckdb/duckdb)

DuckDB is a high-performance analytical database system

⭐ Stars: 43.6k  
💻 Language: C++  
🔗 [github.com/duckdb/duckdb](https://github.com/duckdb/duckdb)

### 5. [infino-ai/infino](https://github.com/infino-ai/infino)

Search library with full-text, vector and SQL indexes inside Parquet. \~2× faster than Lucene on top-k.

⭐ Stars: 198  
💻 Language: Rust  
🔗 [github.com/infino-ai/infino](https://github.com/infino-ai/infino)

### 6. [kividbio/kividb](https://github.com/kividbio/kividb)

A fast, multi-threaded Redis® and Valkey alternative written in Rust: drop-in compatible, with full-text and vector search built in

⭐ Stars: 1.8k  
💻 Language: Rust  
🔗 [github.com/kividbio/kividb](https://github.com/kividbio/kividb)

### 7. [kopia/kopia](https://github.com/kopia/kopia)

Cross-platform backup tool for Windows, macOS & Linux with fast, incremental backups, client-side end-to-end encryption, compression and…

⭐ Stars: 15k  
💻 Language: Go  
🔗 [github.com/kopia/kopia](https://github.com/kopia/kopia)

### 8. [minio/minio](https://github.com/minio/minio)

MinIO is a high-performance, S3 compatible object store, open sourced under GNU AGPLv3 license. *(archived)*

⭐ Stars: 61.3k  
💻 Language: Go  
🔗 [github.com/minio/minio](https://github.com/minio/minio)

### 9. [pocketbase/pocketbase](https://github.com/pocketbase/pocketbase)

Open Source realtime backend in 1 file *(archived)*

⭐ Stars: 61.6k  
💻 Language: Go  
🔗 [github.com/pocketbase/pocketbase](https://github.com/pocketbase/pocketbase)

### 10. [postgres/postgres](https://github.com/postgres/postgres)

Mirror of the official PostgreSQL GIT repository. Note that this is just a \*mirror\* - we don't work with pull requests on github. To cont…

⭐ Stars: 23k  
💻 Language: C  
🔗 [github.com/postgres/postgres](https://github.com/postgres/postgres)

### 11. [rclone/rclone](https://github.com/rclone/rclone)

"rsync for cloud storage" - Google Drive, S3, Dropbox, Backblaze B2, One Drive, Swift, Hubic, Wasabi, Google Cloud Storage, Azure Blob, A…

⭐ Stars: 61.5k  
💻 Language: Go  
🔗 [github.com/rclone/rclone](https://github.com/rclone/rclone)

### 12. [redis/redis](https://github.com/redis/redis)

For developers, who are building real-time data-driven applications, Redis is the preferred, fastest, and most feature-rich cache, data s…

⭐ Stars: 77.9k  
💻 Language: C  
🔗 [github.com/redis/redis](https://github.com/redis/redis)

### 13. [restic/restic](https://github.com/restic/restic)

Fast, secure, efficient backup program

⭐ Stars: 37.6k  
💻 Language: Go  
🔗 [github.com/restic/restic](https://github.com/restic/restic)

### 14. [seaweedfs/seaweedfs](https://github.com/seaweedfs/seaweedfs)

SeaweedFS is a distributed storage system for object storage (S3), file systems, Iceberg table buckets, and Lance vector buckets, designe…

⭐ Stars: 36.4k  
💻 Language: Go  
🔗 [github.com/seaweedfs/seaweedfs](https://github.com/seaweedfs/seaweedfs)

### 15. [shayanabbas1/dbdelve](https://github.com/shayanabbas1/dbdelve)

Fast and lightweight DB Client made in Rust and GPUI.

⭐ Stars: 2.3k  
💻 Language: Rust  
🔗 [github.com/shayanabbas1/dbdelve](https://github.com/shayanabbas1/dbdelve)

### 16. [sqlite/sqlite](https://github.com/sqlite/sqlite)

Official Git mirror of the SQLite source tree

⭐ Stars: 11.2k  
💻 Language: C  
🔗 [github.com/sqlite/sqlite](https://github.com/sqlite/sqlite)

### 17. [supabase/supabase](https://github.com/supabase/supabase)

The Postgres development platform. Supabase gives you a dedicated Postgres database to build your web, mobile, and AI applications.

⭐ Stars: 115.8k  
💻 Language: TypeScript  
🔗 [github.com/supabase/supabase](https://github.com/supabase/supabase)

### 18. [syncthing/syncthing](https://github.com/syncthing/syncthing)

Open Source Continuous File Synchronization

⭐ Stars: 91.2k  
💻 Language: Go  
🔗 [github.com/syncthing/syncthing](https://github.com/syncthing/syncthing)

### 19. [tursodatabase/libsql](https://github.com/tursodatabase/libsql)

libSQL is a fork of SQLite that is both Open Source, and Open Contributions.

⭐ Stars: 17.4k  
💻 Language: C  
🔗 [github.com/tursodatabase/libsql](https://github.com/tursodatabase/libsql)

### 20. [valkey-io/valkey](https://github.com/valkey-io/valkey)

A flexible distributed key-value database that is optimized for caching and other realtime workloads.

⭐ Stars: 28k  
💻 Language: C  
🔗 [github.com/valkey-io/valkey](https://github.com/valkey-io/valkey)

### 21. [zabaca/peat](https://github.com/zabaca/peat)

Peat: a fork of Neon's open-source serverless Postgres, kept on the latest PostgreSQL (19), with a Kubernetes operator. Not affiliated wi…

⭐ Stars: 173  
💻 Language: Rust  
🔗 [github.com/zabaca/peat](https://github.com/zabaca/peat)


---

## 🔐 Security, privacy, and reverse engineering

Security, privacy, and reverse-engineering tools.

### 1. [Snapintosh/Snapintosh](https://github.com/Snapintosh/Snapintosh)

EL2 hypervisor and toolchain that boots macOS on the ASUS A16 (Snapdragon X2 Elite), with an Adreno Metal/IOGPU stack *(renamed from acelogic/snapintosh)*

⭐ Stars: 1.3k  
💻 Language: Python  
🔗 [github.com/Snapintosh/Snapintosh](https://github.com/Snapintosh/Snapintosh)

### 2. [aggib/stroq](https://github.com/aggib/stroq)

Find known secrets in your AI coding agent sessions (Claude Code, Codex, Cursor), then guard the next one with local hooks that trace ris…

⭐ Stars: 258  
💻 Language: TypeScript  
🔗 [github.com/aggib/stroq](https://github.com/aggib/stroq)

### 3. [aquasecurity/trivy](https://github.com/aquasecurity/trivy)

Find vulnerabilities, misconfigurations, secrets, SBOM in containers, Kubernetes, code repositories, clouds and more

⭐ Stars: 40k  
💻 Language: Go  
🔗 [github.com/aquasecurity/trivy](https://github.com/aquasecurity/trivy)

### 4. [bitwarden/server](https://github.com/bitwarden/server)

Bitwarden infrastructure/backend (API, database, Docker, etc).

⭐ Stars: 20.8k  
💻 Language: C#  
🔗 [github.com/bitwarden/server](https://github.com/bitwarden/server)

### 5. [cybedefend/cybedefend](https://github.com/cybedefend/cybedefend)

Agentic ASPM, the open source Snyk alternative. A full security audit in one command

⭐ Stars: 242  
💻 Language: TypeScript  
🔗 [github.com/cybedefend/cybedefend](https://github.com/cybedefend/cybedefend)

### 6. [dani-garcia/vaultwarden](https://github.com/dani-garcia/vaultwarden)

Unofficial Bitwarden compatible server written in Rust, formerly known as bitwarden\_rs

⭐ Stars: 72k  
💻 Language: Rust  
🔗 [github.com/dani-garcia/vaultwarden](https://github.com/dani-garcia/vaultwarden)

### 7. [Eglantine-Community/Eglantine](https://github.com/Eglantine-Community/Eglantine)

An experimental Switch 2 Emulator built for Windows, Linux and MacOS. *(renamed from djihads80/eglantine)*

⭐ Stars: 6.4k  
💻 Language: C++  
🔗 [github.com/Eglantine-Community/Eglantine](https://github.com/Eglantine-Community/Eglantine)

### 8. [erkamyaman/rea-games](https://github.com/erkamyaman/rea-games)

Reverse-engineer any game, rebuild it in any engine (web, Rust, Godot) and prove the rebuild plays the same, frame by frame. Behavior spe…

⭐ Stars: 648  
💻 Language: JavaScript  
🔗 [github.com/erkamyaman/rea-games](https://github.com/erkamyaman/rea-games)

### 9. [erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything)

Find the holes before someone else does. A security reviewer for your code and your AI agent: 110 rules · 9 languages · 15 lockfile forma…

⭐ Stars: 974  
💻 Language: Rust  
🔗 [github.com/erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything)

### 10. [filosottile/age](https://github.com/filosottile/age)

A simple, modern and secure encryption tool (and Go library) with small explicit keys, no config options, and UNIX-style composability.

⭐ Stars: 24.6k  
💻 Language: Go  
🔗 [github.com/filosottile/age](https://github.com/filosottile/age)

### 11. [finic-ai/kairos](https://github.com/finic-ai/kairos)

Real time event intelligence, fraud and risk decisioning for financial behavior.

⭐ Stars: 291  
💻 Language: TypeScript  
🔗 [github.com/finic-ai/kairos](https://github.com/finic-ai/kairos)

### 12. [frida/frida](https://github.com/frida/frida)

Main repo for hosting release binaries

⭐ Stars: 23.1k  
💻 Language: Meson  
🔗 [github.com/frida/frida](https://github.com/frida/frida)

### 13. [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers)

f\*ck\_data\_brokers.py is a free, open-source Python script that sends opt-out and deletion requests to data brokers on your behalf.

⭐ Stars: 4.1k  
💻 Language: Python  
🔗 [github.com/gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers)

### 14. [getsops/sops](https://github.com/getsops/sops)

Simple and flexible tool for managing secrets

⭐ Stars: 24k  
💻 Language: Go  
🔗 [github.com/getsops/sops](https://github.com/getsops/sops)

### 15. [gezine/civswitch](https://github.com/gezine/civswitch)

Nintendo Switch userland code execution using Civilization 7 game cartridge

⭐ Stars: 789  
💻 Language: JavaScript  
🔗 [github.com/gezine/civswitch](https://github.com/gezine/civswitch)

### 16. [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks)

Find secrets with Gitleaks 🔑

⭐ Stars: 31.5k  
💻 Language: Go  
🔗 [github.com/gitleaks/gitleaks](https://github.com/gitleaks/gitleaks)

### 17. [gothamor/gta-vcs-recomp](https://github.com/gothamor/gta-vcs-recomp)

A native Windows and Linux port of Grand Theft Auto: Vice City Stories (PS2, USA, SLUS-21590), made by recompiling the game's PS2 executa…

⭐ Stars: 818  
💻 Language: C++  
🔗 [github.com/gothamor/gta-vcs-recomp](https://github.com/gothamor/gta-vcs-recomp)

### 18. [hashicorp/vault](https://github.com/hashicorp/vault)

A tool for secrets management, encryption as a service, and privileged access management

⭐ Stars: 36.6k  
💻 Language: Go  
🔗 [github.com/hashicorp/vault](https://github.com/hashicorp/vault)

### 19. [hedgerow-dev/coldframe](https://github.com/hedgerow-dev/coldframe)

Low-interaction honeypot for supermarket refrigeration controllers (Danfoss AK-SM 800A, Dixell XWEB 500)

⭐ Stars: 80  
💻 Language: Python  
🔗 [github.com/hedgerow-dev/coldframe](https://github.com/hedgerow-dev/coldframe)

### 20. [hevnsnt/cvengine](https://github.com/hevnsnt/cvengine)

AI-first external attack surface assessment with continuous discovery, evidence-based vulnerability validation, and developer-agent MCP i…

⭐ Stars: 835  
💻 Language: Python  
🔗 [github.com/hevnsnt/cvengine](https://github.com/hevnsnt/cvengine)

### 21. [interplains/zero-breach-toolkit](https://github.com/interplains/zero-breach-toolkit)

Free, offline checks for known mercenary spyware on Windows, Mac, Linux, iPhone and Android - plus the doors left open, suspicious links,…

⭐ Stars: 5.4k  
💻 Language: Python  
🔗 [github.com/interplains/zero-breach-toolkit](https://github.com/interplains/zero-breach-toolkit)

### 22. [jhaizhou-ops/s2arm](https://github.com/jhaizhou-ops/s2arm)

Run your own Switch games natively on iPhone, iPad and Mac: game code rewritten to ARM64, graphics direct to Metal, one app for the whole…

⭐ Stars: 4.3k  
💻 Language: C#  
🔗 [github.com/jhaizhou-ops/s2arm](https://github.com/jhaizhou-ops/s2arm)

### 23. [juanfont/headscale](https://github.com/juanfont/headscale)

An open source, self-hosted implementation of the Tailscale control server

⭐ Stars: 46.4k  
💻 Language: Go  
🔗 [github.com/juanfont/headscale](https://github.com/juanfont/headscale)

### 24. [juneyaooo/rea-video](https://github.com/juneyaooo/rea-video)

Reverse-engineer any video, shot by shot: filmed, AI-generated or coded, and how to remake it. Breakdowns in the open VIDEO.md format. 逆向…

⭐ Stars: 15.7k  
💻 Language: Python  
🔗 [github.com/juneyaooo/rea-video](https://github.com/juneyaooo/rea-video)

### 25. [katrielmoses/voidaccess](https://github.com/katrielmoses/voidaccess)

Self-hosted dark web OSINT platform. Automated threat intelligence from query to graph in 13 steps. Free alternative to Recorded Future,…

⭐ Stars: 1.1k  
💻 Language: Python  
🔗 [github.com/katrielmoses/voidaccess](https://github.com/katrielmoses/voidaccess)

### 26. [keepassxreboot/keepassxc](https://github.com/keepassxreboot/keepassxc)

KeePassXC is a cross-platform community-driven port of the Windows application “KeePass Password Safe”.

⭐ Stars: 30.3k  
💻 Language: C++  
🔗 [github.com/keepassxreboot/keepassxc](https://github.com/keepassxreboot/keepassxc)

### 27. [lxe/phoneuse](https://github.com/lxe/phoneuse)

See and operate an unmodified iPhone from a Linux PC: AirPlay mirror in, Bluetooth HID mouse/keyboard out, plus a CLI and skill for agents.

⭐ Stars: 730  
💻 Language: Python  
🔗 [github.com/lxe/phoneuse](https://github.com/lxe/phoneuse)

### 28. [mitmproxy/mitmproxy](https://github.com/mitmproxy/mitmproxy)

An interactive TLS-capable intercepting HTTP proxy for penetration testers and software developers.

⭐ Stars: 47.3k  
💻 Language: Python  
🔗 [github.com/mitmproxy/mitmproxy](https://github.com/mitmproxy/mitmproxy)

### 29. [nationalsecurityagency/ghidra](https://github.com/nationalsecurityagency/ghidra)

Ghidra is a software reverse engineering (SRE) framework

⭐ Stars: 102k  
💻 Language: Java  
🔗 [github.com/nationalsecurityagency/ghidra](https://github.com/nationalsecurityagency/ghidra)

### 30. [nmap/nmap](https://github.com/nmap/nmap)

Nmap - the Network Mapper. Github mirror of official SVN repository.

⭐ Stars: 14.2k  
💻 Language: C  
🔗 [github.com/nmap/nmap](https://github.com/nmap/nmap)

### 31. [nvidia/garak](https://github.com/nvidia/garak)

the LLM vulnerability scanner

⭐ Stars: 10.3k  
💻 Language: Python  
🔗 [github.com/nvidia/garak](https://github.com/nvidia/garak)

### 32. [openai/php2shell-checker](https://github.com/openai/php2shell-checker)

Node script plus Codex skills that check a website or local PHP binary against the patched-version cutoff for the php2shell vulnerabiliti… *(vault note)*

⭐ Stars: 1.5k  
💻 Language: JavaScript  
🔗 [github.com/openai/php2shell-checker](https://github.com/openai/php2shell-checker)

### 33. [openbao/openbao](https://github.com/openbao/openbao)

OpenBao is a software solution to manage, store, and distribute sensitive data including secrets, certificates, and keys.

⭐ Stars: 9.4k  
💻 Language: Go  
🔗 [github.com/openbao/openbao](https://github.com/openbao/openbao)

### 34. [openssl/openssl](https://github.com/openssl/openssl)

General purpose TLS and crypto library

⭐ Stars: 31.6k  
💻 Language: C  
🔗 [github.com/openssl/openssl](https://github.com/openssl/openssl)

### 35. [scottsturrock/open-suite](https://github.com/scottsturrock/open-suite)

A free, open-source alternative to Burp Suite: an intercepting proxy and web app security testing suite with Repeater, Intruder, Collabor… *(renamed from opentrap/opentrap)*

⭐ Stars: 1.3k  
💻 Language: Java  
🔗 [github.com/scottsturrock/open-suite](https://github.com/scottsturrock/open-suite)

### 36. [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei)

Nuclei is a fast, customizable vulnerability scanner powered by the global security community and built on a simple YAML-based DSL, enabl…

⭐ Stars: 33.5k  
💻 Language: Go  
🔗 [github.com/projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei)

### 37. [protectai/llm-guard](https://github.com/protectai/llm-guard)

The Security Toolkit for LLM Interactions *(archived)*

⭐ Stars: 3.2k  
💻 Language: Python  
🔗 [github.com/protectai/llm-guard](https://github.com/protectai/llm-guard)

### 38. [prototux/aare](https://github.com/prototux/aare)

An open-source reimplementation of the phone side of Android Auto

⭐ Stars: 707  
💻 Language: Kotlin  
🔗 [github.com/prototux/aare](https://github.com/prototux/aare)

### 39. [radareorg/radare2](https://github.com/radareorg/radare2)

UNIX-like reverse engineering framework and command-line toolset

⭐ Stars: 25.6k  
💻 Language: C  
🔗 [github.com/radareorg/radare2](https://github.com/radareorg/radare2)

### 40. [reukix/reloc](https://github.com/reukix/reloc)

iOS accessory-level location simulator(iAP2 / MFi-v3 / NMEA)

⭐ Stars: 4.6k  
💻 Language: Swift  
🔗 [github.com/reukix/reloc](https://github.com/reukix/reloc)

### 41. [rizinorg/cutter](https://github.com/rizinorg/cutter)

Free and Open Source Reverse Engineering Platform powered by rizin

⭐ Stars: 20.3k  
💻 Language: C++  
🔗 [github.com/rizinorg/cutter](https://github.com/rizinorg/cutter)

### 42. [root0ne/gguf-radar](https://github.com/root0ne/gguf-radar)

Checks LLM model files for hidden malware and poisoned chat templates without running them, and builds clean copies of GGUF files.

⭐ Stars: 622  
💻 Language: Python  
🔗 [github.com/root0ne/gguf-radar](https://github.com/root0ne/gguf-radar)

### 43. [semgrep/semgrep](https://github.com/semgrep/semgrep)

Lightweight static analysis for many languages. Find bug variants with patterns that look like source code.

⭐ Stars: 18.2k  
💻 Language: C  
🔗 [github.com/semgrep/semgrep](https://github.com/semgrep/semgrep)

### 44. [shagg88/cogbox](https://github.com/shagg88/cogbox)

This is an open source, all-in-one, static recompilation project that I built from the ground up for the Xbox 360 Gears of War series. Al…

⭐ Stars: 645  
💻 Language: C++  
🔗 [github.com/shagg88/cogbox](https://github.com/shagg88/cogbox)

### 45. [storytold/craft-anything](https://github.com/storytold/craft-anything)

Craft Anything: understand how any software works, and craft your own.

⭐ Stars: 47.4k  
💻 Language: Rust  
🔗 [github.com/storytold/craft-anything](https://github.com/storytold/craft-anything)

### 46. [tailscale/tailscale](https://github.com/tailscale/tailscale)

The easiest, most secure way to use WireGuard and 2FA.

⭐ Stars: 40.1k  
💻 Language: Go  
🔗 [github.com/tailscale/tailscale](https://github.com/tailscale/tailscale)

### 47. [theorem-labs/oss-verify-proofs](https://github.com/theorem-labs/oss-verify-proofs)

Theorem statements about OSS-Fuzz fuzz targets as compiled RISC-V binaries, and machine-checked Rocq proofs of them

⭐ Stars: 230  
💻 Language: Rocq Prover  
🔗 [github.com/theorem-labs/oss-verify-proofs](https://github.com/theorem-labs/oss-verify-proofs)

### 48. [ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections)

Detection rules and IOCs for AI agent attack frameworks: ARTEX, Cairn, PentAGI, HexStrike, CyberStrikeAI, Strix, Hermes Agent, Agent Zero…

⭐ Stars: 1.1k  
💻 Language: Python  
🔗 [github.com/ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections)

### 49. [trufflesecurity/trufflehog](https://github.com/trufflesecurity/trufflehog)

Find, verify, and analyze leaked credentials

⭐ Stars: 29.9k  
💻 Language: Go  
🔗 [github.com/trufflesecurity/trufflehog](https://github.com/trufflesecurity/trufflehog)

### 50. [valentderah/totk-pc-recomp](https://github.com/valentderah/totk-pc-recomp)

Static recompilation of The Legend of Zelda: Tears of the Kingdom to native Windows and Linux x86-64, with a Vulkan renderer. Game files…

⭐ Stars: 8.7k  
💻 Language: C  
🔗 [github.com/valentderah/totk-pc-recomp](https://github.com/valentderah/totk-pc-recomp)

### 51. [verlintas/noir](https://github.com/verlintas/noir)

手机隐私审计：用 adb 扫出 Android 应用的权限、上报端点与数据流向，并给出可回滚的处置。Desktop Android leak audit: permissions, endpoints, data flows, reversible fixes.

⭐ Stars: 3.8k  
💻 Language: Kotlin  
🔗 [github.com/verlintas/noir](https://github.com/verlintas/noir)

### 52. [villagers654/venture](https://github.com/villagers654/venture)

A Meta Quest emulator for PC VR. Play the Quest games you own on Windows and Linux.

⭐ Stars: 472  
💻 Language: C++  
🔗 [github.com/villagers654/venture](https://github.com/villagers654/venture)

### 53. [wireshark/wireshark](https://github.com/wireshark/wireshark)

Read-only mirror of Wireshark's Git repository at https://gitlab.com/wireshark/wireshark. You're welcome to submit pull requests there.

⭐ Stars: 10.5k  
💻 Language: C  
🔗 [github.com/wireshark/wireshark](https://github.com/wireshark/wireshark)

### 54. [x64dbg/x64dbg](https://github.com/x64dbg/x64dbg)

An open-source user mode debugger for Windows. Optimized for reverse engineering and malware analysis.

⭐ Stars: 50.5k  
💻 Language: C++  
🔗 [github.com/x64dbg/x64dbg](https://github.com/x64dbg/x64dbg)

### 55. [ybblab/Jiumi](https://github.com/ybblab/Jiumi)

揪咪 Jiumi：开源安卓应用行为监测与管理 App，查看权限访问和网络活动。Android app activity & privacy monitor. No root required.

⭐ Stars: 2k  
💻 Language: Kotlin  
🔗 [github.com/ybblab/Jiumi](https://github.com/ybblab/Jiumi)


---

## 🧰 Programming languages, compilers, and developer tooling

Programming languages, compilers, and developer tooling.

### 1. [afk-surf/xnulinux](https://github.com/afk-surf/xnulinux)

XNU as a loadable kernel module inside Linux (macOS personality for arm64 Linux)

⭐ Stars: 5.2k  
💻 Language: C  
🔗 [github.com/afk-surf/xnulinux](https://github.com/afk-surf/xnulinux)

### 2. [apakottur/unref](https://github.com/apakottur/unref)

An extremely fast Python dead code finder, written in Rust.

⭐ Stars: 170  
💻 Language: Rust  
🔗 [github.com/apakottur/unref](https://github.com/apakottur/unref)

### 3. [astral-sh/ruff](https://github.com/astral-sh/ruff)

An extremely fast Python linter and code formatter, written in Rust.

⭐ Stars: 51.7k  
💻 Language: Rust  
🔗 [github.com/astral-sh/ruff](https://github.com/astral-sh/ruff)

### 4. [astral-sh/uv](https://github.com/astral-sh/uv)

An extremely fast Python package and project manager, written in Rust.

⭐ Stars: 92.9k  
💻 Language: Rust  
🔗 [github.com/astral-sh/uv](https://github.com/astral-sh/uv)

### 5. [biomejs/biome](https://github.com/biomejs/biome)

A toolchain for web projects, aimed to provide functionalities to maintain them. Biome offers formatter and linter, usable via CLI and LSP.

⭐ Stars: 26.3k  
💻 Language: Rust  
🔗 [github.com/biomejs/biome](https://github.com/biomejs/biome)

### 6. [bytecodealliance/wasmtime](https://github.com/bytecodealliance/wasmtime)

A lightweight WebAssembly runtime that is fast, secure, and standards-compliant

⭐ Stars: 18.9k  
💻 Language: Rust  
🔗 [github.com/bytecodealliance/wasmtime](https://github.com/bytecodealliance/wasmtime)

### 7. [reylosql/reylo](https://github.com/reylosql/reylo)

Import .sql files into TypeScript with full type inference and zero codegen. *(renamed from colinhacks/reylo)*

⭐ Stars: 1.8k  
💻 Language: Rust  
🔗 [github.com/reylosql/reylo](https://github.com/reylosql/reylo)

### 8. [denoland/deno](https://github.com/denoland/deno)

A modern runtime for JavaScript and TypeScript.

⭐ Stars: 109.1k  
💻 Language: Rust  
🔗 [github.com/denoland/deno](https://github.com/denoland/deno)

### 9. [deterministic-machines/deslop-please](https://github.com/deterministic-machines/deslop-please)

Bring (back) sanity to your code

⭐ Stars: 1.6k  
💻 Language: Rust  
🔗 [github.com/deterministic-machines/deslop-please](https://github.com/deterministic-machines/deslop-please)

### 10. [devvmhq/devvm](https://github.com/devvmhq/devvm)

One VM for every project. An isolated sandbox with your project’s toolchain, ready for you or a coding agent to start coding

⭐ Stars: 849  
💻 Language: Go  
🔗 [github.com/devvmhq/devvm](https://github.com/devvmhq/devvm)

### 11. [egoist/mygo](https://github.com/egoist/mygo)

Develop desktop apps with native UI or web frontend in Go

⭐ Stars: 7.4k  
💻 Language: Go  
🔗 [github.com/egoist/mygo](https://github.com/egoist/mygo)

### 12. [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything)

Don't rewrite it in Rust. Rewrite the 5% that's slow: profile your app, port the hot functions with your coding agent, prove they behave…

⭐ Stars: 5.5k  
💻 Language: Rust  
🔗 [github.com/EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything)

### 13. [el4cteo/shrink-anything](https://github.com/el4cteo/shrink-anything)

Less code, same tests passing: delete the dead code, files, dependencies and assets in any codebase, and keep each cut only if your own t…

⭐ Stars: 492  
💻 Language: Rust  
🔗 [github.com/el4cteo/shrink-anything](https://github.com/el4cteo/shrink-anything)

### 14. [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything)

Rewrite your app in Rust, piece by piece, checked against the original at every step. Works with TypeScript, JavaScript, Python, Go, Ruby…

⭐ Stars: 13.1k  
💻 Language: Rust  
🔗 [github.com/erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything)

### 15. [finiteloop/truss](https://github.com/finiteloop/truss)

Truss is a programming language designed for agent-written software

⭐ Stars: 581  
💻 Language: Rust  
🔗 [github.com/finiteloop/truss](https://github.com/finiteloop/truss)

### 16. [firenook-dev/firenook](https://github.com/firenook-dev/firenook)

A faster drop-in replacement for the Firebase Local Emulator Suite: keep your firebase.json, SDKs and ports, and get 40× faster writes, 1…

⭐ Stars: 112  
💻 Language: Rust  
🔗 [github.com/firenook-dev/firenook](https://github.com/firenook-dev/firenook)

### 17. [golang/go](https://github.com/golang/go)

The Go programming language

⭐ Stars: 139.8k  
💻 Language: Go  
🔗 [github.com/golang/go](https://github.com/golang/go)

### 18. [ivankovic/omnidiff](https://github.com/ivankovic/omnidiff)

Fast, robust, accurate diffing

⭐ Stars: 1.6k  
💻 Language: Rust  
🔗 [github.com/ivankovic/omnidiff](https://github.com/ivankovic/omnidiff)

### 19. [jdx/mise](https://github.com/jdx/mise)

dev tools, env vars, task runner

⭐ Stars: 36.7k  
💻 Language: Rust  
🔗 [github.com/jdx/mise](https://github.com/jdx/mise)

### 20. [libracoder/kiri](https://github.com/libracoder/kiri)

A small, fast container runtime for macOS, Windows and Linux with free Ngrok alternative

⭐ Stars: 15.5k  
💻 Language: Rust  
🔗 [github.com/libracoder/kiri](https://github.com/libracoder/kiri)

### 21. [llvm/llvm-project](https://github.com/llvm/llvm-project)

The LLVM Project is a collection of modular and reusable compiler and toolchain technologies.

⭐ Stars: 41.7k  
💻 Language: LLVM  
🔗 [github.com/llvm/llvm-project](https://github.com/llvm/llvm-project)

### 22. [makepad/relax](https://github.com/makepad/relax)

Relax Rust JIT

⭐ Stars: 711  
💻 Language: Rust  
🔗 [github.com/makepad/relax](https://github.com/makepad/relax)

### 23. [matheuzgomes/gawain](https://github.com/matheuzgomes/gawain)

Every Python type declared, every covenant kept.

⭐ Stars: 52  
💻 Language: Rust  
🔗 [github.com/matheuzgomes/gawain](https://github.com/matheuzgomes/gawain)

### 24. [microsoft/typescript](https://github.com/microsoft/typescript)

TypeScript is a superset of JavaScript that compiles to clean JavaScript output.

⭐ Stars: 112k  
💻 Language: Go  
🔗 [github.com/microsoft/typescript](https://github.com/microsoft/typescript)

### 25. [nixos/nixpkgs](https://github.com/nixos/nixpkgs)

Nix Packages collection & NixOS

⭐ Stars: 27k  
💻 Language: Nix  
🔗 [github.com/nixos/nixpkgs](https://github.com/nixos/nixpkgs)

### 26. [nodejs/node](https://github.com/nodejs/node)

Node.js JavaScript runtime ✨🐢🚀✨

⭐ Stars: 123.9k  
💻 Language: JavaScript  
🔗 [github.com/nodejs/node](https://github.com/nodejs/node)

### 27. [oven-sh/bun](https://github.com/oven-sh/bun)

Incredibly fast JavaScript runtime, bundler, test runner, and package manager – all in one

⭐ Stars: 97.2k  
💻 Language: Rust  
🔗 [github.com/oven-sh/bun](https://github.com/oven-sh/bun)

### 28. [pithings/unkernel](https://github.com/pithings/unkernel)

A real Linux kernel, compiled to WebAssembly. It boots to a shell in less than a second.

⭐ Stars: 5.8k  
💻 Language: TypeScript  
🔗 [github.com/pithings/unkernel](https://github.com/pithings/unkernel)

### 29. [praveenperera/warpspec](https://github.com/praveenperera/warpspec)

Early alpha GPU and multi-core CPU explicit-state model checker for TLA+, compiled from spec to Rust and PTX

⭐ Stars: 23  
💻 Language: Rust  
🔗 [github.com/praveenperera/warpspec](https://github.com/praveenperera/warpspec)

### 30. [python/cpython](https://github.com/python/cpython)

The Python programming language

⭐ Stars: 78.3k  
💻 Language: Python  
🔗 [github.com/python/cpython](https://github.com/python/cpython)

### 31. [rauchg/xeet](https://github.com/rauchg/xeet)

X posts rendered to PNG without a browser, in safe Rust and WebAssembly.

⭐ Stars: 158  
💻 Language: JavaScript  
🔗 [github.com/rauchg/xeet](https://github.com/rauchg/xeet)

### 32. [rivet-dev/open-orange](https://github.com/rivet-dev/open-orange)

Run Cloudflare Workers and Durable Objects unchanged on AWS, GCP, Azure or your own servers.

⭐ Stars: 907  
💻 Language: TypeScript  
🔗 [github.com/rivet-dev/open-orange](https://github.com/rivet-dev/open-orange)

### 33. [rust-lang/rust](https://github.com/rust-lang/rust)

Empowering everyone to build reliable and efficient software.

⭐ Stars: 122.6k  
💻 Language: Rust  
🔗 [github.com/rust-lang/rust](https://github.com/rust-lang/rust)

### 34. [scarletkc/colab-playground](https://github.com/scarletkc/colab-playground)

A desktop app for the Google Colab CLI: accounts, GPU sessions with cost guards, port forwarding and plugins.

⭐ Stars: 627  
💻 Language: Rust  
🔗 [github.com/scarletkc/colab-playground](https://github.com/scarletkc/colab-playground)

### 35. [springcraft-ai/springrep](https://github.com/springcraft-ai/springrep)

An exact B-rep geometry kernel in Rust

⭐ Stars: 93  
💻 Language: Rust  
🔗 [github.com/springcraft-ai/springrep](https://github.com/springcraft-ai/springrep)

### 36. [staryone/motlab](https://github.com/staryone/motlab)

Video as code: canvas scenes rendered with WebCodecs in headless Chrome, a review viewer, and agent skills that build the video from your…

⭐ Stars: 674  
💻 Language: JavaScript  
🔗 [github.com/staryone/motlab](https://github.com/staryone/motlab)

### 37. [tractordev/webframe](https://github.com/tractordev/webframe)

Run a web page like a program

⭐ Stars: 296  
💻 Language: Go  
🔗 [github.com/tractordev/webframe](https://github.com/tractordev/webframe)

### 38. [tree-sitter/tree-sitter](https://github.com/tree-sitter/tree-sitter)

An incremental parsing system for programming tools

⭐ Stars: 27.7k  
💻 Language: Rust  
🔗 [github.com/tree-sitter/tree-sitter](https://github.com/tree-sitter/tree-sitter)

### 39. [Weft-Rust/Weft](https://github.com/Weft-Rust/Weft)

Voxel sandbox engine in Rust and Vulkan where the base game is itself a mod built only on the public SDK. *(vault note)* *(renamed from vortexso4/weft)*

⭐ Stars: 404  
💻 Language: Rust  
🔗 [github.com/Weft-Rust/Weft](https://github.com/Weft-Rust/Weft)

### 40. [webassembly/spec](https://github.com/webassembly/spec)

WebAssembly specification, reference interpreter, and test suite.

⭐ Stars: 3.5k  
💻 Language: WebAssembly  
🔗 [github.com/webassembly/spec](https://github.com/webassembly/spec)

### 41. [ziglang/zig](https://github.com/ziglang/zig)

Moved to Codeberg

⭐ Stars: 43.5k  
💻 Language: Zig  
🔗 [github.com/ziglang/zig](https://github.com/ziglang/zig)


---

## 🌐 Web development and application frameworks

Web development and application frameworks.

### 1. [antfu/img-auto-parallax](https://github.com/antfu/img-auto-parallax)

An \<img\> drop-in WebComponent that brings any photo to life with depth and parallax effects, right on the device.

⭐ Stars: 751  
💻 Language: TypeScript  
🔗 [github.com/antfu/img-auto-parallax](https://github.com/antfu/img-auto-parallax)

### 2. [bigskysoftware/htmx](https://github.com/bigskysoftware/htmx)

\</\> htmx - high power tools for HTML

⭐ Stars: 49.7k  
💻 Language: JavaScript  
🔗 [github.com/bigskysoftware/htmx](https://github.com/bigskysoftware/htmx)

### 3. [django/django](https://github.com/django/django)

The Web framework for perfectionists with deadlines.

⭐ Stars: 91.6k  
💻 Language: Python  
🔗 [github.com/django/django](https://github.com/django/django)

### 4. [electron/electron](https://github.com/electron/electron)

:electron: Build cross-platform desktop apps with JavaScript, HTML, and CSS

⭐ Stars: 124.3k  
💻 Language: C++  
🔗 [github.com/electron/electron](https://github.com/electron/electron)

### 5. [fastapi/fastapi](https://github.com/fastapi/fastapi)

FastAPI framework, high performance, easy to learn, fast to code, ready for production

⭐ Stars: 105.2k  
💻 Language: Python  
🔗 [github.com/fastapi/fastapi](https://github.com/fastapi/fastapi)

### 6. [flutter/flutter](https://github.com/flutter/flutter)

Flutter makes it easy and fast to build beautiful apps for mobile and beyond

⭐ Stars: 181.6k  
💻 Language: Dart  
🔗 [github.com/flutter/flutter](https://github.com/flutter/flutter)

### 7. [gohugoio/hugo](https://github.com/gohugoio/hugo)

The world’s fastest framework for building websites.

⭐ Stars: 90.6k  
💻 Language: Go  
🔗 [github.com/gohugoio/hugo](https://github.com/gohugoio/hugo)

### 8. [honojs/hono](https://github.com/honojs/hono)

Web framework built on Web Standards

⭐ Stars: 33.2k  
💻 Language: TypeScript  
🔗 [github.com/honojs/hono](https://github.com/honojs/hono)

### 9. [humpalumps/ultra-water](https://github.com/humpalumps/ultra-water)

Real-time FFT ocean renderer for three.js (WebGL2): shore breakers, foam, caustics, underwater rendering and buoyancy at 170–300 fps

⭐ Stars: 697  
💻 Language: JavaScript  
🔗 [github.com/humpalumps/ultra-water](https://github.com/humpalumps/ultra-water)

### 10. [laravel/framework](https://github.com/laravel/framework)

Laravel is a web application framework with expressive, elegant syntax.

⭐ Stars: 35.3k  
💻 Language: PHP  
🔗 [github.com/laravel/framework](https://github.com/laravel/framework)

### 11. [livliv-dev/player](https://github.com/livliv-dev/player)

A lightweight 2.5D character player for the web, with lip sync and webcam face tracking.

⭐ Stars: 1.7k  
💻 Language: TypeScript  
🔗 [github.com/livliv-dev/player](https://github.com/livliv-dev/player)

### 12. [meshy-dev/threert](https://github.com/meshy-dev/threert)

Hardware ray-traced three.js: a real-time path tracer behind a three.js-style API. Rust + wgpu engine, TypeScript scene and gameplay pack…

⭐ Stars: 795  
💻 Language: Rust  
🔗 [github.com/meshy-dev/threert](https://github.com/meshy-dev/threert)

### 13. [opencoredev/islandcn](https://github.com/opencoredev/islandcn)

The open-source Dynamic Island for React, installed with shadcn.

⭐ Stars: 877  
💻 Language: TypeScript  
🔗 [github.com/opencoredev/islandcn](https://github.com/opencoredev/islandcn)

### 14. [r44vc0rp/dashsplat](https://github.com/r44vc0rp/dashsplat)

Turn a car's dashcam footage into a 3D world you can drive through again: Gaussian splats, a 1 cm road atlas, tracked vehicles and a diff…

⭐ Stars: 411  
💻 Language: Python  
🔗 [github.com/r44vc0rp/dashsplat](https://github.com/r44vc0rp/dashsplat)

### 15. [rails/rails](https://github.com/rails/rails)

Ruby on Rails

⭐ Stars: 59.2k  
💻 Language: Ruby  
🔗 [github.com/rails/rails](https://github.com/rails/rails)

### 16. [react/react](https://github.com/react/react)

The library for web and native user interfaces.

⭐ Stars: 252.8k  
💻 Language: JavaScript  
🔗 [github.com/react/react](https://github.com/react/react)

### 17. [shadcn-ui/ui](https://github.com/shadcn-ui/ui)

Composable, accessible components with thoughtful defaults. Build your own component library with code you can customize, extend, and mak…

⭐ Stars: 129.8k  
💻 Language: TypeScript  
🔗 [github.com/shadcn-ui/ui](https://github.com/shadcn-ui/ui)

### 18. [sveltejs/svelte](https://github.com/sveltejs/svelte)

web development for the rest of us

⭐ Stars: 90.2k  
💻 Language: JavaScript  
🔗 [github.com/sveltejs/svelte](https://github.com/sveltejs/svelte)

### 19. [tailwindlabs/tailwindcss](https://github.com/tailwindlabs/tailwindcss)

A utility-first CSS framework for rapid UI development.

⭐ Stars: 99.1k  
💻 Language: TypeScript  
🔗 [github.com/tailwindlabs/tailwindcss](https://github.com/tailwindlabs/tailwindcss)

### 20. [tauri-apps/tauri](https://github.com/tauri-apps/tauri)

Build smaller, faster, and more secure desktop and mobile applications with a web frontend.

⭐ Stars: 113.5k  
💻 Language: Rust  
🔗 [github.com/tauri-apps/tauri](https://github.com/tauri-apps/tauri)

### 21. [vercel/ai](https://github.com/vercel/ai)

The AI Toolkit for TypeScript. From the creators of Next.js, the AI SDK is a free open-source library for building AI-powered application…

⭐ Stars: 28.3k  
💻 Language: TypeScript  
🔗 [github.com/vercel/ai](https://github.com/vercel/ai)

### 22. [vercel/next.js](https://github.com/vercel/next.js)

The React Framework

⭐ Stars: 143.9k  
💻 Language: JavaScript  
🔗 [github.com/vercel/next.js](https://github.com/vercel/next.js)

### 23. [vitejs/vite](https://github.com/vitejs/vite)

Next generation frontend tooling. It's fast!

⭐ Stars: 84.3k  
💻 Language: TypeScript  
🔗 [github.com/vitejs/vite](https://github.com/vitejs/vite)

### 24. [vuejs/core](https://github.com/vuejs/core)

🖖 Vue.js is a progressive, incrementally-adoptable JavaScript framework for building UI on the web.

⭐ Stars: 55.3k  
💻 Language: TypeScript  
🔗 [github.com/vuejs/core](https://github.com/vuejs/core)

### 25. [wesbos/3d-model-anything](https://github.com/wesbos/3d-model-anything)

Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explore them in a browser.

⭐ Stars: 3.2k  
💻 Language: Swift  
🔗 [github.com/wesbos/3d-model-anything](https://github.com/wesbos/3d-model-anything)

### 26. [wevm/ondine](https://github.com/wevm/ondine)

Fast and simple diagrams.

⭐ Stars: 456  
💻 Language: Rust  
🔗 [github.com/wevm/ondine](https://github.com/wevm/ondine)

### 27. [withastro/astro](https://github.com/withastro/astro)

The web framework for content-driven websites.

⭐ Stars: 64.4k  
💻 Language: TypeScript  
🔗 [github.com/withastro/astro](https://github.com/withastro/astro)


---

## 🏠 Self-hosted applications and infrastructure

Self-hosted applications and infrastructure you can run yourself.

### 1. [adguardteam/adguardhome](https://github.com/adguardteam/adguardhome)

Network-wide ads & trackers blocking DNS server

⭐ Stars: 39k  
💻 Language: TypeScript  
🔗 [github.com/adguardteam/adguardhome](https://github.com/adguardteam/adguardhome)

### 2. [caddyserver/caddy](https://github.com/caddyserver/caddy)

Fast and extensible multi-platform HTTP/1-2-3 web server with automatic HTTPS

⭐ Stars: 79.9k  
💻 Language: Go  
🔗 [github.com/caddyserver/caddy](https://github.com/caddyserver/caddy)

### 3. [coollabsio/coolify](https://github.com/coollabsio/coolify)

An open-source, self-hostable PaaS alternative to Vercel, Heroku & Netlify that lets you easily deploy static sites, databases, full-stac…

⭐ Stars: 67.5k  
💻 Language: PHP  
🔗 [github.com/coollabsio/coolify](https://github.com/coollabsio/coolify)

### 4. [dokku/dokku](https://github.com/dokku/dokku)

A docker-powered PaaS that helps you build and manage the lifecycle of applications

⭐ Stars: 32.2k  
💻 Language: Go  
🔗 [github.com/dokku/dokku](https://github.com/dokku/dokku)

### 5. [egoist/tinytraffic](https://github.com/egoist/tinytraffic)

self-host web analytics in a single binary

⭐ Stars: 248  
💻 Language: Go  
🔗 [github.com/egoist/tinytraffic](https://github.com/egoist/tinytraffic)

### 6. [freshrss/freshrss](https://github.com/freshrss/freshrss)

A free, self-hostable news aggregator…

⭐ Stars: 16.7k  
💻 Language: PHP  
🔗 [github.com/freshrss/freshrss](https://github.com/freshrss/freshrss)

### 7. [fzakaria/tabernetes](https://github.com/fzakaria/tabernetes)

A Kubernetes cluster whose nodes are browser tabs

⭐ Stars: 345  
💻 Language: Go  
🔗 [github.com/fzakaria/tabernetes](https://github.com/fzakaria/tabernetes)

### 8. [goauthentik/authentik](https://github.com/goauthentik/authentik)

The authentication glue you need.

⭐ Stars: 26.6k  
💻 Language: Python  
🔗 [github.com/goauthentik/authentik](https://github.com/goauthentik/authentik)

### 9. [holyarrs/holyarrs](https://github.com/holyarrs/holyarrs)

One self-hosted app for your shows, movies and music.

⭐ Stars: 3.2k  
💻 Language: Go  
🔗 [github.com/holyarrs/holyarrs](https://github.com/holyarrs/holyarrs)

### 10. [immich-app/immich](https://github.com/immich-app/immich)

High performance self-hosted photo and video management solution.

⭐ Stars: 120.7k  
💻 Language: TypeScript  
🔗 [github.com/immich-app/immich](https://github.com/immich-app/immich)

### 11. [jakobhviid/verso](https://github.com/jakobhviid/verso)

Verso for Immich: a native app for your Immich library on the iPhone, the iPad, the Apple TV, the Mac and Linux, with phone backup and th…

⭐ Stars: 85  
💻 Language: Swift  
🔗 [github.com/jakobhviid/verso](https://github.com/jakobhviid/verso)

### 12. [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin)

The Free Software Media System - Server Backend & API

⭐ Stars: 60k  
💻 Language: C#  
🔗 [github.com/jellyfin/jellyfin](https://github.com/jellyfin/jellyfin)

### 13. [k3s-io/k3s](https://github.com/k3s-io/k3s)

Lightweight Kubernetes

⭐ Stars: 34.6k  
💻 Language: Go  
🔗 [github.com/k3s-io/k3s](https://github.com/k3s-io/k3s)

### 14. [keycloak/keycloak](https://github.com/keycloak/keycloak)

Open Source Identity and Access Management For Modern Applications and Services

⭐ Stars: 38.2k  
💻 Language: Java  
🔗 [github.com/keycloak/keycloak](https://github.com/keycloak/keycloak)

### 15. [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes)

Production-Grade Container Scheduling and Management

⭐ Stars: 129.3k  
💻 Language: Go  
🔗 [github.com/kubernetes/kubernetes](https://github.com/kubernetes/kubernetes)

### 16. [lonewolf-im/lonewolf](https://github.com/lonewolf-im/lonewolf)

XMPP with teeth 🐺

⭐ Stars: 128  
💻 Language: Rust  
🔗 [github.com/lonewolf-im/lonewolf](https://github.com/lonewolf-im/lonewolf)

### 17. [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma)

A fancy self-hosted monitoring tool

⭐ Stars: 95.1k  
💻 Language: JavaScript  
🔗 [github.com/louislam/uptime-kuma](https://github.com/louislam/uptime-kuma)

### 18. [miniflux/v2](https://github.com/miniflux/v2)

Minimalist and opinionated feed reader

⭐ Stars: 10k  
💻 Language: Go  
🔗 [github.com/miniflux/v2](https://github.com/miniflux/v2)

### 19. [nextcloud/server](https://github.com/nextcloud/server)

☁️ Nextcloud server, a safe home for all your data

⭐ Stars: 37.7k  
💻 Language: PHP  
🔗 [github.com/nextcloud/server](https://github.com/nextcloud/server)

### 20. [nginx/nginx](https://github.com/nginx/nginx)

The official NGINX Open Source repository.

⭐ Stars: 34.2k  
💻 Language: C  
🔗 [github.com/nginx/nginx](https://github.com/nginx/nginx)

### 21. [ngxson/esp32-usb-to-airprint](https://github.com/ngxson/esp32-usb-to-airprint)

Add AirPrint / AirScan support to your old printer, using just a cheap ESP32-S3

⭐ Stars: 368  
💻 Language: C  
🔗 [github.com/ngxson/esp32-usb-to-airprint](https://github.com/ngxson/esp32-usb-to-airprint)

### 22. [nitrosend/nitromta](https://github.com/nitrosend/nitromta)

The open-source Amazon SES replacement. Built in Rust.

⭐ Stars: 127  
💻 Language: Rust  
🔗 [github.com/nitrosend/nitromta](https://github.com/nitrosend/nitromta)

### 23. [opentodoapp/opentodo](https://github.com/opentodoapp/opentodo)

Your tasks, your server. An open-source, local-first task manager you can host yourself. Everything you expect from a commercial task app…

⭐ Stars: 997  
💻 Language: TypeScript  
🔗 [github.com/opentodoapp/opentodo](https://github.com/opentodoapp/opentodo)

### 24. [opentofu/opentofu](https://github.com/opentofu/opentofu)

OpenTofu lets you declaratively manage your cloud infrastructure.

⭐ Stars: 31.1k  
💻 Language: Go  
🔗 [github.com/opentofu/opentofu](https://github.com/opentofu/opentofu)

### 25. [oxydizer/rediwm](https://github.com/oxydizer/rediwm)

RediWM is a Wayland compositor written in Zig (OpenGL ES) that includes everything in one process

⭐ Stars: 258  
💻 Language: Zig  
🔗 [github.com/oxydizer/rediwm](https://github.com/oxydizer/rediwm)

### 26. [paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)

A community-supported supercharged document management system: scan, index and archive all your documents

⭐ Stars: 48.9k  
💻 Language: Python  
🔗 [github.com/paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)

### 27. [pi-hole/pi-hole](https://github.com/pi-hole/pi-hole)

A black hole for Internet advertisements

⭐ Stars: 62.3k  
💻 Language: Shell  
🔗 [github.com/pi-hole/pi-hole](https://github.com/pi-hole/pi-hole)

### 28. [portainer/portainer](https://github.com/portainer/portainer)

Making Docker and Kubernetes management easy.

⭐ Stars: 38.9k  
💻 Language: TypeScript  
🔗 [github.com/portainer/portainer](https://github.com/portainer/portainer)

### 29. [prusa3d/prusa-connect](https://github.com/prusa3d/prusa-connect)

Prusa Connect: a local server for your printers

⭐ Stars: 345  
💻 Language: Go  
🔗 [github.com/prusa3d/prusa-connect](https://github.com/prusa3d/prusa-connect)

### 30. [reason-machines/aspen](https://github.com/reason-machines/aspen)

A self-hostable Git server for agent-scale traffic: packs in object storage, per-branch history in Postgres. Pre-alpha.

⭐ Stars: 138  
💻 Language: Rust  
🔗 [github.com/reason-machines/aspen](https://github.com/reason-machines/aspen)

### 31. [rolottr/bambu-bar](https://github.com/rolottr/bambu-bar)

Native macOS, Windows & Linux (GNOME, KDE Plasma, Omarchy) menu bar & tray monitor for Bambu Lab 3D printers: progress, floating camera,…

⭐ Stars: 252  
💻 Language: C#  
🔗 [github.com/rolottr/bambu-bar](https://github.com/rolottr/bambu-bar)

### 32. [serveroshq/panel](https://github.com/serveroshq/panel)

The open source ServerOS panel: one place to run the Linux servers you already own.

⭐ Stars: 1.3k  
💻 Language: PHP  
🔗 [github.com/serveroshq/panel](https://github.com/serveroshq/panel)

### 33. [sol1560/captae](https://github.com/sol1560/captae)

Local media downloader and library for macOS, Windows and Linux, with a browser extension and an MCP server for AI assistants

⭐ Stars: 1.8k  
💻 Language: Rust  
🔗 [github.com/sol1560/captae](https://github.com/sol1560/captae)

### 34. [sqlpxc/airhand](https://github.com/sqlpxc/airhand)

High-performance, low-latency remote desktop QUIC transport · hardware encoding and decoding · up to 120 fps Windows · macOS · Linux · An…

⭐ Stars: 2.2k  
💻 Language: Rust  
🔗 [github.com/sqlpxc/airhand](https://github.com/sqlpxc/airhand)

### 35. [traefik/traefik](https://github.com/traefik/traefik)

The Cloud Native Application Proxy

⭐ Stars: 65.9k  
💻 Language: Go  
🔗 [github.com/traefik/traefik](https://github.com/traefik/traefik)


---

## 🔍 Observability, testing, and debugging

Observability, testing, and debugging tools.

### 1. [arize-ai/phoenix](https://github.com/arize-ai/phoenix)

AI Observability & Evaluation

⭐ Stars: 12.5k  
💻 Language: Python  
🔗 [github.com/arize-ai/phoenix](https://github.com/arize-ai/phoenix)

### 2. [brendangregg/flamegraph](https://github.com/brendangregg/flamegraph)

Stack trace visualizer

⭐ Stars: 19.9k  
💻 Language: Perl  
🔗 [github.com/brendangregg/flamegraph](https://github.com/brendangregg/flamegraph)

### 3. [confident-ai/deepeval](https://github.com/confident-ai/deepeval)

The LLM Evaluation Framework

⭐ Stars: 19.9k  
💻 Language: Python  
🔗 [github.com/confident-ai/deepeval](https://github.com/confident-ai/deepeval)

### 4. [getsentry/sentry](https://github.com/getsentry/sentry)

Developer-first error tracking and performance monitoring

⭐ Stars: 45.9k  
💻 Language: Python  
🔗 [github.com/getsentry/sentry](https://github.com/getsentry/sentry)

### 5. [grafana/grafana](https://github.com/grafana/grafana)

The open and composable observability and data visualization platform. Visualize metrics, logs, and traces from multiple sources like Pro…

⭐ Stars: 78.4k  
💻 Language: Go  
🔗 [github.com/grafana/grafana](https://github.com/grafana/grafana)

### 6. [grafana/k6](https://github.com/grafana/k6)

A modern load testing tool, using Go and JavaScript

⭐ Stars: 32.5k  
💻 Language: Go  
🔗 [github.com/grafana/k6](https://github.com/grafana/k6)

### 7. [grafana/loki](https://github.com/grafana/loki)

Like Prometheus, but for logs.

⭐ Stars: 29.3k  
💻 Language: Go  
🔗 [github.com/grafana/loki](https://github.com/grafana/loki)

### 8. [iovisor/bcc](https://github.com/iovisor/bcc)

BCC - Tools for BPF-based Linux IO analysis, networking, monitoring, and more

⭐ Stars: 22.8k  
💻 Language: C  
🔗 [github.com/iovisor/bcc](https://github.com/iovisor/bcc)

### 9. [jaegertracing/jaeger](https://github.com/jaegertracing/jaeger)

CNCF Jaeger, a Distributed Tracing Platform

⭐ Stars: 23.5k  
💻 Language: Go  
🔗 [github.com/jaegertracing/jaeger](https://github.com/jaegertracing/jaeger)

### 10. [langfuse/langfuse](https://github.com/langfuse/langfuse)

🪢 Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, built on OpenTelemetry. One o…

⭐ Stars: 38.1k  
💻 Language: TypeScript  
🔗 [github.com/langfuse/langfuse](https://github.com/langfuse/langfuse)

### 11. [michidk/sidebyside](https://github.com/michidk/sidebyside)

Open one URL in Firefox, Chromium, Epiphany and more side by side, each a real browser in its own Linux VM running in WebAssembly in your…

⭐ Stars: 145  
💻 Language: TypeScript  
🔗 [github.com/michidk/sidebyside](https://github.com/michidk/sidebyside)

### 12. [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector)

OpenTelemetry Collector

⭐ Stars: 7.8k  
💻 Language: Go  
🔗 [github.com/open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector)

### 13. [prometheus/prometheus](https://github.com/prometheus/prometheus)

The Prometheus monitoring system and time series database.

⭐ Stars: 68.1k  
💻 Language: Go  
🔗 [github.com/prometheus/prometheus](https://github.com/prometheus/prometheus)

### 14. [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)

Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance of GPT, Claude, Gemini, De…

⭐ Stars: 27.9k  
💻 Language: TypeScript  
🔗 [github.com/promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)

### 15. [pytest-dev/pytest](https://github.com/pytest-dev/pytest)

The pytest framework makes it easy to write small tests, yet scales to support complex functional testing

⭐ Stars: 14.8k  
💻 Language: Python  
🔗 [github.com/pytest-dev/pytest](https://github.com/pytest-dev/pytest)

### 16. [replit/datacat](https://github.com/replit/datacat)

Self-hosted observability: metrics, logs, traces, dashboards and alerts. Stores data in PostgreSQL or ClickHouse. Accepts OpenTelemetry d…

⭐ Stars: 635  
💻 Language: TypeScript  
🔗 [github.com/replit/datacat](https://github.com/replit/datacat)

### 17. [rr-debugger/rr](https://github.com/rr-debugger/rr)

Record and Replay Framework

⭐ Stars: 10.8k  
💻 Language: C++  
🔗 [github.com/rr-debugger/rr](https://github.com/rr-debugger/rr)

### 18. [shanselman/gputaskman](https://github.com/shanselman/gputaskman)

A GPU task manager for Windows, Linux, and WSL: per-process VRAM, GPU activity, and LLM model/KV-cache insights for NVIDIA, AMD, and Inte…

⭐ Stars: 4k  
💻 Language: Python  
🔗 [github.com/shanselman/gputaskman](https://github.com/shanselman/gputaskman)

### 19. [signoz/signoz](https://github.com/signoz/signoz)

SigNoz is an open-source, OpenTelemetry-native observability platform for your team and their AI agents. Get logs, metrics, and traces in…

⭐ Stars: 32.8k  
💻 Language: TypeScript  
🔗 [github.com/signoz/signoz](https://github.com/signoz/signoz)

### 20. [tracer-cloud/opensre](https://github.com/tracer-cloud/opensre)

The open-source agent for CI/CD reliability.

⭐ Stars: 17.6k  
💻 Language: Python  
🔗 [github.com/tracer-cloud/opensre](https://github.com/tracer-cloud/opensre)

### 21. [victoriametrics/victoriametrics](https://github.com/victoriametrics/victoriametrics)

VictoriaMetrics: fast, cost-effective monitoring solution and time series database

⭐ Stars: 18.3k  
💻 Language: Go  
🔗 [github.com/victoriametrics/victoriametrics](https://github.com/victoriametrics/victoriametrics)

### 22. [vitest-dev/vitest](https://github.com/vitest-dev/vitest)

Next generation testing framework powered by Vite.

⭐ Stars: 17.6k  
💻 Language: TypeScript  
🔗 [github.com/vitest-dev/vitest](https://github.com/vitest-dev/vitest)

### 23. [winnin/farol](https://github.com/winnin/farol)

Know the risk of merging a pull request, and where it lives. Free, open-source CLI and GitHub Action: after your AI review, farol shows t…

⭐ Stars: 190  
💻 Language: TypeScript  
🔗 [github.com/winnin/farol](https://github.com/winnin/farol)


---

## 📊 Data engineering and analytics

Data engineering, pipelines, and analytics.

### 1. [airbytehq/airbyte](https://github.com/airbytehq/airbyte)

Open-source data movement for ELT pipelines and AI agents — from APIs, databases & files to warehouses, lakes, and AI applications. Both…

⭐ Stars: 22.5k  
💻 Language: Python  
🔗 [github.com/airbytehq/airbyte](https://github.com/airbytehq/airbyte)

### 2. [apache/arrow](https://github.com/apache/arrow)

Apache Arrow is the universal columnar format and multi-language toolbox for fast data interchange and in-memory analytics

⭐ Stars: 17.4k  
💻 Language: C++  
🔗 [github.com/apache/arrow](https://github.com/apache/arrow)

### 3. [apache/iceberg](https://github.com/apache/iceberg)

Apache Iceberg

⭐ Stars: 9.5k  
💻 Language: Java  
🔗 [github.com/apache/iceberg](https://github.com/apache/iceberg)

### 4. [apache/spark](https://github.com/apache/spark)

Apache Spark - A unified analytics engine for large-scale data processing

⭐ Stars: 44.7k  
💻 Language: Scala  
🔗 [github.com/apache/spark](https://github.com/apache/spark)

### 5. [apache/superset](https://github.com/apache/superset)

Apache Superset is a Data Visualization and Data Exploration Platform

⭐ Stars: 75.8k  
💻 Language: Python  
🔗 [github.com/apache/superset](https://github.com/apache/superset)

### 6. [birkskyum/manby](https://github.com/birkskyum/manby)

Builds vector tilesets from geographic features, like tippecanoe, several times faster

⭐ Stars: 79  
💻 Language: Rust  
🔗 [github.com/birkskyum/manby](https://github.com/birkskyum/manby)

### 7. [dagster-io/dagster](https://github.com/dagster-io/dagster)

An orchestration platform for the development, production, and observation of data assets.

⭐ Stars: 16.5k  
💻 Language: Python  
🔗 [github.com/dagster-io/dagster](https://github.com/dagster-io/dagster)

### 8. [dbt-labs/dbt](https://github.com/dbt-labs/dbt)

dbt enables data analysts and engineers to transform their data using the same practices that software engineers use to build applications.

⭐ Stars: 14.2k  
💻 Language: Rust  
🔗 [github.com/dbt-labs/dbt](https://github.com/dbt-labs/dbt)

### 9. [delta-io/delta](https://github.com/delta-io/delta)

An open-source storage framework that enables building a Lakehouse architecture with compute engines including Spark, PrestoDB, Flink, Tr…

⭐ Stars: 9.1k  
💻 Language: Scala  
🔗 [github.com/delta-io/delta](https://github.com/delta-io/delta)

### 10. [dlt-hub/dlt](https://github.com/dlt-hub/dlt)

data load tool (dlt) is an open source Python library that makes data loading easy 🛠️

⭐ Stars: 6.2k  
💻 Language: Python  
🔗 [github.com/dlt-hub/dlt](https://github.com/dlt-hub/dlt)

### 11. [evidence-dev/evidence](https://github.com/evidence-dev/evidence)

Business intelligence as code: build fast, interactive data visualizations in SQL and markdown

⭐ Stars: 7.2k  
💻 Language: TypeScript  
🔗 [github.com/evidence-dev/evidence](https://github.com/evidence-dev/evidence)

### 12. [fivetran/great_expectations](https://github.com/fivetran/great_expectations)

Always know what to expect from your data.

⭐ Stars: 12k  
💻 Language: Python  
🔗 [github.com/fivetran/great_expectations](https://github.com/fivetran/great_expectations)

### 13. [hugues31/duckpad](https://github.com/hugues31/duckpad)

The data transformation tool the open-source community deserves. Build visual DuckDB pipelines in SQL or Python and trace a result cell b…

⭐ Stars: 311  
💻 Language: Python  
🔗 [github.com/hugues31/duckpad](https://github.com/hugues31/duckpad)

### 14. [jupyter/notebook](https://github.com/jupyter/notebook)

Jupyter Interactive Notebook

⭐ Stars: 13.5k  
💻 Language: Jupyter Notebook  
🔗 [github.com/jupyter/notebook](https://github.com/jupyter/notebook)

### 15. [marimo-team/marimo](https://github.com/marimo-team/marimo)

A reactive notebook for Python — run reproducible experiments, query with SQL, execute as a script, deploy as an app, and version with gi…

⭐ Stars: 23.9k  
💻 Language: Python  
🔗 [github.com/marimo-team/marimo](https://github.com/marimo-team/marimo)

### 16. [metabase/metabase](https://github.com/metabase/metabase)

The easy-to-use open source Business Intelligence and Embedded Analytics tool that lets everyone work with data :bar\_chart:

⭐ Stars: 50.8k  
💻 Language: Clojure  
🔗 [github.com/metabase/metabase](https://github.com/metabase/metabase)

### 17. [pandas-dev/pandas](https://github.com/pandas-dev/pandas)

Flexible and powerful data analysis / manipulation library for Python, providing labeled data structures similar to R data.frame objects,…

⭐ Stars: 50.7k  
💻 Language: Python  
🔗 [github.com/pandas-dev/pandas](https://github.com/pandas-dev/pandas)

### 18. [pola-rs/polars](https://github.com/pola-rs/polars)

Extremely fast Query Engine for DataFrames, written in Rust

⭐ Stars: 40.7k  
💻 Language: Rust  
🔗 [github.com/pola-rs/polars](https://github.com/pola-rs/polars)

### 19. [streamlit/streamlit](https://github.com/streamlit/streamlit)

Streamlit — The agent-native framework for data apps and dashboards.

⭐ Stars: 46.6k  
💻 Language: Python  
🔗 [github.com/streamlit/streamlit](https://github.com/streamlit/streamlit)

### 20. [surendrapandar/minilytics](https://github.com/surendrapandar/minilytics)

Opensource Revenue-first analytics for indie hackers & solo founders

⭐ Stars: 847  
💻 Language: TypeScript  
🔗 [github.com/surendrapandar/minilytics](https://github.com/surendrapandar/minilytics)


---

## 🎓 Research tools, documentation, and learning resources

Research tools, documentation, and learning resources.

### 1. [archivebox/archivebox](https://github.com/archivebox/archivebox)

🗃 Open source self-hosted web archiving. Takes URLs/browser history/bookmarks/Pocket/Pinboard/etc., saves HTML, JS, PDFs, media, and more...

⭐ Stars: 29.1k  
💻 Language: Python  
🔗 [github.com/archivebox/archivebox](https://github.com/archivebox/archivebox)

### 2. [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher)

An autonomous agent that conducts deep research on any data using any LLM providers

⭐ Stars: 31k  
💻 Language: Python  
🔗 [github.com/assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher)

### 3. [axiommath/cfsg](https://github.com/axiommath/cfsg)

A Lean formalization of the Classification of Finite Simple Groups

⭐ Stars: 181  
💻 Language: Lean  
🔗 [github.com/axiommath/cfsg](https://github.com/axiommath/cfsg)

### 4. [dbreunig/nesformer](https://github.com/dbreunig/nesformer)

An NES CPU compiled into the weights of a stock Qwen3.5 model

⭐ Stars: 304  
💻 Language: Python  
🔗 [github.com/dbreunig/nesformer](https://github.com/dbreunig/nesformer)

### 5. [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer)

Learn how to design large-scale systems. Prep for the system design interview. Includes Anki flashcards.

⭐ Stars: 380.1k  
💻 Language: Python  
🔗 [github.com/donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer)

### 6. [meta/docusaurus](https://github.com/meta/docusaurus)

Easy to maintain open source documentation websites. *(renamed from facebook/docusaurus)*

⭐ Stars: 66.8k  
💻 Language: TypeScript  
🔗 [github.com/meta/docusaurus](https://github.com/meta/docusaurus)

### 7. [freecodecamp/freecodecamp](https://github.com/freecodecamp/freecodecamp)

freeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.

⭐ Stars: 459.9k  
💻 Language: TypeScript  
🔗 [github.com/freecodecamp/freecodecamp](https://github.com/freecodecamp/freecodecamp)

### 8. [fursoy/fursoy-cpu](https://github.com/fursoy/fursoy-cpu)

64-bit out-of-order superscalar RISC-V processor (RV64IMAFDV + Zba/Zbb) in SystemVerilog. Boots Linux 6.6.50 + BusyBox under Sv39 virtual…

⭐ Stars: 70  
💻 Language: C++  
🔗 [github.com/fursoy/fursoy-cpu](https://github.com/fursoy/fursoy-cpu)

### 9. [gildas-lormeau/singlefile](https://github.com/gildas-lormeau/singlefile)

Web Extension for saving a faithful copy of a complete web page in a single HTML file

⭐ Stars: 23.1k  
💻 Language: JavaScript  
🔗 [github.com/gildas-lormeau/singlefile](https://github.com/gildas-lormeau/singlefile)

### 10. [hybridrobotics/supermimic](https://github.com/hybridrobotics/supermimic)

Humanoid whole-body motion tracking with one differentiable world model.

⭐ Stars: 2.2k  
💻 Language: Python  
🔗 [github.com/hybridrobotics/supermimic](https://github.com/hybridrobotics/supermimic)

### 11. [ivarvong/lantern](https://github.com/ivarvong/lantern)

Animated, steppable code explainers. Zero-dependency TypeScript, SVG output, browser and Cloudflare Workers.

⭐ Stars: 252  
💻 Language: TypeScript  
🔗 [github.com/ivarvong/lantern](https://github.com/ivarvong/lantern)

### 12. [jgm/pandoc](https://github.com/jgm/pandoc)

Universal markup converter

⭐ Stars: 47.2k  
💻 Language: Haskell  
🔗 [github.com/jgm/pandoc](https://github.com/jgm/pandoc)

### 13. [jwasham/coding-interview-university](https://github.com/jwasham/coding-interview-university)

A complete computer science study plan to become a software engineer.

⭐ Stars: 365.3k  
💻 Language: Unknown  
🔗 [github.com/jwasham/coding-interview-university](https://github.com/jwasham/coding-interview-university)

### 14. [karpathy/nanogpt](https://github.com/karpathy/nanogpt)

The simplest, fastest repository for training/finetuning medium-sized GPTs.

⭐ Stars: 65.3k  
💻 Language: Python  
🔗 [github.com/karpathy/nanogpt](https://github.com/karpathy/nanogpt)

### 15. [lexifina/global-law](https://github.com/lexifina/global-law)

The world's law in git: any provision, any country, any date, and the law that wrote each word.

⭐ Stars: 2.4k  
💻 Language: HTML  
🔗 [github.com/lexifina/global-law](https://github.com/lexifina/global-law)

### 16. [linjiejim/ohmwork](https://github.com/linjiejim/ohmwork)

交互式电子电路学堂：用可以动手拨弄的仿真学电路

⭐ Stars: 1.2k  
💻 Language: TypeScript  
🔗 [github.com/linjiejim/ohmwork](https://github.com/linjiejim/ohmwork)

### 17. [mkdocs/mkdocs](https://github.com/mkdocs/mkdocs)

Project documentation with Markdown.

⭐ Stars: 22.6k  
💻 Language: Python  
🔗 [github.com/mkdocs/mkdocs](https://github.com/mkdocs/mkdocs)

### 18. [ossu/computer-science](https://github.com/ossu/computer-science)

🎓 Path to a free self-taught education in Computer Science!

⭐ Stars: 211.9k  
💻 Language: HTML  
🔗 [github.com/ossu/computer-science](https://github.com/ossu/computer-science)

### 19. [public-apis/public-apis](https://github.com/public-apis/public-apis)

A collective list of free APIs

⭐ Stars: 502.7k  
💻 Language: Python  
🔗 [github.com/public-apis/public-apis](https://github.com/public-apis/public-apis)

### 20. [rasbt/llms-from-scratch](https://github.com/rasbt/llms-from-scratch)

Implement a ChatGPT-like LLM in PyTorch from scratch, step by step

⭐ Stars: 109.5k  
💻 Language: Jupyter Notebook  
🔗 [github.com/rasbt/llms-from-scratch](https://github.com/rasbt/llms-from-scratch)

### 21. [rust-lang/mdbook](https://github.com/rust-lang/mdbook)

Create book from markdown files. Like Gitbook but implemented in Rust

⭐ Stars: 22.3k  
💻 Language: Rust  
🔗 [github.com/rust-lang/mdbook](https://github.com/rust-lang/mdbook)

### 22. [sindresorhus/awesome](https://github.com/sindresorhus/awesome)

😎 Awesome lists about all kinds of interesting topics \[NOTE: Pull requests are temporarily disabled until I have a chance to catch up wit…

⭐ Stars: 546.6k  
💻 Language: Unknown  
🔗 [github.com/sindresorhus/awesome](https://github.com/sindresorhus/awesome)

### 23. [skild-ai/steel](https://github.com/skild-ai/steel)

A lightweight, scaleable rigid-body physics solver

⭐ Stars: 297  
💻 Language: Python  
🔗 [github.com/skild-ai/steel](https://github.com/skild-ai/steel)

### 24. [squidfunk/mkdocs-material](https://github.com/squidfunk/mkdocs-material)

Documentation that simply works

⭐ Stars: 27.7k  
💻 Language: Python  
🔗 [github.com/squidfunk/mkdocs-material](https://github.com/squidfunk/mkdocs-material)

### 25. [stanford-oval/storm](https://github.com/stanford-oval/storm)

An LLM-powered knowledge curation system that researches a topic and generates a full-length report with citations.

⭐ Stars: 32k  
💻 Language: Python  
🔗 [github.com/stanford-oval/storm](https://github.com/stanford-oval/storm)

### 26. [tldr-pages/tldr](https://github.com/tldr-pages/tldr)

Collaborative cheatsheets for console commands 📚.

⭐ Stars: 64.3k  
💻 Language: Markdown  
🔗 [github.com/tldr-pages/tldr](https://github.com/tldr-pages/tldr)

### 27. [typst/typst](https://github.com/typst/typst)

A markup-based typesetting system that is powerful and easy to learn.

⭐ Stars: 57.7k  
💻 Language: Rust  
🔗 [github.com/typst/typst](https://github.com/typst/typst)

### 28. [vaibhaav-tiwari/deepseek-v3-jax](https://github.com/vaibhaav-tiwari/deepseek-v3-jax)

DeepSeek V3 (MLA, DeepSeekMoE, aux-loss-free balancing, MTP) in \~200 lines of pure JAX, trained on a MacBook Air.

⭐ Stars: 285  
💻 Language: Python  
🔗 [github.com/vaibhaav-tiwari/deepseek-v3-jax](https://github.com/vaibhaav-tiwari/deepseek-v3-jax)

### 29. [zotero/zotero](https://github.com/zotero/zotero)

Zotero is a free, easy-to-use tool to help you collect, organize, annotate, cite, and share your research sources.

⭐ Stars: 16.1k  
💻 Language: JavaScript  
🔗 [github.com/zotero/zotero](https://github.com/zotero/zotero)


---

## 🐚 Useful command-line tools and small utilities

Handy command-line tools and small utilities.

### 1. [ajeetdsouza/zoxide](https://github.com/ajeetdsouza/zoxide)

A smarter cd command. Supports all major shells.

⭐ Stars: 41k  
💻 Language: Rust  
🔗 [github.com/ajeetdsouza/zoxide](https://github.com/ajeetdsouza/zoxide)

### 2. [anomalyco/hex](https://github.com/anomalyco/hex)

Local voice dictation for mac, windows and linux

⭐ Stars: 9.5k  
💻 Language: Rust  
🔗 [github.com/anomalyco/hex](https://github.com/anomalyco/hex)

### 3. [anomalyco/hokum](https://github.com/anomalyco/hokum)

Notifications for Wayland that look like they belong on a computer from this decade. Drawn with Rune.

⭐ Stars: 263  
💻 Language: Rust  
🔗 [github.com/anomalyco/hokum](https://github.com/anomalyco/hokum)

### 4. [aristocratos/btop](https://github.com/aristocratos/btop)

A monitor of resources

⭐ Stars: 35.6k  
💻 Language: C++  
🔗 [github.com/aristocratos/btop](https://github.com/aristocratos/btop)

### 5. [arjun-ingole/hop](https://github.com/arjun-ingole/hop)

Install Linux next to Windows without a USB stick

⭐ Stars: 2.2k  
💻 Language: PowerShell  
🔗 [github.com/arjun-ingole/hop](https://github.com/arjun-ingole/hop)

### 6. [atuinsh/atuin](https://github.com/atuinsh/atuin)

✨ Shell history and AI agent sessions, searchable, resumable and synced across machines

⭐ Stars: 32.8k  
💻 Language: Rust  
🔗 [github.com/atuinsh/atuin](https://github.com/atuinsh/atuin)

### 7. [avaneesh-inamdar/stream-tube-desktop](https://github.com/avaneesh-inamdar/stream-tube-desktop)

Native YouTube client for Windows in Rust, with SponsorBlock, DeArrow and Return YouTube Dislike built in

⭐ Stars: 2.1k  
💻 Language: Rust  
🔗 [github.com/avaneesh-inamdar/stream-tube-desktop](https://github.com/avaneesh-inamdar/stream-tube-desktop)

### 8. [beautifulrem/tdl-next](https://github.com/beautifulrem/tdl-next)

A fast, resumable Telegram downloader, uploader and exporter, written in Rust. Command-line tool and full-screen TUI.

⭐ Stars: 1.8k  
💻 Language: Rust  
🔗 [github.com/beautifulrem/tdl-next](https://github.com/beautifulrem/tdl-next)

### 9. [brmmm3/zar-rs](https://github.com/brmmm3/zar-rs)

High-performance archive(r) written in Rust with lanuage bindings for C, C++, C\#, Go, Java, Python, Lua and node.js

⭐ Stars: 83  
💻 Language: Rust  
🔗 [github.com/brmmm3/zar-rs](https://github.com/brmmm3/zar-rs)

### 10. [burntsushi/ripgrep](https://github.com/burntsushi/ripgrep)

ripgrep recursively searches directories for a regex pattern while respecting your gitignore

⭐ Stars: 70.7k  
💻 Language: Rust  
🔗 [github.com/burntsushi/ripgrep](https://github.com/burntsushi/ripgrep)

### 11. [chanke17/kurocat](https://github.com/chanke17/kurocat)

KuroCat — Free open-source native desktop cat pet & OBS overlay (Bongo Cat alternative, Swift/C++, 802 KB)｜开源免费原生桌面萌猫（全平台 macOS·Win·Linux…

⭐ Stars: 979  
💻 Language: C++  
🔗 [github.com/chanke17/kurocat](https://github.com/chanke17/kurocat)

### 12. [charmbracelet/gum](https://github.com/charmbracelet/gum)

A tool for glamorous shell scripts 🎀

⭐ Stars: 24.8k  
💻 Language: Go  
🔗 [github.com/charmbracelet/gum](https://github.com/charmbracelet/gum)

### 13. [clementtsang/bottom](https://github.com/clementtsang/bottom)

Yet another cross-platform graphical process/system monitor.

⭐ Stars: 14.4k  
💻 Language: Rust  
🔗 [github.com/clementtsang/bottom](https://github.com/clementtsang/bottom)

### 14. [devicedaw/device](https://github.com/devicedaw/device)

A cross-platform digital audio workstation with a real-time C++ engine and a GPU-drawn Rust interface.

⭐ Stars: 258  
💻 Language: Rust  
🔗 [github.com/devicedaw/device](https://github.com/devicedaw/device)

### 15. [djyde/dalibre](https://github.com/djyde/dalibre)

A lightweight Calibre alternative

⭐ Stars: 433  
💻 Language: Go  
🔗 [github.com/djyde/dalibre](https://github.com/djyde/dalibre)

### 16. [eza-community/eza](https://github.com/eza-community/eza)

A modern alternative to ls

⭐ Stars: 24.2k  
💻 Language: Rust  
🔗 [github.com/eza-community/eza](https://github.com/eza-community/eza)

### 17. [ffmpeg/ffmpeg](https://github.com/ffmpeg/ffmpeg)

Mirror of https://git.ffmpeg.org/ffmpeg.git

⭐ Stars: 68.7k  
💻 Language: C  
🔗 [github.com/ffmpeg/ffmpeg](https://github.com/ffmpeg/ffmpeg)

### 18. [heydeer/slimdeer](https://github.com/heydeer/slimdeer)

Smaller images, same picture. Compress PNGs to PNG or WebP with automatic quality. PNG output is 8–12% smaller than TinyPNG at equal qual… *(renamed from heydeer/pngdeer)*

⭐ Stars: 600  
💻 Language: Rust  
🔗 [github.com/heydeer/slimdeer](https://github.com/heydeer/slimdeer)

### 19. [htop-dev/htop](https://github.com/htop-dev/htop)

htop - an interactive process viewer

⭐ Stars: 8.5k  
💻 Language: C  
🔗 [github.com/htop-dev/htop](https://github.com/htop-dev/htop)

### 20. [hugo-dz/spritefusion-sprite-normals](https://github.com/hugo-dz/spritefusion-sprite-normals)

A tool to generate normal maps from any sprite and animated sprite sheet.

⭐ Stars: 879  
💻 Language: Rust  
🔗 [github.com/hugo-dz/spritefusion-sprite-normals](https://github.com/hugo-dz/spritefusion-sprite-normals)

### 21. [iamajmeena/neonclipping](https://github.com/iamajmeena/neonclipping)

Paste a link, get captioned 9:16 clips in \~2 min. Free, local, open-source clipping engine (audio-first, YouTube captions, local LLM).

⭐ Stars: 3.2k  
💻 Language: Python  
🔗 [github.com/iamajmeena/neonclipping](https://github.com/iamajmeena/neonclipping)

### 22. [imagemagick/imagemagick](https://github.com/imagemagick/imagemagick)

ImageMagick is a free, open-source software suite for creating, editing, converting, and displaying images. It supports 200+ formats and…

⭐ Stars: 18k  
💻 Language: C  
🔗 [github.com/imagemagick/imagemagick](https://github.com/imagemagick/imagemagick)

### 23. [johncassil/dontallow](https://github.com/johncassil/dontallow)

Auto-dismiss the macOS 'Allow X to find devices on local networks?' prompt. Presses Don't Allow for you, zero CPU idle, survives reboots.

⭐ Stars: 100  
💻 Language: Swift  
🔗 [github.com/johncassil/dontallow](https://github.com/johncassil/dontallow)

### 24. [jqlang/jq](https://github.com/jqlang/jq)

Command-line JSON processor

⭐ Stars: 36.6k  
💻 Language: C  
🔗 [github.com/jqlang/jq](https://github.com/jqlang/jq)

### 25. [junegunn/fzf](https://github.com/junegunn/fzf)

:cherry\_blossom: A command-line fuzzy finder

⭐ Stars: 84.7k  
💻 Language: Go  
🔗 [github.com/junegunn/fzf](https://github.com/junegunn/fzf)

### 26. [justrach/nanolight](https://github.com/justrach/nanolight)

A ⌘Space launcher for the Mac, drawn by nanoui: apps, math, Google suggestions with results in the panel, Grok and X

⭐ Stars: 410  
💻 Language: Zig  
🔗 [github.com/justrach/nanolight](https://github.com/justrach/nanolight)

### 27. [koalaman/shellcheck](https://github.com/koalaman/shellcheck)

ShellCheck, a static analysis tool for shell scripts

⭐ Stars: 40.4k  
💻 Language: Haskell  
🔗 [github.com/koalaman/shellcheck](https://github.com/koalaman/shellcheck)

### 28. [krisgfx9/wireless-device-battery-monitor](https://github.com/krisgfx9/wireless-device-battery-monitor)

Windows 10/11 tray app showing battery levels of wireless mice, headsets, keyboards and controllers without vendor software. *(vault note)* *(repository unavailable (deleted, private, or inaccessible))*

⭐ Stars: Unavailable  
💻 Language: Unknown  
🔗 [github.com/krisgfx9/wireless-device-battery-monitor](https://github.com/krisgfx9/wireless-device-battery-monitor)

### 29. [lemxy/winrust](https://github.com/lemxy/winrust)

Windows shell replacement in Rust: taskbar, file manager, NTFS search, task manager, disk cleaner. One installer exe.

⭐ Stars: 2.1k  
💻 Language: Rust  
🔗 [github.com/lemxy/winrust](https://github.com/lemxy/winrust)

### 30. [lishuangqiang/mixbar](https://github.com/lishuangqiang/mixbar)

Per-app volume mixer for macOS — no driver, no account. Built on Core Audio Process Tap.

⭐ Stars: 367  
💻 Language: Swift  
🔗 [github.com/lishuangqiang/mixbar](https://github.com/lishuangqiang/mixbar)

### 31. [lonthq/overtone-captions](https://github.com/lonthq/overtone-captions)

Reliable transcription, with captions cut for every screen shape from one file. An open caption format, a video.js plugin with style pack…

⭐ Stars: 62  
💻 Language: TypeScript  
🔗 [github.com/lonthq/overtone-captions](https://github.com/lonthq/overtone-captions)

### 32. [mikefarah/yq](https://github.com/mikefarah/yq)

yq is a portable command-line YAML, JSON, XML, CSV, TOML, HCL and properties processor

⭐ Stars: 16.4k  
💻 Language: Go  
🔗 [github.com/mikefarah/yq](https://github.com/mikefarah/yq)

### 33. [obsproject/obs-studio](https://github.com/obsproject/obs-studio)

OBS Studio - Free and open source software for live streaming and screen recording

⭐ Stars: 80.4k  
💻 Language: C  
🔗 [github.com/obsproject/obs-studio](https://github.com/obsproject/obs-studio)

### 34. [os6/nospeaker](https://github.com/os6/nospeaker)

make your macbook's trackpad talk using its haptic motor

⭐ Stars: 2.1k  
💻 Language: Swift  
🔗 [github.com/os6/nospeaker](https://github.com/os6/nospeaker)

### 35. [sharkdp/bat](https://github.com/sharkdp/bat)

A cat(1) clone with wings.

⭐ Stars: 61.7k  
💻 Language: Rust  
🔗 [github.com/sharkdp/bat](https://github.com/sharkdp/bat)

### 36. [sharkdp/fd](https://github.com/sharkdp/fd)

A simple, fast and user-friendly alternative to 'find'

⭐ Stars: 45.4k  
💻 Language: Rust  
🔗 [github.com/sharkdp/fd](https://github.com/sharkdp/fd)

### 37. [sharkdp/hyperfine](https://github.com/sharkdp/hyperfine)

A command-line benchmarking tool

⭐ Stars: 29.4k  
💻 Language: Rust  
🔗 [github.com/sharkdp/hyperfine](https://github.com/sharkdp/hyperfine)

### 38. [simpsoka/zigzag](https://github.com/simpsoka/zigzag)

Free, open-source embroidery software for Mac and Windows. Turn SVG artwork into machine embroidery, edit stitches visually, and create d…

⭐ Stars: 1.3k  
💻 Language: Rust  
🔗 [github.com/simpsoka/zigzag](https://github.com/simpsoka/zigzag)

### 39. [starship/starship](https://github.com/starship/starship)

☄🌌️ The minimal, blazing-fast, and infinitely customizable prompt for any shell!

⭐ Stars: 61.1k  
💻 Language: Rust  
🔗 [github.com/starship/starship](https://github.com/starship/starship)

### 40. [tealdeer-rs/tealdeer](https://github.com/tealdeer-rs/tealdeer)

A very fast implementation of tldr in Rust.

⭐ Stars: 6.7k  
💻 Language: Rust  
🔗 [github.com/tealdeer-rs/tealdeer](https://github.com/tealdeer-rs/tealdeer)

### 41. [th0rgal/satmux](https://github.com/th0rgal/satmux)

Accelerate high-latency GEO inflight Wi-Fi via warm BBR TCP multiplexing + 1-RTT Ground-TLS + zlib (zero dependencies)

⭐ Stars: 1.4k  
💻 Language: Python  
🔗 [github.com/th0rgal/satmux](https://github.com/th0rgal/satmux)

### 42. [tmux/tmux](https://github.com/tmux/tmux)

tmux source code

⭐ Stars: 50.8k  
💻 Language: C  
🔗 [github.com/tmux/tmux](https://github.com/tmux/tmux)

### 43. [wquguru/cicada](https://github.com/wquguru/cicada)

知了 Cicada · 任何会议和直播的实时字幕、同声传译、AI 会议纪要，Mac、Windows、Linux、Android 免费开源。Live subtitles, interpreting and meeting notes for any call or strea…

⭐ Stars: 4.1k  
💻 Language: Swift  
🔗 [github.com/wquguru/cicada](https://github.com/wquguru/cicada)

### 44. [xampprocky/tokei](https://github.com/xampprocky/tokei)

Count your code, quickly.

⭐ Stars: 15.2k  
💻 Language: Rust  
🔗 [github.com/xampprocky/tokei](https://github.com/xampprocky/tokei)

### 45. [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp)

A feature-rich command-line audio/video downloader

⭐ Stars: 212.4k  
💻 Language: Python  
🔗 [github.com/yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp)

### 46. [zellij-org/zellij](https://github.com/zellij-org/zellij)

A terminal workspace with batteries included

⭐ Stars: 36.4k  
💻 Language: Rust  
🔗 [github.com/zellij-org/zellij](https://github.com/zellij-org/zellij)

### 47. [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip)

AutoClip｜The open-source OpusClip alternative — local-first AI clipping & MCP server, zero subscriptions. 一个链接，一键出片。开源 AI 视频剪辑桌面工具，将播客、访谈…

⭐ Stars: 21k  
💻 Language: Python  
🔗 [github.com/zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip)

### 48. [zigaowang/zigzag](https://github.com/zigaowang/zigzag)

Feels great. Weighs nothing. The lightweight browser for Mac.

⭐ Stars: 402  
💻 Language: Swift  
🔗 [github.com/zigaowang/zigzag](https://github.com/zigaowang/zigzag)


---

## 🗽 Digital independence and long-term personal infrastructure

Projects for digital independence and long-term personal infrastructure.

### 1. [anonaddy/anonaddy](https://github.com/anonaddy/anonaddy)

Anonymous email forwarding

⭐ Stars: 5k  
💻 Language: PHP  
🔗 [github.com/anonaddy/anonaddy](https://github.com/anonaddy/anonaddy)

### 2. [appflowy-io/appflowy](https://github.com/appflowy-io/appflowy)

Bring projects, wikis, and teams together with AI. AppFlowy is the AI collaborative workspace where you achieve more without losing contr…

⭐ Stars: 79.9k  
💻 Language: Dart  
🔗 [github.com/appflowy-io/appflowy](https://github.com/appflowy-io/appflowy)

### 3. [beemdevelopment/aegis](https://github.com/beemdevelopment/aegis)

A free, secure and open source app for Android to manage your 2-step verification tokens.

⭐ Stars: 13.7k  
💻 Language: Java  
🔗 [github.com/beemdevelopment/aegis](https://github.com/beemdevelopment/aegis)

### 4. [element-hq/synapse](https://github.com/element-hq/synapse)

Synapse: Matrix homeserver written in Python/Twisted + Rust

⭐ Stars: 4.8k  
💻 Language: Python  
🔗 [github.com/element-hq/synapse](https://github.com/element-hq/synapse)

### 5. [ely-open-source/elyoffice](https://github.com/ely-open-source/elyoffice)

Ely Office: offline-first desktop apps in Rust and GPUI

⭐ Stars: 1.9k  
💻 Language: Rust  
🔗 [github.com/ely-open-source/elyoffice](https://github.com/ely-open-source/elyoffice)

### 6. [ente/ente](https://github.com/ente/ente)

💚 End-to-end encrypted cloud for everything.

⭐ Stars: 30.7k  
💻 Language: Dart  
🔗 [github.com/ente/ente](https://github.com/ente/ente)

### 7. [immortal-protocols/lastbook](https://github.com/immortal-protocols/lastbook)

Offline knowledge AI, maps and videos for survival and rebuilding

⭐ Stars: 3.2k  
💻 Language: Python  
🔗 [github.com/immortal-protocols/lastbook](https://github.com/immortal-protocols/lastbook)

### 8. [kiwix/kiwix-tools](https://github.com/kiwix/kiwix-tools)

Command line Kiwix tools: kiwix-serve, kiwix-manage, ...

⭐ Stars: 1k  
💻 Language: C++  
🔗 [github.com/kiwix/kiwix-tools](https://github.com/kiwix/kiwix-tools)

### 9. [kovidgoyal/calibre](https://github.com/kovidgoyal/calibre)

The official source code repository for the calibre ebook manager

⭐ Stars: 26.6k  
💻 Language: Python  
🔗 [github.com/kovidgoyal/calibre](https://github.com/kovidgoyal/calibre)

### 10. [laurent22/joplin](https://github.com/laurent22/joplin)

Joplin - the privacy-focused note taking app with sync capabilities for Windows, macOS, Linux, Android and iOS.

⭐ Stars: 57.5k  
💻 Language: TypeScript  
🔗 [github.com/laurent22/joplin](https://github.com/laurent22/joplin)

### 11. [lemmynet/lemmy](https://github.com/lemmynet/lemmy)

🐀 A decentralised discussion platform for communities.

⭐ Stars: 14.7k  
💻 Language: Rust  
🔗 [github.com/lemmynet/lemmy](https://github.com/lemmynet/lemmy)

### 12. [mastodon/mastodon](https://github.com/mastodon/mastodon)

Your self-hosted, globally interconnected microblogging community

⭐ Stars: 50.7k  
💻 Language: Ruby  
🔗 [github.com/mastodon/mastodon](https://github.com/mastodon/mastodon)

### 13. [mirkobrombin/raven](https://github.com/mirkobrombin/raven)

A Windows your apps recognize.

⭐ Stars: 1.3k  
💻 Language: C  
🔗 [github.com/mirkobrombin/raven](https://github.com/mirkobrombin/raven)

### 14. [mozilla/gecko-dev](https://github.com/mozilla/gecko-dev)

SUPERSEDED by https://github.com/mozilla-firefox/firefox. Read-only Git mirror of the Mercurial gecko repositories at https://hg.mozilla.org *(archived)*

⭐ Stars: 3.7k  
💻 Language: JavaScript  
🔗 [github.com/mozilla/gecko-dev](https://github.com/mozilla/gecko-dev)

### 15. [organicmaps/organicmaps](https://github.com/organicmaps/organicmaps)

🍃 Organic Maps is a free Android & iOS offline maps app for more than 12M travelers, tourists, hikers, and cyclists. It uses crowd-source…

⭐ Stars: 16.2k  
💻 Language: C++  
🔗 [github.com/organicmaps/organicmaps](https://github.com/organicmaps/organicmaps)

### 16. [osmandapp/osmand](https://github.com/osmandapp/osmand)

OsmAnd

⭐ Stars: 6.2k  
💻 Language: Java  
🔗 [github.com/osmandapp/osmand](https://github.com/osmandapp/osmand)

### 17. [s1dashu/quiet-md](https://github.com/s1dashu/quiet-md)

Blazing-fast native notes app and rich-text editor for macOS, Windows, and Linux. Built with Rust + GPUI. Local-first and beautifully des…

⭐ Stars: 3.4k  
💻 Language: Rust  
🔗 [github.com/s1dashu/quiet-md](https://github.com/s1dashu/quiet-md)

### 18. [signalapp/signal-android](https://github.com/signalapp/signal-android)

A private messenger for Android.

⭐ Stars: 29.7k  
💻 Language: Kotlin  
🔗 [github.com/signalapp/signal-android](https://github.com/signalapp/signal-android)

### 19. [simbasjungles/free-my-tv](https://github.com/simbasjungles/free-my-tv)

A fast, ad-free home screen for Google TV, LG webOS and Samsung Tizen. One button to undo.

⭐ Stars: 6.9k  
💻 Language: Java  
🔗 [github.com/simbasjungles/free-my-tv](https://github.com/simbasjungles/free-my-tv)

### 20. [simple-login/app](https://github.com/simple-login/app)

The SimpleLogin back-end and web app

⭐ Stars: 7.2k  
💻 Language: Python  
🔗 [github.com/simple-login/app](https://github.com/simple-login/app)

### 21. [standardnotes/app](https://github.com/standardnotes/app)

Think fearlessly with end-to-end encrypted notes and files. For issues, visit https://standardnotes.com/forum or https://standardnotes.co…

⭐ Stars: 6.7k  
💻 Language: TypeScript  
🔗 [github.com/standardnotes/app](https://github.com/standardnotes/app)

### 22. [thunderbird/thunderbird-android](https://github.com/thunderbird/thunderbird-android)

Thunderbird for Android – Open Source Email App for Android (fka K-9 Mail)

⭐ Stars: 14.3k  
💻 Language: Kotlin  
🔗 [github.com/thunderbird/thunderbird-android](https://github.com/thunderbird/thunderbird-android)

### 23. [toeverything/affine](https://github.com/toeverything/affine)

There can be more than Notion and Miro. AFFiNE(pronounced \[ə‘fain\]) is a next-gen knowledge base that brings planning, sorting and creati…

⭐ Stars: 81.7k  
💻 Language: TypeScript  
🔗 [github.com/toeverything/affine](https://github.com/toeverything/affine)

### 24. [tutao/tutanota](https://github.com/tutao/tutanota)

Tuta is an email service with a strong focus on security and privacy that lets you encrypt emails, contacts and calendar entries on all y…

⭐ Stars: 8.2k  
💻 Language: TypeScript  
🔗 [github.com/tutao/tutanota](https://github.com/tutao/tutanota)

### 25. [twofas/2fas-android](https://github.com/twofas/2fas-android)

Source code for 2FAS Auth Android app

⭐ Stars: 1.6k  
💻 Language: Kotlin  
🔗 [github.com/twofas/2fas-android](https://github.com/twofas/2fas-android)

### 26. [yetone/rewind-for-x](https://github.com/yetone/rewind-for-x)

Chrome extension: look back at posts that scrolled past on your X home timeline

⭐ Stars: 456  
💻 Language: JavaScript  
🔗 [github.com/yetone/rewind-for-x](https://github.com/yetone/rewind-for-x)


---

## 📁 Security, privacy, and reverse engineering

### 1. [hikaku-io/hikaku-extension](https://github.com/hikaku-io/hikaku-extension)

Open-source browser extension that flags AI-generated images and video as you browse. Runs entirely on your device. Chrome, Edge and Fire…

⭐ Stars: 404  
💻 Language: JavaScript  
🔗 [github.com/hikaku-io/hikaku-extension](https://github.com/hikaku-io/hikaku-extension)

---

## 🤝 Contributing

Know a useful open-source project that belongs here? See [CONTRIBUTING.md](CONTRIBUTING.md) for how to suggest a repository.
