# Lili's Kitchen

A curated, categorized catalog of open-source GitHub projects, refreshed daily and published as a browsable index, a machine-readable JSON dataset, and an installable Agent Skill.

**621 repositories** across **17 categories**. Metadata last refreshed **2027-01-02 05:40 IST**.

[Categories](#categories) | [Catalog](#catalog) | [Agent Skill](#agent-skill) | [JSON data](#machine-readable-catalog) | [Contributing](#contributing)

## Overview

Thousands of useful projects are published on GitHub every year, and the good ones are easy to miss. Lili's Kitchen narrows that down: Grok Bot discovers candidate repositories, and this repository organizes them into a categorized vault that is easy to browse, search, and reuse.

Coverage includes AI agents and agent skills, local model inference, retrieval and knowledge management, coding assistants, MCP servers, automation, databases, security, web frameworks, self-hosted infrastructure, and command-line utilities.

| Goal | What it means here |
| --- | --- |
| Discover | Surface useful open-source projects across GitHub. |
| Organize | Group every repository into a single, clearly scoped category. |
| Maintain | Refresh stars, languages, and descriptions daily from GitHub. |
| Reuse | Publish the collection as JSON and as an Agent Skill for tools and agents. |

## Categories

| # | Category | Repositories | Scope |
| --: | --- | --: | --- |
| 1 | [AI agents and agent frameworks](#ai-agents-and-agent-frameworks) | 42 | Frameworks and toolkits for building autonomous AI agents and multi-agent workflows. |
| 2 | [Agent skills, reusable instructions, and tool integrations](#agent-skills-reusable-instructions-and-tool-integrations) | 18 | Reusable agent skills, instruction sets, and tool integrations that extend what agents can do. |
| 3 | [LLM inference, local AI, and model serving](#llm-inference-local-ai-and-model-serving) | 55 | Tools for running, serving, and optimizing AI models locally or on your own infrastructure. |
| 4 | [RAG, vector search, and knowledge management](#rag-vector-search-and-knowledge-management) | 20 | Retrieval-augmented generation, vector databases, and knowledge-management systems. |
| 5 | [AI coding assistants and developer productivity](#ai-coding-assistants-and-developer-productivity) | 26 | AI coding assistants and tools that make developers more productive. |
| 6 | [Automation, workflows, and scripting](#automation-workflows-and-scripting) | 15 | Workflow automation, task runners, and scripting tools. |
| 7 | [APIs, MCP servers, and integrations](#apis-mcp-servers-and-integrations) | 20 | API tooling, Model Context Protocol (MCP) servers, and service integrations. |
| 8 | [Databases, storage, backups, and synchronization](#databases-storage-backups-and-synchronization) | 25 | Databases, storage engines, backup tools, and file synchronization. |
| 9 | [Security, privacy, and reverse engineering](#security-privacy-and-reverse-engineering) | 65 | Security, privacy, and reverse-engineering tools. |
| 10 | [Programming languages, compilers, and developer tooling](#programming-languages-compilers-and-developer-tooling) | 63 | Programming languages, compilers, and developer tooling. |
| 11 | [Web development and application frameworks](#web-development-and-application-frameworks) | 35 | Web development and application frameworks. |
| 12 | [Self-hosted applications and infrastructure](#self-hosted-applications-and-infrastructure) | 49 | Self-hosted applications and infrastructure you can run yourself. |
| 13 | [Observability, testing, and debugging](#observability-testing-and-debugging) | 27 | Observability, testing, and debugging tools. |
| 14 | [Data engineering and analytics](#data-engineering-and-analytics) | 23 | Data engineering, pipelines, and analytics. |
| 15 | [Research tools, documentation, and learning resources](#research-tools-documentation-and-learning-resources) | 37 | Research tools, documentation, and learning resources. |
| 16 | [Useful command-line tools and small utilities](#useful-command-line-tools-and-small-utilities) | 72 | Handy command-line tools and small utilities. |
| 17 | [Digital independence and long-term personal infrastructure](#digital-independence-and-long-term-personal-infrastructure) | 29 | Projects for digital independence and long-term personal infrastructure. |

## Using the catalog

### Agent Skill

The collection ships with an [Agent Skill](https://agentskills.io) at [`skills/lilis-kitchen/`](skills/lilis-kitchen/SKILL.md). An agent that needs a tool, library, framework, MCP server, or skill can search the catalog and return linked recommendations with description, language, and stars.

Install for Claude Code, or any agent that reads Agent Skills folders:

```bash
git clone https://github.com/Aceop-001/lilis-kitchen.git
mkdir -p ~/.claude/skills
cp -r lilis-kitchen/skills/lilis-kitchen ~/.claude/skills/
```

Use `.claude/skills/` inside a project instead of `~/.claude/skills/` to scope it to that project. Then ask your agent, for example: "Find a browser automation tool for my coding agent" or "Is there an MCP server for GitHub?".

### Command line

The search script needs Python 3 and has no dependencies:

```bash
python3 skills/lilis-kitchen/scripts/search.py "ai agent framework" --limit 3
python3 skills/lilis-kitchen/scripts/search.py "postgres" --category databases
python3 skills/lilis-kitchen/scripts/search.py --list-categories
```

Add `--json` for machine-readable output, or `--source catalog/catalog.json` to search a local copy offline.

### Machine-readable catalog

| File | Contents |
| --- | --- |
| [`catalog/catalog.json`](catalog/catalog.json) | Every repository with category, description, language, stars, and status. |
| [`catalog/index.json`](catalog/index.json) | Category list with counts and the path of each category file. |
| [`catalog/categories/`](catalog/categories/) | One JSON file per category, for agents that fetch only what they need. |

### Limitations

- Search is keyword based with a small synonym table, not semantic.
- Results cover only this curated collection, not all of GitHub.
- Star counts are a daily snapshot and are rounded (28,997 is stored as 29,000).
- The skill recommends projects and never installs them. There is no hosted API or MCP server.

## How the catalog is maintained

1. Grok Bot discovers candidate repositories and adds them to the vault.
2. A daily run refreshes GitHub metadata and regenerates the JSON files in `catalog/`.
3. [`scripts/build_readme.py`](scripts/build_readme.py) renders this README from the catalog. A GitHub Actions workflow re-runs it after every sync and commits only when the output changes.

Descriptions come from GitHub. Entries marked *vault note* use the vault's own summary because the repository has none. Long descriptions are shortened to fit the tables.

## Catalog

### AI agents and agent frameworks

Frameworks and toolkits for building autonomous AI agents and multi-agent workflows.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [agno-agi/agno](https://github.com/agno-agi/agno) | The proactive agent platform | Python | 43.7k |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | Stealth browser infrastructure for AI agents. | Python | 124.8k |
| [codegeek04/agent-desktop-fleet](https://github.com/codegeek04/agent-desktop-fleet) | Run many lightweight sandboxed Linux desktops for AI agents on your own computer: microVMs, MCP tools and a live console | Go | 284 |
| [crewaiinc/crewai](https://github.com/crewaiinc/crewai) | Framework for orchestrating role-playing, autonomous AI agents. By fostering collaborative intelligence, CrewAI empowers agents to work tog… | Python | 62.5k |
| [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | Towards a More Autonomous Agent System | TypeScript | 25.9k |
| [developing-gamer/agent-sim](https://github.com/developing-gamer/agent-sim) | MacOS & iOS simulators for AI agents, on Linux VMs (No GPU). | Rust | 745 |
| [diggerhq/opencomputer](https://github.com/diggerhq/opencomputer) | An open-source, faster Devin alternative | TypeScript | 2.2k |
| [diygod/pinky](https://github.com/diygod/pinky) | Let AI use your iPhone or Android phone, with you in the loop: any MCP agent from macOS, Windows or Linux, or Pinky itself, right on the ph… | Go | 3.7k |
| [google/adk-python](https://github.com/google/adk-python) | An open-source, code-first Python toolkit for building, evaluating, and deploying sophisticated AI agents with flexibility and control. | Python | 22.9k |
| [govijr/terminal-mac](https://github.com/govijr/terminal-mac) | Entire MacOS running in your terminal. | Swift | 3.2k |
| [heming9/agenterm](https://github.com/heming9/agenterm) | Let agents control any remote computer, anytime, anywhere. Self-hosted AI agent remote assistance via MCP and terminal. | Go | 109 |
| [huggingface/smolagents](https://github.com/huggingface/smolagents) | smolagents: a barebones library for agents that think in code. | Python | 31.1k |
| [inspatio/inspatio-r2s2r](https://github.com/inspatio/inspatio-r2s2r) | An open-source Real-to-Sim-to-Real system for robot manipulation, from workcell reconstruction and simulated demonstrations to real-robot d… | Python | 380 |
| [jackwener/dsh-android](https://github.com/jackwener/dsh-android) | 免 ROOT 免 Termux，一个 APK 在安卓手机上跑 DeepSeek Harness。引擎内嵌 App 进程 · 读屏操作 App · 改系统设置 · 定时/条件自动化 · 可选 Shizuku | Kotlin | 1.3k |
| [josssphzhou/poki](https://github.com/josssphzhou/poki) | Poki uses your iPhone like you do. An open-source agent app that runs on your iPhone, reads the screen, and taps, types and swipes in real… | Swift | 3k |
| [kkkkhazix/agent-autoloop](https://github.com/kkkkhazix/agent-autoloop) | 让你的命令行 Agent 在后台自己接活、自己跟进到底；平时不烦你，遇到拿不准的事才发卡片找你拍板。 | TypeScript | 7.7k |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | Build resilient agents. | Python | 47.1k |
| [letta-ai/letta](https://github.com/letta-ai/letta) | Build stateful agents: AI that can learn and self-improve over time. | n/a | 25.9k |
| [lumineresearch/lumine2](https://github.com/lumineresearch/lumine2) | Open-source generalist game agent claimed to complete full-length AAA games in real time, with model weights, dataset and technical report. *(vault note)* | Python | 2.5k |
| [lymvista/deskdive](https://github.com/lymvista/deskdive) | Native Rust alternative to OpenAI Skydive (<= 25 MiB) for Linux, macOS & Windows. Reuse your coding agent subscription or connect live voic… | Rust | 7.6k |
| [manurueda/dardo](https://github.com/manurueda/dardo) | Control your Mac by voice. An open-source alternative to OpenAI Skydive that runs on the Claude plan you already have, through your own Cla… | Rust | 240 |
| [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | Mastra is the modern TypeScript framework for AI-powered applications and agents. | TypeScript | 30.5k |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI agents and apps. Context that persists. Built for production. | Python | 71.3k |
| [microsoft/autogen](https://github.com/microsoft/autogen) | A programming framework for agentic AI *(archived)* | Python | 62k |
| [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) | Integrate cutting-edge LLM technology quickly and easily into your apps | C# | 28.9k |
| [omnara-ai/omnara](https://github.com/omnara-ai/omnara) | The open-source managed agent platform. A self-hostable alternative to Claude Managed Agents and OpenAI's Agents API. | Go | 3.5k |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | A lightweight, powerful framework for multi-agent workflows | Python | 31.7k |
| [openartifactsai/open-artifacts](https://github.com/openartifactsai/open-artifacts) | Open, agent- and model-agnostic artifacts, all saved locally as plain files — edit, comment on, and export slides, UI designs, design syste… | TypeScript | 2.4k |
| [openhands/openhands](https://github.com/openhands/openhands) | OpenHands: AI-Driven Development | TypeScript | 96.8k |
| [openmathmodel/open-math-harness](https://github.com/openmathmodel/open-math-harness) | The harness of Open Math OS, infrastructure for Math 2.0. Built for everyday math research. | Rust | 291 |
| [parcha-ai/agentrun](https://github.com/parcha-ai/agentrun) | AgentRun is an open-source agent operating system that supercharges your agents. It adds self-improvement, durable execution and a control… | JavaScript | 1.4k |
| [paul-nameless/agweb](https://github.com/paul-nameless/agweb) | A browser built for agents - no focus stealing, a tiny footprint, all tabs in one view. | Swift | 324 |
| [pollen-robotics/microduck](https://github.com/pollen-robotics/microduck) | A Tiny biped duck robot | Rust | 14.8k |
| [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | How Python does AI. Agents, realtime voice, image generation, embeddings. Every model, every interface, typed end to end. | Python | 22k |
| [rerun-build/rerun](https://github.com/rerun-build/rerun) | AI coworkers that run your work. Self-hostable, AGPL-3.0. | TypeScript | 1.3k |
| [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy) | DSPy: The framework for programming—not prompting—language models | Python | 40.1k |
| [swe-agent/swe-agent](https://github.com/swe-agent/swe-agent) | SWE-agent takes a GitHub issue and tries to automatically fix it, using your LM of choice. It can also be employed for offensive cybersecur… | Python | 21.1k |
| [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | Computer use CLI for AI agents | Rust | 29.8k |
| [wangzan101/mika](https://github.com/wangzan101/mika) | An on-device AI agent for Android that operates apps and the web to get things done for you. | Kotlin | 12.4k |
| [warpdotdev/open-factory-spec](https://github.com/warpdotdev/open-factory-spec) | Open Factory Spec is an open, declarative specification for building software factories. | n/a | 2.2k |
| [withcoral/coral](https://github.com/withcoral/coral) | Execution rails for agents. Equip your AI to work with sensitive enterprise systems. Give agents precise permissions and custom tools that… | Rust | 5k |
| [xingjian-bai/opal](https://github.com/xingjian-bai/opal) | OPAL: a reactive optimizer. A coding agent rewrites the optimizer while your model trains. | Python | 498 |

[Back to categories](#categories)

### Agent skills, reusable instructions, and tool integrations

Reusable agent skills, instruction sets, and tool integrations that extend what agents can do.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [agentsmd/agents.md](https://github.com/agentsmd/agents.md) | AGENTS.md — a simple, open format for guiding coding agents | TypeScript | 26.3k |
| [anthropics/claude-code](https://github.com/anthropics/claude-code) | Claude Code is an agentic coding tool that lives in your terminal, understands your codebase, and helps you code faster by executing routin… | TypeScript | 161.2k |
| [anthropics/skills](https://github.com/anthropics/skills) | Public repository for Agent Skills | Python | 214.3k |
| [caru-ini/stack-diagram](https://github.com/caru-ini/stack-diagram) | Agent skill: describe your stack in a sentence, get an architecture diagram with official logos | TypeScript | 3.4k |
| [composiohq/awesome-claude-skills](https://github.com/composiohq/awesome-claude-skills) | A curated list of awesome Claude Skills, resources, and tools for customizing Claude AI workflows | Python | 82.6k |
| [gokayfem/image-to-sculpt](https://github.com/gokayfem/image-to-sculpt) | Turn one image of anything into a 3D sculpt measured against that image: registered views, map-fitting passes, Blender replay and timelapse… | Python | 770 |
| [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | An open-source AI agent that brings the power of Gemini directly into your terminal. | TypeScript | 110.5k |
| [googlechrome/modern-web-guidance](https://github.com/googlechrome/modern-web-guidance) | Keep your coding agent up to date with the latest web best practices | n/a | 32.2k |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code, the undisputed champion of coding companio… | Python | 61.2k |
| [obra/superpowers](https://github.com/obra/superpowers) | An agentic skills framework & software development methodology that works. | Shell | 347k |
| [openai/codex](https://github.com/openai/codex) | Coding agent that runs in your terminal | Rust | 141k |
| [patrickjs/awesome-cursorrules](https://github.com/patrickjs/awesome-cursorrules) | Configuration files that enhance Cursor AI editor experience with custom rules and behaviors | JavaScript | 41.3k |
| [sybil-solutions/inference-optimisation-skill](https://github.com/sybil-solutions/inference-optimisation-skill) | Agent skill for hill-climbing local LLM serving speed (decode, speculative decoding, prefill, KV, startup, TTFT) on any hardware and quanti… | Python | 3.9k |
| [sybil-solutions/skill-distill](https://github.com/sybil-solutions/skill-distill) | Distill a good Claude Code / Codex session into a skill an open-weight model can follow to reproduce the task | Python | 1.7k |
| [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills) | A curated list of awesome Claude Skills, resources, and tools for customizing Claude AI workflows — particularly Claude Code | n/a | 16.3k |
| [voltagent/awesome-claude-code-subagents](https://github.com/voltagent/awesome-claude-code-subagents) | A collection of 100+ specialized Claude Code subagents covering a wide range of development use cases | Shell | 27.7k |
| [wshobson/agents](https://github.com/wshobson/agents) | Marketplace of plugins, agents, skills, and commands for Claude Code, Codex, Cursor, OpenCode, Antigravity, GitHub Copilot, and Pi, written… | Python | 44.3k |
| [xikhar/pixelcore](https://github.com/xikhar/pixelcore) | An Agent Skill for making pixel art games and animations | JavaScript | 4.1k |

[Back to categories](#categories)

### LLM inference, local AI, and model serving

Tools for running, serving, and optimizing AI models locally or on your own infrastructure.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [ace-music/ace-music-v1-flash](https://github.com/ace-music/ace-music-v1-flash) | ACE Music V1 Flash: text to whole songs on your own computer, streamed faster than they play. A looped 2B language model, a DiT and an audi… | JavaScript | 9.2k |
| [adventists-ai/sophon-realtime](https://github.com/adventists-ai/sophon-realtime) | Open full-duplex voice models that hear your tone and speak with one. One GPU with vLLM-Omni, or fully offline on a Mac with MLX. Zero-shot… | Python | 955 |
| [ai-forever/kandinsky3d](https://github.com/ai-forever/kandinsky3d) | Image-to-3D Generation with PBR Materials | Python | 494 |
| [aktor-lab/weight-xray](https://github.com/aktor-lab/weight-xray) | Find and safely delete dead neurons in open-weight LLMs without downloading full shards (MIT, Aktor Lab) | Python | 100 |
| [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm) | Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM &… | Assembly | 10k |
| [alesha-pro/tundra](https://github.com/alesha-pro/tundra) | Ampere-first LLM inference engine. | C++ | 523 |
| [aryamandarda/tamserve](https://github.com/aryamandarda/tamserve) | Live, multi-camera object tracking with SAM3, SAM 2 and EdgeTAM, on one GPU or many. One model per GPU serves every camera: faster than the… | Python | 310 |
| [ashhart/hkv](https://github.com/ashhart/hkv) | HorizonKV | Python | 896 |
| [berriai/litellm](https://github.com/berriai/litellm) | The fastest, litest AI Gateway. Rust core with Python SDK. Call 100+ LLM APIs in OpenAI (or native) format with cost tracking, guardrails,… | Python | 66.5k |
| [bradleyfarquharson/cohere-metal](https://github.com/bradleyfarquharson/cohere-metal) | Cohere Transcribe 2.0 Nano on hand-written Metal kernels: about 400x real time on an M5 Pro, the same accuracy as Cohere's own code, word t… | Swift | 255 |
| [chuanqisun/warp-stt](https://github.com/chuanqisun/warp-stt) | Faster-than-light speech recognition for the web | WebAssembly | 5 |
| [cleett/amda](https://github.com/cleett/amda) | CUDA-compatible AMD GPU computing stack in pure Rust. Zero-ROCm, zero external dependencies | Rust | 356 |
| [comfy-org/comfyui](https://github.com/comfy-org/comfyui) | The most powerful and modular diffusion model GUI, api and backend with a graph/nodes interface. The fastest local inference engine in the… | Python | 154.3k |
| [erfanzar/inferrax](https://github.com/erfanzar/inferrax) | Independent Rust + Metal 4.1 LLM inference and serving engine for Apple Silicon — runs 95B MoE models in ~23 GiB RAM | Rust | 1.2k |
| [exo-explore/exo](https://github.com/exo-explore/exo) | Run frontier AI locally. | Python | 49k |
| [facebookresearch/stem-fission](https://github.com/facebookresearch/stem-fission) | Stem Fission is a state of the art audio source separation model. It takes a song as input, and splits it into vocals, bass, drums, and oth… | Python | 1.2k |
| [frigadehq/yogurt](https://github.com/frigadehq/yogurt) | Private AI meeting notes that stay on your computer. No meeting bot. Free and open source for Mac, Windows and Linux. An alternative to Gra… | TypeScript | 5.7k |
| [ggml-org/ggml](https://github.com/ggml-org/ggml) | Tensor library for machine learning | C++ | 16.5k |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | LLM inference in C/C++ | C++ | 141.6k |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Port of OpenAI's Whisper model in C/C++ | C++ | 56.7k |
| [higurashi-ai/haru](https://github.com/higurashi-ai/haru) | Haru: a low-latency, multilingual, full-duplex spoken dialogue model | Python | 1.5k |
| [huggingface/text-generation-inference](https://github.com/huggingface/text-generation-inference) | Large Language Model Text Generation Inference *(archived)* | Python | 10.9k |
| [huggingface/transformers](https://github.com/huggingface/transformers) | Transformers: the model-definition framework for state-of-the-art machine learning models in text, vision, audio, and multimodal models, fo… | Python | 170.6k |
| [huggingface/trl](https://github.com/huggingface/trl) | Train transformer language models with reinforcement learning. | Python | 20.1k |
| [hyperionaidev/smolmaxxing](https://github.com/hyperionaidev/smolmaxxing) | custom llama.cpp for maxxing the ability to run different LLMs on the smallest devices possible | C | 1.3k |
| [justaresearcher/gpu-unlock-ada](https://github.com/justaresearcher/gpu-unlock-ada) | GPU tensor unlock source for RTX 4090 and experimental RTX 4070 Ti SUPER; firmware generated locally | C | 5.1k |
| [justvugg/colibri](https://github.com/justvugg/colibri) | A hierarchical inference engine for frontier MoE models: hot experts on the GPU (CUDA, Vulkan), warm ones in RAM, cold ones streamed from N… | C | 58.2k |
| [kantiai/kanti-tts](https://github.com/kantiai/kanti-tts) | English text to speech in 254 KB, engine included. Plain C99. | C | 457 |
| [lxe/inference-optimization](https://github.com/lxe/inference-optimization) | A Markdown-first library of inference optimization techniques, with ranked search and a read-only API. | JavaScript | 609 |
| [manuelgscom/inside-llm](https://github.com/manuelgscom/inside-llm) | See inside any GGUF: where two quantizations part ways, token by token, and what each sampler cuts. Live in your browser, powered by llama.… | TypeScript | 165 |
| [minimax-ai/mflashkv](https://github.com/minimax-ai/mflashkv) | C++17 library letting GPU (CUDA SM90+) and Ascend 950 kernels read/write 4 KiB NVMe SSD blocks directly via per-link queue pairs, aimed at… *(vault note)* | C++ | 3.6k |
| [ml-explore/mlx](https://github.com/ml-explore/mlx) | MLX: An array framework for Apple silicon | C++ | 29.7k |
| [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm) | Run LLMs with MLX | Python | 8.1k |
| [mozilla-ai/llamafile](https://github.com/mozilla-ai/llamafile) | Distribute and run LLMs with a single file. | C++ | 27.1k |
| [mw00/MayaEngine](https://github.com/mw00/MayaEngine) | An inference engine that runs large language models locally on NVIDIA, AMD, and Intel hardware you already own. | C++ | 4.6k |
| [n4ze3m/tiny-voca](https://github.com/n4ze3m/tiny-voca) | A 4.5M-parameter two-voice English text-to-speech model, trained from scratch | Python | 1.1k |
| [naklecha/caramel-2](https://github.com/naklecha/caramel-2) | Caramel-2, a voice model that runs on your MacBook | Python | 912 |
| [NVIDIA/hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference) | Local LLM inference server for NVIDIA SM120/SM121 GPUs (incl. DGX Spark) that compiles models with PyTorch at build time and serves them fr… *(vault note)* *(renamed from nvidia/flare-local-inference)* | Rust | 1.2k |
| [nvidia/tensorrt-llm](https://github.com/nvidia/tensorrt-llm) | TensorRT LLM provides users with an easy-to-use Python API to define Large Language Models (LLMs) and supports state-of-the-art optimizatio… | Python | 15.4k |
| [ollama/ollama](https://github.com/ollama/ollama) | Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other models. | Go | 192.2k |
| [open-webui/open-webui](https://github.com/open-webui/open-webui) | User-friendly AI Interface (Supports Ollama, OpenAI API, ...) | Svelte | 162.7k |
| [openbmb/minicpm-ocr](https://github.com/openbmb/minicpm-ocr) | Fast, accurate OCR with correctness assessment. | TypeScript | 1.2k |
| [openface-ai/openface](https://github.com/openface-ai/openface) | Archival protocol, Go CLI, BitTorrent v2 seeder network and drop-in HF_ENDPOINT proxy that keeps open-weight models and datasets verifiable… *(vault note)* | Go | 573 |
| [paoloanzn/ane-native](https://github.com/paoloanzn/ane-native) | Inference library for the Apple Neural Engine (ANE). | C++ | 302 |
| [quanliew28/baremetal.llm](https://github.com/quanliew28/baremetal.llm) | We deleted the operating system and the phone still runs an LLM. No Linux. No Android. Just a Rust kernel that boots a POCO F3 straight int… | Rust | 392 |
| [runanywhereai/trnrt](https://github.com/runanywhereai/trnrt) | The open LLM inference engine for AWS Trainium: NKI megakernels, 1M-token context, OpenAI-compatible API. By RunAnywhere. | Python | 1.7k |
| [sgl-project/sglang](https://github.com/sgl-project/sglang) | SGLang is a high-performance serving framework for large language models and multimodal models. | Python | 40.4k |
| [suyash-singh101/fast-dpdfnet](https://github.com/suyash-singh101/fast-dpdfnet) | Cut CPU usage by up to 82%-84% (5.6x-6.4x faster) and model size by 67% for Ceva-IP/DPDFNet real-time speech enhancement | Python | 784 |
| [systran/faster-whisper](https://github.com/systran/faster-whisper) | Faster Whisper transcription with CTranslate2 | Python | 28k |
| [unslothai/unsloth](https://github.com/unslothai/unsloth) | Run and train LLMs and diffusion models locally. Supports GGUF, MLX, Qwen4, DeepSeek-V4.1, Gemma 4, FLUX and more. | Python | 86.6k |
| [v3sr/chonk.cpp](https://github.com/v3sr/chonk.cpp) | Single-GPU CUDA & Vulkan sparse MoE inference engine for 95B-754B GGUFs with RAM or NVMe offload (Ling-3.3-flash 560B, Hy4.1-flash 220B, Ne… | Python | 403 |
| [video-rebirth/hyperflow-h3-flash](https://github.com/video-rebirth/hyperflow-h3-flash) | HyperFlow H3 Flash: Video Rebirth's 13.7B, 4- to 8-step compressed MiniMax-H3 for joint video and audio generation (INT8 and GGUF) | Python | 283 |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | A high-throughput and memory-efficient inference and serving engine for LLMs | Python | 100k |
| [weightspacelabs/theta](https://github.com/weightspacelabs/theta) | Theta - a foundation model of neural networks | Python | 853 |
| [zefan-cai/lastkv](https://github.com/zefan-cai/lastkv) | PyTorch and Triton library for training and running generative models that share a single-layer key-value cache across language, video gene… *(vault note)* | Python | 920 |

[Back to categories](#categories)

### RAG, vector search, and knowledge management

Retrieval-augmented generation, vector databases, and knowledge-management systems.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [chroma-core/chroma](https://github.com/chroma-core/chroma) | Search infrastructure for AI | Rust | 30k |
| [datalab-to/marker](https://github.com/datalab-to/marker) | Convert PDF to markdown + JSON quickly with high accuracy | Python | 41.4k |
| [deepset-ai/haystack](https://github.com/deepset-ai/haystack) | Open-source AI orchestration framework for building context-engineered, production-ready LLM applications. Design modular pipelines and age… | Python | 27.4k |
| [docling-project/docling](https://github.com/docling-project/docling) | Get your documents ready for gen AI | Python | 72.7k |
| [facebookresearch/faiss](https://github.com/facebookresearch/faiss) | A library for efficient similarity search and clustering of dense vectors. | C++ | 42.2k |
| [hkuds/lightrag](https://github.com/hkuds/lightrag) | [EMNLP2025] LightRAG: Simple and Fast Retrieval-Augmented Generation | Python | 41.4k |
| [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | RAGFlow is an agent-native database: a Retrieval-Augmented Generation (RAG) engine that grew into context infrastructure. | Go | 97.5k |
| [lancedb/lancedb](https://github.com/lancedb/lancedb) | Developer-friendly OSS embedded retrieval library for multimodal AI. Search More; Manage Less. | Rust | 12.2k |
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | The agent engineering platform. | Python | 151.4k |
| [logseq/logseq](https://github.com/logseq/logseq) | A privacy-first, open-source platform for knowledge management and collaboration. Download link: http://github.com/logseq/logseq/releases.… | Clojure | 46.1k |
| [luxir-search/luxir](https://github.com/luxir-search/luxir) | search at the speed of light | C++ | 454 |
| [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch) | A lightning-fast search engine API bringing AI-powered hybrid search to your sites and applications. | Rust | 60.4k |
| [microsoft/graphrag](https://github.com/microsoft/graphrag) | A modular graph-based Retrieval-Augmented Generation (RAG) system | Python | 37.6k |
| [milvus-io/milvus](https://github.com/milvus-io/milvus) | Milvus is a high-performance, cloud-native vector database built for scalable vector ANN search | Go | 47k |
| [pgvector/pgvector](https://github.com/pgvector/pgvector) | Open-source vector similarity search for Postgres | C | 24.2k |
| [qdrant/qdrant](https://github.com/qdrant/qdrant) | Qdrant - High-performance, massive-scale Vector Database and Vector Search Engine for the next generation of AI. Also available in the clou… | Rust | 36.3k |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | LlamaIndex is the document processing platform for AI | Python | 53.4k |
| [typesense/typesense](https://github.com/typesense/typesense) | Open Source alternative to Algolia + Pinecone and an Easier-to-Use alternative to ElasticSearch Fast, typo tolerant, in-memory fuzzy Search… | C++ | 27.3k |
| [unstructured-io/unstructured](https://github.com/unstructured-io/unstructured) | Convert documents to structured data effortlessly. Unstructured is open-source ETL solution for transforming complex documents into clean,… | HTML | 16.1k |
| [weaviate/weaviate](https://github.com/weaviate/weaviate) | Weaviate is an open-source vector database that stores both objects and vectors, allowing for the combination of vector search with structu… | Go | 17k |

[Back to categories](#categories)

### AI coding assistants and developer productivity

AI coding assistants and tools that make developers more productive.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [aider-ai/aider](https://github.com/aider-ai/aider) | aider is AI pair programming in your terminal | Python | 50.7k |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | The open source coding agent. | Rust | 238.7k |
| [balanov/uncut](https://github.com/balanov/uncut) | The lossless, headless coding agent harness. One 7 MB static binary, four tools, plain stdin/stdout, no silent cuts. | Go | 106 |
| [cline/cline](https://github.com/cline/cline) | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. | TypeScript | 72.5k |
| [continuedev/continue](https://github.com/continuedev/continue) | open-source coding agent | TypeScript | 36.8k |
| [dandavison/delta](https://github.com/dandavison/delta) | An interface for git, diff, blame, grep/ripgrep, and local code review | Rust | 33.2k |
| [dominikmartn/harp](https://github.com/dominikmartn/harp) | Run many Claude Code and Codex agents side by side, in one sidebar that tells you which one needs you. An unofficial fork of Warp. | Rust | 734 |
| [haydenschmitty/floorplan](https://github.com/haydenschmitty/floorplan) | See how your app actually fits together. An interactive, plain-English map of your codebase, drawn by Claude or Codex. | JavaScript | 8.8k |
| [helix-editor/helix](https://github.com/helix-editor/helix) | A post-modern modal text editor. | Rust | 47.5k |
| [jesseduffield/lazygit](https://github.com/jesseduffield/lazygit) | simple terminal UI for git commands | Go | 84.9k |
| [koorchik/swarmy](https://github.com/koorchik/swarmy) | Real-time analytics dashboard for coding agents in your terminal: Claude Code, OpenAI Codex and Google Antigravity together. Every agent an… | Rust | 161 |
| [microsoft/vscode](https://github.com/microsoft/vscode) | Visual Studio Code | TypeScript | 195k |
| [neovim/neovim](https://github.com/neovim/neovim) | Vim-fork focused on extensibility and usability | Vim Script | 104.8k |
| [pre-commit/pre-commit](https://github.com/pre-commit/pre-commit) | A framework for managing and maintaining multi-language pre-commit hooks. | Python | 15.8k |
| [protonlumo/lumo-code](https://github.com/protonlumo/lumo-code) | Lumo Code \| Your Private Coding Environment | Rust | 317 |
| [raine/draftmux](https://github.com/raine/draftmux) | Draft GitHub, Slack, rich-text and plain-text messages with an agent, next to a live preview | Rust | 220 |
| [roocodeinc/roo-code](https://github.com/roocodeinc/roo-code) | Roo Code gives you a whole dev team of AI agents in your code editor. *(archived)* | TypeScript | 24.2k |
| [rudderlabs/devbox](https://github.com/rudderlabs/devbox) | Open source autonomous engineering harness in your cloud. One sandbox per task, no real secrets inside. | TypeScript | 354 |
| [sandflow-ai/sand3d](https://github.com/sandflow-ai/sand3d) | 3D modeling in Python, built for LLMs. | HTML | 3.3k |
| [skorokithakis/symphony](https://github.com/skorokithakis/symphony) | A self-hosted web UI that runs your coding agent on tickets, in a sandbox, on your own machine. | Python | 78 |
| [tabbyml/tabby](https://github.com/tabbyml/tabby) | Self-hosted AI coding assistant *(archived)* | Rust | 33.9k |
| [tals/corgi](https://github.com/tals/corgi) | Happy helper for your terminal | TypeScript | 219 |
| [thinkrail/thinkrail](https://github.com/thinkrail/thinkrail) | ThinkRail is the agentic IDE that gets better every time you use it | TypeScript | 8.7k |
| [yamadashy/repomix](https://github.com/yamadashy/repomix) | Repomix is a powerful tool that packs your entire repository into a single, AI-friendly file. Perfect for when you need to feed your codeba… | TypeScript | 30.3k |
| [yetone/alma](https://github.com/yetone/alma) | AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android | Go | 8.6k |
| [zed-industries/zed](https://github.com/zed-industries/zed) | Code at the speed of thought – Zed is a high-performance, multiplayer code editor from the creators of Atom and Tree-sitter. | Rust | 98k |

[Back to categories](#categories)

### Automation, workflows, and scripting

Workflow automation, task runners, and scripting tools.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [activepieces/activepieces](https://github.com/activepieces/activepieces) | AI Agents & MCPs & AI Workflow Automation • (~400 MCP servers for AI agents) • AI Automation / AI Agent with MCPs • AI Workflows & AI Agent… | TypeScript | 26.4k |
| [ansible/ansible](https://github.com/ansible/ansible) | Ansible is a radically simple IT automation platform that makes your applications and systems easier to deploy and maintain. Automate every… | Python | 72.3k |
| [apache/airflow](https://github.com/apache/airflow) | Apache Airflow - A platform to programmatically author, schedule, and monitor workflows | Python | 48.1k |
| [casey/just](https://github.com/casey/just) | Just a command runner | Rust | 37.3k |
| [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) | A headless browser written from scratch in Blood: HTML, Markdown, screenshots, Playwright, Puppeteer, Selenium and MCP in one file | JavaScript | 6.4k |
| [go-task/task](https://github.com/go-task/task) | A fast, cross-platform build tool inspired by Make, designed for modern workflows. | Go | 16.5k |
| [home-assistant/core](https://github.com/home-assistant/core) | Open source home automation that puts local control and privacy first. | Python | 93.5k |
| [huginn/huginn](https://github.com/huginn/huginn) | Create agents that monitor and act on your behalf. Your agents are standing by! | Ruby | 51k |
| [microsoft/playwright](https://github.com/microsoft/playwright) | Playwright is a framework for Web Testing and Automation. It allows testing Chromium, Firefox and WebKit with a single API. | TypeScript | 104.2k |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | Fair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ inte… | TypeScript | 216.2k |
| [node-red/node-red](https://github.com/node-red/node-red) | Low-code programming for event-driven applications | JavaScript | 24.1k |
| [prefecthq/prefect](https://github.com/prefecthq/prefect) | Prefect is a workflow orchestration framework for building resilient data pipelines in Python. | Python | 24.4k |
| [puppeteer/puppeteer](https://github.com/puppeteer/puppeteer) | JavaScript API for Chrome and Firefox | TypeScript | 96k |
| [temporalio/temporal](https://github.com/temporalio/temporal) | Temporal service | Go | 25.4k |
| [windmill-labs/windmill](https://github.com/windmill-labs/windmill) | Code-first platform for workflows, apps and AI agents, on the fastest self-hostable orchestrator (benchmarked against Airflow, Prefect and… | Rust | 19.3k |

[Back to categories](#categories)

### APIs, MCP servers, and integrations

API tooling, Model Context Protocol (MCP) servers, and service integrations.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [4yk5/ghostman](https://github.com/4yk5/ghostman) | A fast, keyboard-driven TUI API client & webhook inspector. No cloud, no Electron, 100% local-first. | Python | 203 |
| [bndrwe/bob](https://github.com/bndrwe/bob) | A 3D modeling, lighting and rendering engine for AI agents. One small file, no dependencies. | Python | 5.7k |
| [davynaut/mcp-compat](https://github.com/davynaut/mcp-compat) | Test MCP bundles on Windows, macOS and Linux. A CLI and GitHub Action for packaging checks, stdio negotiation and tool discovery. | JavaScript | 184 |
| [enterpilot/gomodel](https://github.com/enterpilot/gomodel) | AI gateway / proxy for your agents. Written in Go. Unified OpenAI-, Gemini-, and Anthropic-compatible API for OpenAI, Anthropic, Gemini, Sp… | Go | 1.5k |
| [github/github-mcp-server](https://github.com/github/github-mcp-server) | GitHub's official MCP Server | Go | 35.7k |
| [hoppscotch/hoppscotch](https://github.com/hoppscotch/hoppscotch) | Open-Source API Development Ecosystem • https://hoppscotch.io • Offline, On-Prem & Cloud • Web, Desktop & CLI • Open-Source Alternative to… | TypeScript | 81.3k |
| [hridaya423/phonedriver](https://github.com/hridaya423/phonedriver) | MCP server and CLI that lets AI agents (Claude Code, Codex, Cursor) see and control Android phones and iPhones. Reads the screen as text. A… | Rust | 523 |
| [hyunseob/droidpod](https://github.com/hyunseob/droidpod) | Give your AI agent a real phone. Turn a spare Android into a remote MCP server — one APK, no PC, no root. | Java | 1.3k |
| [kong/kong](https://github.com/kong/kong) | The API and AI Gateway | Lua | 44.6k |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | Playwright MCP server | TypeScript | 41.7k |
| [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector) | Deterministic testing tools for MCP servers | TypeScript | 11.6k |
| [modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol) | Specification and documentation for the Model Context Protocol | TypeScript | 10.1k |
| [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | The official Python SDK for Model Context Protocol servers and clients | Python | 25.4k |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | Model Context Protocol Reference Servers | TypeScript | 93.4k |
| [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk) | The official TypeScript SDK for Model Context Protocol servers and clients | TypeScript | 14k |
| [oai/openapi-specification](https://github.com/oai/openapi-specification) | The OpenAPI Specification Repository | Markdown | 31.4k |
| [prefecthq/fastmcp](https://github.com/prefecthq/fastmcp) | The fast, Pythonic way to build MCP servers and clients. | Python | 29.2k |
| [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | A collection of MCP servers. | n/a | 99.8k |
| [usebruno/bruno](https://github.com/usebruno/bruno) | Opensource IDE For Exploring and Testing API's (lightweight alternative to Postman/Insomnia) | JavaScript | 49.1k |
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server | Rust | 43.7k |

[Back to categories](#categories)

### Databases, storage, backups, and synchronization

Databases, storage engines, backup tools, and file synchronization.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [benbjohnson/litestream](https://github.com/benbjohnson/litestream) | Streaming replication for SQLite. | Go | 14.9k |
| [borgbackup/borg](https://github.com/borgbackup/borg) | Deduplicating archiver with compression and authenticated encryption. | Python | 14.2k |
| [calebj0seph/yonder](https://github.com/calebj0seph/yonder) | Edit locally, run remotely. Live-syncs your code to dev boxes over SSH, and waits for your latest changes before running a command. | Rust | 8 |
| [clickhouse/clickhouse](https://github.com/clickhouse/clickhouse) | ClickHouse® is a real-time analytics database management system | C++ | 51.9k |
| [duckdb/duckdb](https://github.com/duckdb/duckdb) | DuckDB is a high-performance analytical database system | C++ | 44.8k |
| [guilt/buse](https://github.com/guilt/buse) | Cross-platform userspace block device framework (Linux ublk / macOS DiskImages / Windows Virtual Disk API / BSD vnode disks + NBD + iSCSI) | Rust | 88 |
| [infino-ai/infino](https://github.com/infino-ai/infino) | Full-text, vector, hybrid and SQL search over one copy of your data. 2× faster than Lucene. No servers: the index is plain Parquet on S3 or… | Rust | 246 |
| [kividbio/kividb](https://github.com/kividbio/kividb) | A fast, multi-threaded Redis® and Valkey alternative written in Rust: drop-in compatible, with full-text and vector search built in | Rust | 1.1k |
| [kopia/kopia](https://github.com/kopia/kopia) | Cross-platform backup tool for Windows, macOS & Linux with fast, incremental backups, client-side end-to-end encryption, compression and da… | Go | 15.3k |
| [minio/minio](https://github.com/minio/minio) | MinIO is a high-performance, S3 compatible object store, open sourced under GNU AGPLv3 license. *(archived)* | Go | 61.3k |
| [paxa/postbird](https://github.com/paxa/postbird) | Open source PostgreSQL GUI client for macOS, Linux and Windows | TypeScript | 1.7k |
| [pocketbase/pocketbase](https://github.com/pocketbase/pocketbase) | Open Source realtime backend in 1 file *(archived)* | Go | 61.7k |
| [postgres/postgres](https://github.com/postgres/postgres) | Mirror of the official PostgreSQL GIT repository. Note that this is just a *mirror* - we don't work with pull requests on github. To contri… | C | 23.4k |
| [rclone/rclone](https://github.com/rclone/rclone) | "rsync for cloud storage" - Google Drive, S3, Dropbox, Backblaze B2, One Drive, Swift, Hubic, Wasabi, Google Cloud Storage, Azure Blob, Azu… | Go | 62.1k |
| [redis/redis](https://github.com/redis/redis) | For developers, who are building real-time data-driven applications, Redis is the preferred, fastest, and most feature-rich cache, data str… | C | 78.3k |
| [restic/restic](https://github.com/restic/restic) | Fast, secure, efficient backup program | Go | 38.5k |
| [seaweedfs/seaweedfs](https://github.com/seaweedfs/seaweedfs) | SeaweedFS is a distributed storage system for object storage (S3), file systems, Iceberg table buckets, and Lance vector buckets, designed… | Go | 36.9k |
| [shayanabbas1/dbdelve](https://github.com/shayanabbas1/dbdelve) | Fast and lightweight DB Client made in Rust and GPUI. | Rust | 3.1k |
| [sqlite/sqlite](https://github.com/sqlite/sqlite) | Official Git mirror of the SQLite source tree | C | 11.5k |
| [supabase/supabase](https://github.com/supabase/supabase) | The Postgres development platform. Supabase gives you a dedicated Postgres database to build your web, mobile, and AI applications. | TypeScript | 116.8k |
| [syncthing/syncthing](https://github.com/syncthing/syncthing) | Open Source Continuous File Synchronization | Go | 92.4k |
| [tursodatabase/libsql](https://github.com/tursodatabase/libsql) | libSQL is a fork of SQLite that is both Open Source, and Open Contributions. | C | 17.5k |
| [valkey-io/valkey](https://github.com/valkey-io/valkey) | A flexible distributed key-value database that is optimized for caching and other realtime workloads. | C | 28.2k |
| [welcome-to-the-sunny-side/misa77](https://github.com/welcome-to-the-sunny-side/misa77) | A compression library that ruthlessly prioritises decode throughput. misa77 offers much faster decompression than LZ4 and zstd at equivalen… | C++ | 561 |
| [zabaca/peat](https://github.com/zabaca/peat) | Peat: a fork of Neon's open-source serverless Postgres, kept on the latest PostgreSQL (19), with a Kubernetes operator. Not affiliated with… | Rust | 239 |

[Back to categories](#categories)

### Security, privacy, and reverse engineering

Security, privacy, and reverse-engineering tools.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [aditya1404sal/wasmdroid](https://github.com/aditya1404sal/wasmdroid) | Android 15, 16 and 17 (LineageOS 22.2, 23.2 and 24) running entirely in a browser tab, on a real Linux kernel compiled to WebAssembly. No i… | Go | 3k |
| [aggib/stroq](https://github.com/aggib/stroq) | Find known secrets in your AI coding agent sessions (Claude Code, Codex, Cursor), then guard the next one with local hooks that trace risky… | TypeScript | 264 |
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | Find vulnerabilities, misconfigurations, secrets, SBOM in containers, Kubernetes, code repositories, clouds and more | Go | 41.5k |
| [azzurriii/egron](https://github.com/azzurriii/egron) | Open source firewall and network monitor for macOS. | Swift | 372 |
| [bitwarden/server](https://github.com/bitwarden/server) | Bitwarden infrastructure/backend (API, database, Docker, etc). | C# | 20.9k |
| [cybedefend/cybedefend](https://github.com/cybedefend/cybedefend) | Agentic ASPM, the open source Snyk alternative. A full security audit in one command | TypeScript | 690 |
| [dani-garcia/vaultwarden](https://github.com/dani-garcia/vaultwarden) | Unofficial Bitwarden compatible server written in Rust, formerly known as bitwarden_rs | Rust | 73.7k |
| [devzeroo/packettriage](https://github.com/devzeroo/packettriage) | See what is wrong with your network, from a PCAP. More than 300 signatures for troubleshooting and DFIR, root cause, investigation graph, w… | JavaScript | 1.1k |
| [ds-kimi/keytremor](https://github.com/ds-kimi/keytremor) | Your MacBook can feel what you type: reads keystrokes from the built-in motion sensor (accelerometer + gyroscope). A browser game, the full… | Python | 831 |
| [Eglantine-Community/Eglantine](https://github.com/Eglantine-Community/Eglantine) | A free and open-source Nintendo Switch 2 emulator derived from Eden, yuzu and Sudachi. Available for Windows, Linux, macOS and Android. *(renamed from djihads80/eglantine)* | C++ | 7k |
| [erkamyaman/rea-games](https://github.com/erkamyaman/rea-games) | Reverse-engineer any game, rebuild it in any engine (web, Rust, Godot) and prove the rebuild plays the same, frame by frame. Behavior specs… | TypeScript | 986 |
| [erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything) | Find the holes before someone else does. A security reviewer for your code and your AI agent: 110 rules · 9 languages · 15 lockfile formats… | Rust | 1.4k |
| [filosottile/age](https://github.com/filosottile/age) | A simple, modern and secure encryption tool (and Go library) with small explicit keys, no config options, and UNIX-style composability. | Go | 25.2k |
| [finic-ai/kairos](https://github.com/finic-ai/kairos) | Real time event intelligence, fraud and risk decisioning for financial behavior. | TypeScript | 296 |
| [frida/frida](https://github.com/frida/frida) | Main repo for hosting release binaries | Meson | 23.4k |
| [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | f*ck_data_brokers.py is a free, open-source Python script that sends opt-out and deletion requests to data brokers on your behalf. | Python | 15k |
| [getsops/sops](https://github.com/getsops/sops) | Simple and flexible tool for managing secrets | Go | 24.2k |
| [gezine/civswitch](https://github.com/gezine/civswitch) | Nintendo Switch userland code execution using Civilization 7 game cartridge | JavaScript | 817 |
| [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks) | Find secrets with Gitleaks | Go | 32.3k |
| [gothamor/gta-vcs-recomp](https://github.com/gothamor/gta-vcs-recomp) | A native Windows and Linux port of Grand Theft Auto: Vice City Stories (PS2, USA, SLUS-21590), made by recompiling the game's PS2 executabl… | C++ | 909 |
| [hashicorp/vault](https://github.com/hashicorp/vault) | A tool for secrets management, encryption as a service, and privileged access management | Go | 36.7k |
| [hedgerow-dev/coldframe](https://github.com/hedgerow-dev/coldframe) | Low-interaction honeypot for supermarket refrigeration controllers (Danfoss AK-SM 800A, Dixell XWEB 500) | Python | 81 |
| [hevnsnt/cvengine](https://github.com/hevnsnt/cvengine) | AI-first external attack surface assessment with continuous discovery, evidence-based vulnerability validation, and developer-agent MCP int… | Python | 985 |
| [hikaku-io/hikaku-extension](https://github.com/hikaku-io/hikaku-extension) | Open-source browser extension that flags AI-generated images and video as you browse. Runs entirely on your device. Chrome, Edge and Firefo… | JavaScript | 395 |
| [interplains/zero-breach-toolkit](https://github.com/interplains/zero-breach-toolkit) | Free, offline checks for known mercenary spyware on Windows, Mac, Linux, iPhone and Android - plus the doors left open, suspicious links, e… | Python | 5.7k |
| [jhaizhou-ops/s2arm](https://github.com/jhaizhou-ops/s2arm) | Run your own Switch games natively on iPhone, iPad, Mac and Android (Beta): game code rewritten to ARM64, graphics direct to Metal on Apple… | C# | 5.6k |
| [juanfont/headscale](https://github.com/juanfont/headscale) | An open source, self-hosted implementation of the Tailscale control server | Go | 47.6k |
| [juneyaooo/rea-video](https://github.com/juneyaooo/rea-video) | Reverse-engineer any video, shot by shot: filmed, AI-generated or coded, and how to remake it. Breakdowns in the open VIDEO.md format. 逆向一切… | Python | 23.5k |
| [katrielmoses/voidaccess](https://github.com/katrielmoses/voidaccess) | Self-hosted dark web OSINT platform. Automated threat intelligence from query to graph in 13 steps. Free alternative to Recorded Future, Da… | Python | 1.2k |
| [keepassxreboot/keepassxc](https://github.com/keepassxreboot/keepassxc) | KeePassXC is a cross-platform community-driven port of the Windows application “KeePass Password Safe”. | C++ | 31.1k |
| [lxe/phoneuse](https://github.com/lxe/phoneuse) | See and operate an unmodified iPhone from a Linux PC: AirPlay mirror in, Bluetooth HID mouse/keyboard out, plus a CLI and skill for agents. | Python | 765 |
| [manifold-security/chicane](https://github.com/manifold-security/chicane) | Deception proxy & honeypot for AI attackers. Trap autonomous agents in infinite labyrinths, canary creds & shadow writes (0 false positives… | Go | 347 |
| [mitmproxy/mitmproxy](https://github.com/mitmproxy/mitmproxy) | An interactive TLS-capable intercepting HTTP proxy for penetration testers and software developers. | Python | 48.3k |
| [naryuki/droidmony](https://github.com/naryuki/droidmony) | HarmonyOS as an ordinary app on arm64 Android phones: no VM, no root | Kotlin | 3.6k |
| [nationalsecurityagency/ghidra](https://github.com/nationalsecurityagency/ghidra) | Ghidra is a software reverse engineering (SRE) framework | Java | 104.7k |
| [nmap/nmap](https://github.com/nmap/nmap) | Nmap - the Network Mapper. Github mirror of official SVN repository. | C | 14.4k |
| [nvidia/garak](https://github.com/nvidia/garak) | the LLM vulnerability scanner | Python | 13.9k |
| [openai/php2shell-checker](https://github.com/openai/php2shell-checker) | Node script plus Codex skills that check a website or local PHP binary against the patched-version cutoff for the php2shell vulnerabilities… *(vault note)* | JavaScript | 1.5k |
| [openbao/openbao](https://github.com/openbao/openbao) | OpenBao is a software solution to manage, store, and distribute sensitive data including secrets, certificates, and keys. | Go | 9.9k |
| [openssl/openssl](https://github.com/openssl/openssl) | General purpose TLS and crypto library | C | 31.8k |
| [osert-org/osert-suite](https://github.com/osert-org/osert-suite) | OSERT Suite: free and open-source web security testing. Intercepting proxy, Repeater, Intruder, Collaborator and a built-in ZAP scanner. Li… | Java | 3.4k |
| [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei) | Nuclei is a fast, customizable vulnerability scanner powered by the global security community and built on a simple YAML-based DSL, enablin… | Go | 34.2k |
| [protectai/llm-guard](https://github.com/protectai/llm-guard) | The Security Toolkit for LLM Interactions *(archived)* | Python | 3.2k |
| [prototux/aare](https://github.com/prototux/aare) | An open-source reimplementation of the phone side of Android Auto | Kotlin | 1k |
| [radareorg/radare2](https://github.com/radareorg/radare2) | UNIX-like reverse engineering framework and command-line toolset | C | 25.8k |
| [reukix/reloc](https://github.com/reukix/reloc) | iOS accessory-level location simulator(iAP2 / MFi-v3 / NMEA) | Swift | 6k |
| [rizinorg/cutter](https://github.com/rizinorg/cutter) | Free and Open Source Reverse Engineering Platform powered by rizin | C++ | 20.5k |
| [root0ne/gguf-radar](https://github.com/root0ne/gguf-radar) | Checks LLM model files for hidden malware and poisoned chat templates without running them, and builds clean copies of GGUF files. | Python | 1.1k |
| [sai2fast/zword](https://github.com/sai2fast/zword) | The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes. | Rust | 7.5k |
| [semgrep/semgrep](https://github.com/semgrep/semgrep) | Lightweight static analysis for many languages. Find bug variants with patterns that look like source code. | C | 18.6k |
| [shagg88/cogbox](https://github.com/shagg88/cogbox) | Launcher for native Windows ports of Gears of War 2, 3 and Judgment made by statically recompiling the Xbox 360 code to C++, with its own D… *(vault note)* *(repository unavailable)* | n/a | n/a |
| [Snapintosh/Snapintosh](https://github.com/Snapintosh/Snapintosh) | EL2 hypervisor and toolchain that boots macOS on the ASUS A16 (Snapdragon X2 Elite), with an Adreno Metal/IOGPU stack *(renamed from acelogic/snapintosh)* | Python | 1.4k |
| [storytold/craft-anything](https://github.com/storytold/craft-anything) | Craft Anything: understand how any software works, and craft your own. | Rust | 58.5k |
| [tailscale/tailscale](https://github.com/tailscale/tailscale) | The easiest, most secure way to use WireGuard and 2FA. | Go | 42.2k |
| [theorem-labs/oss-verify-proofs](https://github.com/theorem-labs/oss-verify-proofs) | Theorem statements about OSS-Fuzz fuzz targets as compiled RISC-V binaries, and machine-checked Rocq proofs of them | Rocq Prover | 253 |
| [ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections) | Detection rules, IOCs and randomized cloud decoys for AI agent attack frameworks: ARTEX, Cairn, PentAGI, HexStrike, CyberStrikeAI, Strix, H… | Python | 2.6k |
| [tiann/idroid](https://github.com/tiann/idroid) | Run unmodified iOS natively on Android, in an ordinary app. Also iPadOS, macOS, watchOS and tvOS. No root, no emulation. | C++ | 25.6k |
| [trufflesecurity/trufflehog](https://github.com/trufflesecurity/trufflehog) | Find, verify, and analyze leaked credentials | Go | 30.5k |
| [valentderah/totk-pc-recomp](https://github.com/valentderah/totk-pc-recomp) | Static recompilation of The Legend of Zelda: Tears of the Kingdom to native Windows and Linux x86-64, with a Vulkan renderer. Game files no… | C | 9.6k |
| [verlintas/noir](https://github.com/verlintas/noir) | 手机隐私审计：用 adb 扫出 Android 应用的权限、上报端点与数据流向，并给出可回滚的处置。Desktop Android leak audit: permissions, endpoints, data flows, reversible fixes. | Kotlin | 4k |
| [villagers654/venture](https://github.com/villagers654/venture) | The Meta Quest emulator. Play the Quest games you own on PC, Steam Frame, Pimax, Pico, & more. | C++ | 612 |
| [w1lliam1338/devmp](https://github.com/w1lliam1338/devmp) | VMProtect devirtualizer: turns virtualized functions of x64 programs back into native code and writes a working exe. Works on VMProtect 3.8… | C++ | 247 |
| [wireshark/wireshark](https://github.com/wireshark/wireshark) | Read-only mirror of Wireshark's Git repository at https://gitlab.com/wireshark/wireshark. You're welcome to submit pull requests there. | C | 10.8k |
| [x64dbg/x64dbg](https://github.com/x64dbg/x64dbg) | An open-source user mode debugger for Windows. Optimized for reverse engineering and malware analysis. | C++ | 50.8k |
| [ybblab/Jiumi](https://github.com/ybblab/Jiumi) | 揪咪 Jiumi：开源安卓应用行为监测与管理 App，查看权限访问和网络活动。Android app activity & privacy monitor. No root required. | Kotlin | 3.7k |

[Back to categories](#categories)

### Programming languages, compilers, and developer tooling

Programming languages, compilers, and developer tooling.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [afk-surf/xnulinux](https://github.com/afk-surf/xnulinux) | XNU as a loadable kernel module inside Linux (macOS personality for arm64 Linux) | C | 7.1k |
| [anomalyco/blood](https://github.com/anomalyco/blood) | A stupidly fast language for building anything. | C | 35.7k |
| [anthropics/rattle](https://github.com/anthropics/rattle) | Rust-like, dependently-typed systems programming language from Anthropic featuring the AnTT proof assistant, a formal x86/Linux model, and… *(vault note)* | Rust | 34.9k |
| [apakottur/unref](https://github.com/apakottur/unref) | An extremely fast Python dead code finder, written in Rust. | Rust | 211 |
| [arktypeio/arktype](https://github.com/arktypeio/arktype) | TypeScript's smallest, fastest validator. One prompt away. | TypeScript | 8k |
| [astral-sh/ruff](https://github.com/astral-sh/ruff) | An extremely fast Python linter and code formatter, written in Rust. | Rust | 52.4k |
| [astral-sh/uv](https://github.com/astral-sh/uv) | An extremely fast Python package and project manager, written in Rust. | Rust | 94.2k |
| [biomejs/biome](https://github.com/biomejs/biome) | A toolchain for web projects, aimed to provide functionalities to maintain them. Biome offers formatter and linter, usable via CLI and LSP. | Rust | 26.7k |
| [bytecodealliance/wasmtime](https://github.com/bytecodealliance/wasmtime) | A lightweight WebAssembly runtime that is fast, secure, and standards-compliant | Rust | 19.1k |
| [denoland/deno](https://github.com/denoland/deno) | A modern runtime for JavaScript and TypeScript. | Rust | 109.2k |
| [deterministic-machines/deslop-please](https://github.com/deterministic-machines/deslop-please) | Bring (back) sanity to your code | Rust | 2.1k |
| [devvmhq/devvm](https://github.com/devvmhq/devvm) | One VM for every project. An isolated sandbox with your project’s toolchain, ready for you or a coding agent to start coding | Go | 958 |
| [egoist/mygo](https://github.com/egoist/mygo) | Develop desktop apps with native UI or web frontend in Go | Go | 9.2k |
| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | Find slow code, see the evidence, and check whether your fix worked. For developers and AI coding agents. | Rust | 8.8k |
| [el4cteo/shrink-anything](https://github.com/el4cteo/shrink-anything) | Find dead code, unused dependencies and assets across 25 languages. Review the diff, run your tests on a copy and undo changes from the CLI… | TypeScript | 669 |
| [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything) | Rewrite your app in Rust, piece by piece, checked against the original at every step. Claude Code plugin and skill that also works in Codex… | Rust | 19.1k |
| [eunomia-bpf/ebpfos](https://github.com/eunomia-bpf/ebpfos) | Compile Linux into eBPF and make it a dynamically composable operating system | Python | 438 |
| [everettjf/pocketnt](https://github.com/everettjf/pocketnt) | Run Windows programs on Android without a virtual machine: ARM64 natively, x64 and 32-bit x86 with Windows' own translator. A user-mode NT… | C++ | 5.2k |
| [exoharness/firecracker-macos](https://github.com/exoharness/firecracker-macos) | Firecracker as a native macOS process on Apple Silicon, for development | Rust | 163 |
| [finiteloop/truss](https://github.com/finiteloop/truss) | Truss is a programming language designed for agent-written software | Rust | 965 |
| [firenook-dev/firenook](https://github.com/firenook-dev/firenook) | A faster drop-in replacement for the Firebase Local Emulator Suite: keep your firebase.json, SDKs and ports, and get 40× faster writes, 10×… | Rust | 133 |
| [golang/go](https://github.com/golang/go) | The Go programming language | Go | 138.8k |
| [infinityfactory/nfps](https://github.com/infinityfactory/nfps) | A first-person shooter engine for the NES, in 6502 assembly for the MMC5: walls in perspective made of 13,700 tiles, sprites, music, 30 to… | Python | 39 |
| [ivankovic/omnidiff](https://github.com/ivankovic/omnidiff) | Fast, robust, accurate diffing | Rust | 1.7k |
| [jacksondam/32silicon](https://github.com/jacksondam/32silicon) | Run 32-bit Intel Mac apps and games on Apple silicon, without Rosetta. Custom OpenGL-to-Metal layer. Breakthrough performance and rapidly i… | C | 375 |
| [jdx/mise](https://github.com/jdx/mise) | dev tools, env vars, task runner | Rust | 37.7k |
| [libracoder/kiri](https://github.com/libracoder/kiri) | A drop-in Rust container runtime and free Docker alternative, with full Docker Engine compatibility, Kubernetes CRI v1 and --GPU passthroug… | Rust | 20k |
| [llvm/llvm-project](https://github.com/llvm/llvm-project) | The LLVM Project is a collection of modular and reusable compiler and toolchain technologies. | LLVM | 42.1k |
| [makepad/relax](https://github.com/makepad/relax) | Relax Rust JIT | Rust | 753 |
| [matheuzgomes/gawain](https://github.com/matheuzgomes/gawain) | Every Python type declared, every covenant kept. | Rust | 54 |
| [microsoft/typescript](https://github.com/microsoft/typescript) | TypeScript is a superset of JavaScript that compiles to clean JavaScript output. | Go | 112.3k |
| [nixos/nixpkgs](https://github.com/nixos/nixpkgs) | Nix Packages collection & NixOS | Nix | 27.5k |
| [nodejs/node](https://github.com/nodejs/node) | Node.js JavaScript runtime | JavaScript | 122.9k |
| [oven-sh/bun](https://github.com/oven-sh/bun) | Incredibly fast JavaScript runtime, bundler, test runner, and package manager – all in one | Rust | 97.8k |
| [pg83/str](https://github.com/pg83/str) | Standalone x86-64 string and memory library in a custom SIMD DSL, pure-Python ELF compiler, SMT/Lean 4 proofs, and ML dispatch | Python | 103 |
| [pithings/unkernel](https://github.com/pithings/unkernel) | A real Linux kernel, compiled to WebAssembly. It boots to a shell in less than a second. | TypeScript | 8.2k |
| [portable-markdown/pmd-rs](https://github.com/portable-markdown/pmd-rs) | The reference implementation of Portable Markdown (PMD) in Rust | Rust | 516 |
| [praveenperera/warpspec](https://github.com/praveenperera/warpspec) | Beta GPU and multi-core CPU explicit-state model checker for TLA+, compiled from spec to Rust and PTX | Rust | 94 |
| [python/cpython](https://github.com/python/cpython) | The Python programming language | Python | 77.1k |
| [rauchg/xeet](https://github.com/rauchg/xeet) | X posts rendered to PNG without a browser, in safe Rust and WebAssembly. | Rust | 165 |
| [reylosql/reylo](https://github.com/reylosql/reylo) | Import .sql files into TypeScript with full type inference and zero codegen. *(renamed from colinhacks/reylo)* | Rust | 2.1k |
| [rfgplk/fibmalloc](https://github.com/rfgplk/fibmalloc) | an ultra low-latency, Fibonacci Forest memory allocator | C++ | 208 |
| [rivet-dev/open-orange](https://github.com/rivet-dev/open-orange) | Run Cloudflare Workers and Durable Objects unchanged on AWS, GCP, Azure or your own servers. | TypeScript | 993 |
| [roanbrand/espix](https://github.com/roanbrand/espix) | A Unix(-like) kernel/runtime environment for ESP32, built on ESP-IDF. | C | 317 |
| [rust-lang/rust](https://github.com/rust-lang/rust) | Empowering everyone to build reliable and efficient software. | Rust | 122.8k |
| [rustyardorg/rustyard](https://github.com/rustyardorg/rustyard) | Free, open-source app store and package manager for Rust apps. Includes an MCP server for AI agents, a REST API and an open registry. | Rust | 2.2k |
| [rysana-os/ftlc](https://github.com/rysana-os/ftlc) | FTLC is a C and C++ compiler | C++ | 2.3k |
| [scarletkc/colab-playground](https://github.com/scarletkc/colab-playground) | A desktop app for the Google Colab CLI: accounts, GPU sessions with cost guards, port forwarding and plugins. | Rust | 752 |
| [springcraft-ai/springrep](https://github.com/springcraft-ai/springrep) | An exact B-rep geometry kernel in Rust | Rust | 129 |
| [staryone/motlab](https://github.com/staryone/motlab) | Video as code: canvas scenes rendered with WebCodecs in headless Chrome, a review viewer, and agent skills that build the video from your r… | JavaScript | 843 |
| [tenderlove/zruby](https://github.com/tenderlove/zruby) | A Ruby implementation in Zig | Zig | 422 |
| [tractordev/webframe](https://github.com/tractordev/webframe) | Run a web page like a program | Go | 299 |
| [tree-sitter/tree-sitter](https://github.com/tree-sitter/tree-sitter) | An incremental parsing system for programming tools | Rust | 27.9k |
| [typenoon/tsn](https://github.com/typenoon/tsn) | A TypeScript subset compiled ahead-of-time to native executables via C | C | 163 |
| [vercel-labs/tui](https://github.com/vercel-labs/tui) | Fast terminal apps in TypeScript, compiled to native | TypeScript | 1.1k |
| [watchgoose-dev/watchgoose](https://github.com/watchgoose-dev/watchgoose) | A Watchman-like file watcher with an uncompromising focus on correctness. | Rust | 47 |
| [webassembly/spec](https://github.com/webassembly/spec) | WebAssembly specification, reference interpreter, and test suite. | WebAssembly | 3.5k |
| [Weft-Rust/Weft](https://github.com/Weft-Rust/Weft) | Voxel sandbox engine in Rust and Vulkan where the base game is itself a mod built only on the public SDK. *(vault note)* *(renamed from vortexso4/weft)* | Rust | 423 |
| [windysha/windroid](https://github.com/windysha/windroid) | Run unmodified Windows 10 Mobile (ARM64) natively on Android, inside an ordinary app. No root, no virtual machine. | C++ | 1.5k |
| [yigit-art/quartile](https://github.com/yigit-art/quartile) | A compiled language for data that checks your script against your real data before running it | Rust | 4 |
| [zaneris/passenger](https://github.com/zaneris/passenger) | A free, open-source IDE for C# and .NET on Windows, macOS and Linux: step back debugging, Hot Reload, a CPU and memory profiler, database t… | C# | 2.7k |
| [zhinea/tinydroid](https://github.com/zhinea/tinydroid) | An entire Android emulator in 50 MB of RAM. Runs Android 11 apps in one process, without a virtual machine, on Windows, Linux and in the br… | Rust | 5.3k |
| [ziglang/zig](https://github.com/ziglang/zig) | Moved to Codeberg | Zig | 43.4k |

[Back to categories](#categories)

### Web development and application frameworks

Web development and application frameworks.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [3merillon/mote](https://github.com/3merillon/mote) | Whole worlds drawn as Gaussian splats made straight from a density field, in WebGPU. | TypeScript | 503 |
| [azakhary/humanoit](https://github.com/azakhary/humanoit) | Open-source 3D character editor for body and face sculpting, strand-based hair grooming, garment design and animation. | JavaScript | 9.5k |
| [bigskysoftware/htmx](https://github.com/bigskysoftware/htmx) | </> htmx - high power tools for HTML | JavaScript | 49.7k |
| [ch-bas/rocketbox-threejs](https://github.com/ch-bas/rocketbox-threejs) | The Microsoft Rocketbox avatars (115 rigged humans, MIT) as optimised glTF for three.js, with a small loader | JavaScript | 158 |
| [django/django](https://github.com/django/django) | The Web framework for perfectionists with deadlines. | Python | 90.5k |
| [electron/electron](https://github.com/electron/electron) | Build cross-platform desktop apps with JavaScript, HTML, and CSS | C++ | 124.7k |
| [fastapi/fastapi](https://github.com/fastapi/fastapi) | FastAPI framework, high performance, easy to learn, fast to code, ready for production | Python | 106k |
| [flutter/flutter](https://github.com/flutter/flutter) | Flutter makes it easy and fast to build beautiful apps for mobile and beyond | Dart | 182k |
| [gohugoio/hugo](https://github.com/gohugoio/hugo) | The world’s fastest framework for building websites. | Go | 91.1k |
| [honojs/hono](https://github.com/honojs/hono) | Web framework built on Web Standards | TypeScript | 33.8k |
| [hyp3rclaw/crayon-humans](https://github.com/hyp3rclaw/crayon-humans) | Open-source 3D character creator & animation editor in the browser — zero install, 2,113+ animations, cloth sim, sculpting, scriptable by A… | JavaScript | 187 |
| [IanCadle/Ultra-Water](https://github.com/IanCadle/Ultra-Water) | Real-time FFT ocean renderer for three.js (WebGL2): shore breakers, foam, caustics, underwater rendering and buoyancy at 170–300 fps | JavaScript | 769 |
| [ktiays/uiui](https://github.com/ktiays/uiui) | UIKit-style cross-platform C++20 UI framework with views, controls, navigation, gestures, spring animations, and glass materials for iOS, m… | C++ | 554 |
| [laravel/framework](https://github.com/laravel/framework) | Laravel is a web application framework with expressive, elegant syntax. | PHP | 35.4k |
| [livliv-dev/player](https://github.com/livliv-dev/player) | A lightweight 2.5D character player for the web, with lip sync and webcam face tracking. | TypeScript | 1.8k |
| [lovisdotio/cloud-lab](https://github.com/lovisdotio/cloud-lab) | Volumetric clouds in WebGL 2. Seeded formations, animated airflow and a real-time lighting pipeline. | JavaScript | 1.1k |
| [made-in-common/img-auto-parallax](https://github.com/made-in-common/img-auto-parallax) | An <img> drop-in WebComponent that brings any photo to life with depth and parallax effects, right on the device. | TypeScript | 1.2k |
| [made-in-common/sketch-svg-match](https://github.com/made-in-common/sketch-svg-match) | Freehand sketch and visual similarity matching engine for SVG icons | TypeScript | 415 |
| [meshy-dev/threert](https://github.com/meshy-dev/threert) | Three.js at full power, native everywhere: hardware ray tracing, virtual geometry and RTX Mega Geometry for your three.js scene, in native… | TypeScript | 1.2k |
| [polishedsh/islandcn](https://github.com/polishedsh/islandcn) | The open-source Dynamic Island for React, installed with shadcn. | TypeScript | 929 |
| [r44vc0rp/dashsplat](https://github.com/r44vc0rp/dashsplat) | Turn a car's dashcam footage into a 3D world you can drive through again: Gaussian splats, a 1 cm road atlas, tracked vehicles and a diffus… | Python | 480 |
| [rails/rails](https://github.com/rails/rails) | Ruby on Rails | Ruby | 59.3k |
| [react/react](https://github.com/react/react) | The library for web and native user interfaces. | JavaScript | 251.8k |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | Composable, accessible components with thoughtful defaults. Build your own component library with code you can customize, extend, and make… | TypeScript | 132.3k |
| [sudo-kw/wasmshake](https://github.com/sudo-kw/wasmshake) | Zero-dependency WebAssembly tree-shaker in Odin + post-AST TypeScript bundler plugins (Vite/Rollup/Rolldown/esbuild) | Odin | 443 |
| [sveltejs/svelte](https://github.com/sveltejs/svelte) | web development for the rest of us | JavaScript | 90.7k |
| [tailwindlabs/tailwindcss](https://github.com/tailwindlabs/tailwindcss) | A utility-first CSS framework for rapid UI development. | TypeScript | 99.5k |
| [tauri-apps/tauri](https://github.com/tauri-apps/tauri) | Build smaller, faster, and more secure desktop and mobile applications with a web frontend. | Rust | 114.5k |
| [vercel/ai](https://github.com/vercel/ai) | The AI Toolkit for TypeScript. From the creators of Next.js, the AI SDK is a free open-source library for building AI-powered applications… | TypeScript | 28.8k |
| [vercel/next.js](https://github.com/vercel/next.js) | The React Framework | JavaScript | 144.3k |
| [vitejs/vite](https://github.com/vitejs/vite) | Next generation frontend tooling. It's fast! | TypeScript | 85.2k |
| [vuejs/core](https://github.com/vuejs/core) | Vue.js is a progressive, incrementally-adoptable JavaScript framework for building UI on the web. | TypeScript | 55.7k |
| [wesbos/3d-model-anything](https://github.com/wesbos/3d-model-anything) | Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explore them in a browser. | Swift | 3.8k |
| [wevm/ondine](https://github.com/wevm/ondine) | Fast and simple diagrams. | Rust | 460 |
| [withastro/astro](https://github.com/withastro/astro) | The web framework for content-driven websites. | TypeScript | 65.2k |

[Back to categories](#categories)

### Self-hosted applications and infrastructure

Self-hosted applications and infrastructure you can run yourself.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [adguardteam/adguardhome](https://github.com/adguardteam/adguardhome) | Network-wide ads & trackers blocking DNS server | Go | 39.7k |
| [andylizf/open-daytona](https://github.com/andylizf/open-daytona) | Self-hosted sandboxes for agent RL on Slurm clusters: rootless gVisor, no Docker, no root, driven by the unmodified Daytona Python SDK. | Python | 359 |
| [caddyserver/caddy](https://github.com/caddyserver/caddy) | Fast and extensible multi-platform HTTP/1-2-3 web server with automatic HTTPS | Go | 80.7k |
| [clever-mechanisms/bambu-bar](https://github.com/clever-mechanisms/bambu-bar) | Native macOS, Windows & Linux (GNOME, KDE Plasma, Omarchy) menu bar & tray monitor for Bambu Lab 3D printers: progress, floating camera, de… | C# | 274 |
| [coollabsio/coolify](https://github.com/coollabsio/coolify) | An open-source, self-hostable PaaS alternative to Vercel, Heroku & Netlify that lets you easily deploy static sites, databases, full-stack… | PHP | 68.9k |
| [dellarb/registreasy](https://github.com/dellarb/registreasy) | Lightweight, self-hosted Docker image registry. One container, two simple accounts, optional public pulls. | Python | 135 |
| [dokku/dokku](https://github.com/dokku/dokku) | A docker-powered PaaS that helps you build and manage the lifecycle of applications | Go | 32.3k |
| [egoist/tinytraffic](https://github.com/egoist/tinytraffic) | self-host web analytics in a single binary | Go | 268 |
| [freshrss/freshrss](https://github.com/freshrss/freshrss) | A free, self-hostable news aggregator… | PHP | 16.9k |
| [fzakaria/tabernetes](https://github.com/fzakaria/tabernetes) | A Kubernetes cluster whose nodes are browser tabs | Go | 403 |
| [giovantenne/nixorium](https://github.com/giovantenne/nixorium) | Manages a multi-PC NixOS lab, optimized for network installation (Netboot) with no internet access and a master PC acting as the local cont… | Go | 291 |
| [goauthentik/authentik](https://github.com/goauthentik/authentik) | The authentication glue you need. | Python | 26.9k |
| [holyarrs/holyarrs](https://github.com/holyarrs/holyarrs) | One self-hosted app replaces your entire media stack: shows, movies, music, subtitles, requests and downloads in one container. | Go | 4.6k |
| [hyscaler/hyscribe](https://github.com/hyscaler/hyscribe) | HyScribe: Drop-in WordPress Rust replacement | Rust | 1k |
| [igorsyrbu/openboard](https://github.com/igorsyrbu/openboard) | A modern local-first project manager for Mac, Windows, and Linux, with a CLI and MCP server for AI agents. | Rust | 2.4k |
| [immich-app/immich](https://github.com/immich-app/immich) | High performance self-hosted photo and video management solution. | TypeScript | 125k |
| [jakobhviid/verso](https://github.com/jakobhviid/verso) | Verso for Immich: a native app for your Immich library on the iPhone, the iPad, the Apple TV, the Mac and Linux, with phone backup and the… | Swift | 92 |
| [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | The Free Software Media System - Server Backend & API | C# | 61.2k |
| [jizizr/uulan](https://github.com/jizizr/uulan) | Low-latency LAN remote desktop for Windows and macOS | Rust | 438 |
| [k3s-io/k3s](https://github.com/k3s-io/k3s) | Lightweight Kubernetes | Go | 34.9k |
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | Open Source Identity and Access Management For Modern Applications and Services | Java | 38.8k |
| [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) | Production-Grade Container Scheduling and Management | Go | 128.1k |
| [lonewolf-im/lonewolf](https://github.com/lonewolf-im/lonewolf) | XMPP with teeth | Rust | 136 |
| [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma) | A fancy self-hosted monitoring tool | JavaScript | 96.2k |
| [marselnenaj/tachyon](https://github.com/marselnenaj/tachyon) | A world geocoder in a single Rust binary. Nearly 10x smaller than Photon, 3,250 req/s on 8 GB RAM, 625 req/s on 2 GB RAM, drop-in Photon AP… | Rust | 484 |
| [maxgramser/homeassistant_espscreen](https://github.com/maxgramser/homeassistant_espscreen) | Tessera: beautiful, easy touch screens for Home Assistant on affordable ESP32 panels, 2.8 to 10.1 inch (CYD, Guition, Waveshare). Drag-and-… | Python | 2.2k |
| [miniflux/v2](https://github.com/miniflux/v2) | Minimalist and opinionated feed reader | Go | 10.1k |
| [mr-karan/paraph](https://github.com/mr-karan/paraph) | Google Docs-style collaboration for Markdown, self-hosted. Real-time co-editing, comments, suggest mode and approvals, with MCP for AI agen… | Rust | 255 |
| [nextcloud/server](https://github.com/nextcloud/server) | Nextcloud server, a safe home for all your data | PHP | 38.1k |
| [nginx/nginx](https://github.com/nginx/nginx) | The official NGINX Open Source repository. | C | 34.8k |
| [ngxson/esp32-usb-to-airprint](https://github.com/ngxson/esp32-usb-to-airprint) | Add AirPrint / AirScan support to your old printer, using just a cheap ESP32-S3 | C | 422 |
| [nitrosend/nitromta](https://github.com/nitrosend/nitromta) | The open-source Amazon SES replacement. Built in Rust. | Rust | 127 |
| [opentodoapp/opentodo](https://github.com/opentodoapp/opentodo) | Your tasks, your server. An open-source, local-first task manager you can host yourself. Everything you expect from a commercial task app,… | TypeScript | 2.3k |
| [opentofu/opentofu](https://github.com/opentofu/opentofu) | OpenTofu lets you declaratively manage your cloud infrastructure. | Go | 31.4k |
| [oxydizer/rediwm](https://github.com/oxydizer/rediwm) | An independent Wayland desktop environment for Linux and FreeBSD. | Zig | 315 |
| [paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) | A community-supported open-source document management system: scan, index and archive all your documents | Python | 50.2k |
| [pi-hole/pi-hole](https://github.com/pi-hole/pi-hole) | A black hole for Internet advertisements | Shell | 63.2k |
| [plainprince/pwb](https://github.com/plainprince/pwb) | PlainWeb: a Rust-based decentralized, serverless web stack: onion routed domains, peer-attested credit economy, blind-signature privacy, CR… | Rust | 218 |
| [portainer/portainer](https://github.com/portainer/portainer) | Making Docker and Kubernetes management easy. | TypeScript | 39.1k |
| [prusa3d/prusa-connect](https://github.com/prusa3d/prusa-connect) | Prusa Connect: a local server for your printers | Go | 426 |
| [reason-machines/aspen](https://github.com/reason-machines/aspen) | A self-hostable Git server for agent-scale traffic: packs in object storage, per-branch history in Postgres. Pre-alpha. | Rust | 144 |
| [sahenjp/RustXNG-old](https://github.com/sahenjp/RustXNG-old) | Archived RustXNG mirror. Development continues at https://github.com/RustXNG/RustXNG. *(archived)* | Rust | 3 |
| [seearms/keystone](https://github.com/seearms/keystone) | A free, open-source virtual AI Key and AI Port for UniFi Protect: plain-English search, event descriptions and third-party camera detection… | Python | 1.8k |
| [serveroshq/panel](https://github.com/serveroshq/panel) | The open source ServerOS panel: one place to run the Linux servers you already own. | PHP | 1.5k |
| [sol1560/captae](https://github.com/sol1560/captae) | Local media downloader and library for macOS, Windows and Linux, with a browser extension and an MCP server for AI assistants | Rust | 2.8k |
| [sqlpxc/airhand](https://github.com/sqlpxc/airhand) | Low-latency remote desktop in Rust. Connect directly on your LAN or run your own relay. Stream at up to 120 fps over QUIC with end-to-end e… | Rust | 2.7k |
| [traefik/traefik](https://github.com/traefik/traefik) | The Cloud Native Application Proxy | Go | 66.3k |
| [tuct/alpstuga-esphome](https://github.com/tuct/alpstuga-esphome) | IKEA ALPSTUGA air quality sensor: settable temperature offset and all values over Wi-Fi via ESPHome, with a XIAO ESP32-C3 on the SEN63C I²C… | C++ | 99 |
| [wesbos/freshbos](https://github.com/wesbos/freshbos) | Self-hosted invoicing and accounting software for Freshbooks refugees | TypeScript | 514 |

[Back to categories](#categories)

### Observability, testing, and debugging

Observability, testing, and debugging tools.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [anomalyco/tear](https://github.com/anomalyco/tear) | Deterministic simulation and model-based testing. Verify your code. | TypeScript | 2.4k |
| [arize-ai/phoenix](https://github.com/arize-ai/phoenix) | AI Observability & Evaluation | Python | 12.9k |
| [brendangregg/flamegraph](https://github.com/brendangregg/flamegraph) | Stack trace visualizer | Perl | 19.9k |
| [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | The LLM Evaluation Framework | Python | 20.6k |
| [danielwh2/dormer](https://github.com/danielwh2/dormer) | A deterministic rendering engine in Rust, with WebKit views and hardware media for macOS. | Rust | 496 |
| [doneitp1/depbisect](https://github.com/doneitp1/depbisect) | Find dependency-update combinations that break your tests in reproducible clean Python environments. | Python | 266 |
| [getsentry/sentry](https://github.com/getsentry/sentry) | Developer-first error tracking and performance monitoring | Python | 46.1k |
| [grafana/grafana](https://github.com/grafana/grafana) | The open and composable observability and data visualization platform. Visualize metrics, logs, and traces from multiple sources like Prome… | Go | 78.7k |
| [grafana/k6](https://github.com/grafana/k6) | A modern load testing tool, using Go and JavaScript | Go | 32.7k |
| [grafana/loki](https://github.com/grafana/loki) | Like Prometheus, but for logs. | Go | 29.7k |
| [iovisor/bcc](https://github.com/iovisor/bcc) | BCC - Tools for BPF-based Linux IO analysis, networking, monitoring, and more | C | 22.8k |
| [jaegertracing/jaeger](https://github.com/jaegertracing/jaeger) | CNCF Jaeger, a Distributed Tracing Platform | Go | 23.6k |
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | Open source AI engineering platform: AI Gateway, agent observability, evals, and prompt/skill management, built on OpenTelemetry. One open… | TypeScript | 39.3k |
| [michidk/sidebyside](https://github.com/michidk/sidebyside) | Open one URL in Firefox, Chromium, Epiphany and more side by side, each a real browser in its own Linux VM running in WebAssembly in your t… | TypeScript | 192 |
| [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | OpenTelemetry Collector | Go | 7.9k |
| [prometheus/prometheus](https://github.com/prometheus/prometheus) | The Prometheus monitoring system and time series database. | Go | 68.6k |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance of GPT, Claude, Gemini, Deep… | TypeScript | 29.1k |
| [pytest-dev/pytest](https://github.com/pytest-dev/pytest) | The pytest framework makes it easy to write small tests, yet scales to support complex functional testing | Python | 15.2k |
| [raihankhan-rk/bloodwright](https://github.com/raihankhan-rk/bloodwright) | A fast, low-resource drop-in Playwright alternative built for AI agents. | JavaScript | 333 |
| [replit/datacat](https://github.com/replit/datacat) | Self-hosted observability: metrics, logs, traces, dashboards and alerts. Stores data in PostgreSQL or ClickHouse. Accepts OpenTelemetry dat… | TypeScript | 765 |
| [rr-debugger/rr](https://github.com/rr-debugger/rr) | Record and Replay Framework | C++ | 10.8k |
| [shanselman/gputaskman](https://github.com/shanselman/gputaskman) | A GPU task manager for Windows, Linux, and WSL: per-process VRAM, GPU activity, and LLM model/KV-cache insights for NVIDIA, AMD, and Intel… | Python | 4.3k |
| [signoz/signoz](https://github.com/signoz/signoz) | SigNoz is an open-source, OpenTelemetry-native observability platform for your team and their AI agents. Get logs, metrics, and traces in o… | TypeScript | 32.9k |
| [tracer-cloud/opensre](https://github.com/tracer-cloud/opensre) | The open-source agent for CI/CD reliability. | Python | 18.5k |
| [victoriametrics/victoriametrics](https://github.com/victoriametrics/victoriametrics) | VictoriaMetrics: fast, cost-effective monitoring solution and time series database | Go | 18.5k |
| [vitest-dev/vitest](https://github.com/vitest-dev/vitest) | Next generation testing framework powered by Vite. | TypeScript | 17.7k |
| [winnin/farol](https://github.com/winnin/farol) | Know the risk of merging a pull request, and where it lives. Free, open-source CLI and GitHub Action: after your AI review, farol shows the… | TypeScript | 192 |

[Back to categories](#categories)

### Data engineering and analytics

Data engineering, pipelines, and analytics.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [airbytehq/airbyte](https://github.com/airbytehq/airbyte) | Open-source data movement for ELT pipelines and AI agents — from APIs, databases & files to warehouses, lakes, and AI applications. Both se… | Python | 22.6k |
| [apache/arrow](https://github.com/apache/arrow) | Apache Arrow is the universal columnar format and multi-language toolbox for fast data interchange and in-memory analytics | C++ | 17.5k |
| [apache/iceberg](https://github.com/apache/iceberg) | Apache Iceberg | Java | 9.5k |
| [apache/spark](https://github.com/apache/spark) | Apache Spark - A unified analytics engine for large-scale data processing | Scala | 44.9k |
| [apache/superset](https://github.com/apache/superset) | Apache Superset is a Data Visualization and Data Exploration Platform | Python | 76.2k |
| [birkskyum/manby](https://github.com/birkskyum/manby) | Builds vector tilesets from geographic features, like tippecanoe, several times faster | Rust | 89 |
| [context-dot-dev/tablextract](https://github.com/context-dot-dev/tablextract) | Turn messy HTML and text-based PDF tables into clean JSON with a 39 KB model. Runs offline in Node.js and browsers. No API key required. | TypeScript | 235 |
| [dagster-io/dagster](https://github.com/dagster-io/dagster) | An orchestration platform for the development, production, and observation of data assets. | Python | 16.6k |
| [dbt-labs/dbt](https://github.com/dbt-labs/dbt) | dbt enables data analysts and engineers to transform their data using the same practices that software engineers use to build applications. | Rust | 14.4k |
| [delta-io/delta](https://github.com/delta-io/delta) | An open-source storage framework that enables building a Lakehouse architecture with compute engines including Spark, PrestoDB, Flink, Trin… | Scala | 9.1k |
| [dlt-hub/dlt](https://github.com/dlt-hub/dlt) | data load tool (dlt) is an open source Python library that makes data loading easy | Python | 6.3k |
| [every-app/openhawk](https://github.com/every-app/openhawk) | The PostHog alternative that's 10x cheaper, 10x easier to self-host, and 100% open source. | TypeScript | 717 |
| [evidence-dev/evidence](https://github.com/evidence-dev/evidence) | Business intelligence as code: build fast, interactive data visualizations in SQL and markdown | TypeScript | 7.2k |
| [fivetran/great_expectations](https://github.com/fivetran/great_expectations) | Always know what to expect from your data. | Python | 12k |
| [hugues31/duckpad](https://github.com/hugues31/duckpad) | The data transformation tool the open-source community deserves. Build visual DuckDB pipelines in SQL or Python and trace a result cell bac… | Python | 466 |
| [jupyter/notebook](https://github.com/jupyter/notebook) | Jupyter Interactive Notebook | Jupyter Notebook | 13.5k |
| [marimo-team/marimo](https://github.com/marimo-team/marimo) | The reactive Python notebook: pair program with agents, execute as a script, share as an app, and version with Git. | Python | 24.1k |
| [metabase/metabase](https://github.com/metabase/metabase) | The easy-to-use open source Business Intelligence and Embedded Analytics tool that lets everyone work with data | Clojure | 51.2k |
| [pandas-dev/pandas](https://github.com/pandas-dev/pandas) | Flexible and powerful data analysis / manipulation library for Python, providing labeled data structures similar to R data.frame objects, s… | Python | 51.1k |
| [pola-rs/polars](https://github.com/pola-rs/polars) | Extremely fast Query Engine for DataFrames, written in Rust | Rust | 41k |
| [streamlit/streamlit](https://github.com/streamlit/streamlit) | Streamlit — The agent-native framework for data apps and dashboards. | Python | 47.1k |
| [surendrapandar/minilytics](https://github.com/surendrapandar/minilytics) | Opensource Revenue-first analytics for indie hackers & solo founders | TypeScript | 851 |
| [taehnkim/webxtract](https://github.com/taehnkim/webxtract) | 99KB ML model for extracting fields from HTML | JavaScript | 1k |

[Back to categories](#categories)

### Research tools, documentation, and learning resources

Research tools, documentation, and learning resources.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [archivebox/archivebox](https://github.com/archivebox/archivebox) | Open source self-hosted web archiving. Takes URLs/browser history/bookmarks/Pocket/Pinboard/etc., saves HTML, JS, PDFs, media, and more... | Python | 29.3k |
| [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher) | An autonomous agent that conducts deep research on any data using any LLM providers | Python | 31.4k |
| [axiommath/cfsg](https://github.com/axiommath/cfsg) | A Lean formalization of the Classification of Finite Simple Groups | Lean | 189 |
| [d3xvn/pawn](https://github.com/d3xvn/pawn) | A 0.94M-parameter chess transformer that plays without search: 74.6% on DeepMind's puzzle benchmark | Python | 398 |
| [dbreunig/nesformer](https://github.com/dbreunig/nesformer) | An NES CPU compiled into the weights of a stock Qwen3.5 model | Python | 307 |
| [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) | Learn how to design large-scale systems. Prep for the system design interview. Includes Anki flashcards. | Python | 382.6k |
| [facebookresearch/universal-brain](https://github.com/facebookresearch/universal-brain) | Universal Brain Model: a single foundation model for EEG, MEG, iEEG, fMRI and fNIRS | Jupyter Notebook | 1.9k |
| [freecodecamp/freecodecamp](https://github.com/freecodecamp/freecodecamp) | freeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free. | TypeScript | 460.8k |
| [fursoy/fursoy-cpu](https://github.com/fursoy/fursoy-cpu) | 64-bit out-of-order superscalar RISC-V processor (RV64IMAFDV + Zba/Zbb) in SystemVerilog. Boots Linux 6.6.50 + BusyBox under Sv39 virtual m… | C++ | 74 |
| [gildas-lormeau/singlefile](https://github.com/gildas-lormeau/singlefile) | Web Extension for saving a faithful copy of a complete web page in a single HTML file | JavaScript | 23.3k |
| [google-deepmind/formal-papers](https://github.com/google-deepmind/formal-papers) | Open collection of machine-checked mathematical and computer science formalizations in Lean 4 | Lean | 1.7k |
| [google/gnm](https://github.com/google/gnm) | An open ecosystem of parametric human models and perception stacks, starting with GNM Head. | Python | 11.9k |
| [happyfox001/cleanjepa](https://github.com/happyfox001/cleanjepa) | Clean, minimal, pure-PyTorch JEPA & latent world models (LeWM, LpWM, I-JEPA, V-JEPA, DINO-WM) for ML researchers — zero framework bloat. | Python | 1.1k |
| [hkuds/game-anything](https://github.com/hkuds/game-anything) | Game-Anything: Play Games. Learn Anything | JavaScript | 10.3k |
| [hybridrobotics/supermimic](https://github.com/hybridrobotics/supermimic) | Humanoid whole-body motion tracking with one differentiable world model. | Python | 2.5k |
| [ivarvong/lantern](https://github.com/ivarvong/lantern) | Animated, steppable code explainers. Zero-dependency TypeScript, SVG output, browser and Cloudflare Workers. | TypeScript | 252 |
| [jgm/pandoc](https://github.com/jgm/pandoc) | Universal markup converter | Haskell | 47.5k |
| [jwasham/coding-interview-university](https://github.com/jwasham/coding-interview-university) | A complete computer science study plan to become a software engineer. | n/a | 366.4k |
| [karpathy/nanogpt](https://github.com/karpathy/nanogpt) | The simplest, fastest repository for training/finetuning medium-sized GPTs. | Python | 66.1k |
| [lexifina/global-law](https://github.com/lexifina/global-law) | The world's law in git: any provision, any country, any date, and the law that wrote each word. | HTML | 2.6k |
| [linjiejim/ohmwork](https://github.com/linjiejim/ohmwork) | 交互式电子电路学堂：用可以动手拨弄的仿真学电路 | TypeScript | 2.3k |
| [luka0x12/lyra](https://github.com/luka0x12/lyra) | A 326M-parameter decoder-only Transformer trained from scratch on 6.4B tokens using a single RTX 3060 Ti. Includes the full pretraining, SF… | Python | 2.1k |
| [meta/docusaurus](https://github.com/meta/docusaurus) | Easy to maintain open source documentation websites. *(renamed from facebook/docusaurus)* | TypeScript | 67k |
| [mkdocs/mkdocs](https://github.com/mkdocs/mkdocs) | Project documentation with Markdown. | Python | 22.6k |
| [ossu/computer-science](https://github.com/ossu/computer-science) | Path to a free self-taught education in Computer Science! | HTML | 214.2k |
| [public-apis/public-apis](https://github.com/public-apis/public-apis) | A collective list of free APIs | Python | 507.8k |
| [rasbt/llms-from-scratch](https://github.com/rasbt/llms-from-scratch) | Implement a ChatGPT-like LLM in PyTorch from scratch, step by step | Jupyter Notebook | 110.9k |
| [rust-lang/mdbook](https://github.com/rust-lang/mdbook) | Create book from markdown files. Like Gitbook but implemented in Rust | Rust | 22.5k |
| [sindresorhus/awesome](https://github.com/sindresorhus/awesome) | Awesome lists about all kinds of interesting topics [NOTE: Pull requests are temporarily disabled until I have a chance to catch up with th… | n/a | 562.6k |
| [skild-ai/steel](https://github.com/skild-ai/steel) | An agent-friendly, scaleable rigid-body physics solver | Python | 425 |
| [squidfunk/mkdocs-material](https://github.com/squidfunk/mkdocs-material) | Documentation that simply works | Python | 27.7k |
| [stanford-oval/storm](https://github.com/stanford-oval/storm) | An LLM-powered knowledge curation system that researches a topic and generates a full-length report with citations. | Python | 32.1k |
| [tldr-pages/tldr](https://github.com/tldr-pages/tldr) | Collaborative cheatsheets for console commands . | Markdown | 64.6k |
| [typst/typst](https://github.com/typst/typst) | A markup-based typesetting system that is powerful and easy to learn. | Rust | 58.2k |
| [vaibhaav-tiwari/deepseek-v3-jax](https://github.com/vaibhaav-tiwari/deepseek-v3-jax) | DeepSeek V3 (MLA, DeepSeekMoE, aux-loss-free balancing, MTP) in ~200 lines of pure JAX, trained on a MacBook Air. | Python | 293 |
| [weavon/weavon](https://github.com/weavon/weavon) | Drop-in Pandoc 3.15 replacement in safe Rust. 67 input and 86 output formats, Lua 5.4, citeproc, built-in PDF engine, RAG chunker, diff, li… | Rust | 1.5k |
| [zotero/zotero](https://github.com/zotero/zotero) | Zotero is a free, easy-to-use tool to help you collect, organize, annotate, cite, and share your research sources. | JavaScript | 16.4k |

[Back to categories](#categories)

### Useful command-line tools and small utilities

Handy command-line tools and small utilities.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [ajeetdsouza/zoxide](https://github.com/ajeetdsouza/zoxide) | A smarter cd command. Supports all major shells. | Rust | 41.4k |
| [anomalyco/bleed](https://github.com/anomalyco/bleed) | A design tool in your browser. Layout, photo editing, live shaders, and code on one canvas, for people and agents. Free, no account. | n/a | 2.1k |
| [anomalyco/blood-sound](https://github.com/anomalyco/blood-sound) | A code-first sound studio written in Blood | C | 355 |
| [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot) | A code-first film studio written in Blood | C | 9.1k |
| [anomalyco/hex](https://github.com/anomalyco/hex) | Local voice dictation for mac, windows and linux | Rust | 12.9k |
| [anomalyco/hokum](https://github.com/anomalyco/hokum) | Notifications for Wayland that look like they belong on a computer from this decade. Drawn with Rune. | Rust | 284 |
| [aristocratos/btop](https://github.com/aristocratos/btop) | A monitor of resources | C++ | 35.9k |
| [arjun-ingole/hop](https://github.com/arjun-ingole/hop) | Install Linux next to Windows without a USB stick | PowerShell | 2.7k |
| [atuinsh/atuin](https://github.com/atuinsh/atuin) | Shell history and AI agent sessions, searchable, resumable and synced across machines | Rust | 33.2k |
| [avaneesh-inamdar/stream-tube-desktop](https://github.com/avaneesh-inamdar/stream-tube-desktop) | Native YouTube client for Windows, Linux and Android, with SponsorBlock, DeArrow and Return YouTube Dislike built in. No ads, no tracking. | Rust | 3.4k |
| [beautifulrem/tdl-next](https://github.com/beautifulrem/tdl-next) | A fast, resumable Telegram downloader, uploader and exporter, written in Rust. Command-line tool and full-screen TUI. | Rust | 3.1k |
| [brmmm3/zar-rs](https://github.com/brmmm3/zar-rs) | High-performance archive(r) written in Rust with language bindings for C, C++, C#, Go, Java, Python, Lua, Swift and node.js | Rust | 98 |
| [burntsushi/ripgrep](https://github.com/burntsushi/ripgrep) | ripgrep recursively searches directories for a regex pattern while respecting your gitignore | Rust | 71.5k |
| [chanke17/kurocat](https://github.com/chanke17/kurocat) | KuroCat (kurocat.cc) — Free open-source native 2.5D desktop typing cat & OBS overlay (v1.10.0, 448 KB–2.1 MB, macOS/Win/Linux/UOS)｜官网 kuroc… | C++ | 1.3k |
| [charmbracelet/gum](https://github.com/charmbracelet/gum) | A tool for glamorous shell scripts | Go | 24.8k |
| [clementtsang/bottom](https://github.com/clementtsang/bottom) | Yet another cross-platform graphical process/system monitor. | Rust | 14.5k |
| [cyriltovena/leech](https://github.com/cyriltovena/leech) | A native macOS disk explorer built with Blood and Metal. Find large files, review worktrees and clear build caches. | Shell | 570 |
| [danieldaeschle/rusty-teams](https://github.com/danieldaeschle/rusty-teams) | A fast, native Microsoft Teams chat client. | Rust | 4.2k |
| [devicedaw/device](https://github.com/devicedaw/device) | A cross-platform digital audio workstation with a real-time C++ engine and a GPU-drawn Rust interface. | Rust | 370 |
| [djyde/dalibre](https://github.com/djyde/dalibre) | A lightweight Calibre alternative | Go | 485 |
| [dominikscholz/walzer](https://github.com/dominikscholz/walzer) | The three.js of audio: write songs in a few lines of JavaScript in a live editor, then play them in any app with a small Rust/WASM engine.… | TypeScript | 1.1k |
| [esp-dect/esp-dect](https://github.com/esp-dect/esp-dect) | Turns a ~$5 ESP32-S3 into a DECT base station with no DECT chip by driving its Wi-Fi radio as a software-defined radio retuned to the DECT… *(vault note)* | C | 250 |
| [eza-community/eza](https://github.com/eza-community/eza) | A modern alternative to ls | Rust | 24.5k |
| [facebookincubator/origami-oss](https://github.com/facebookincubator/origami-oss) | Origami Open Source Software repository. Origami Studio is Meta's macOS design and prototyping tool for turning interface ideas into intera… | Objective-C++ | 700 |
| [ffmpeg/ffmpeg](https://github.com/ffmpeg/ffmpeg) | Mirror of https://git.ffmpeg.org/ffmpeg.git | C | 71.5k |
| [fursonek/smooth](https://github.com/fursonek/smooth) | A bar, home panel, Start and window switcher for Windows 11, written in Rust | Rust | 15.4k |
| [gloriouseggroll/openbnet](https://github.com/gloriouseggroll/openbnet) | Open source battle.net client for Linux. Not affiliated with Blizzard Ent. | Rust | 350 |
| [heroeslament/newmodem](https://github.com/heroeslament/newmodem) | Rust 5G NR phone (UE) for the ESP32-S3, an iteration on NoModem | Rust | 597 |
| [heydeer/slimdeer](https://github.com/heydeer/slimdeer) | Smaller images, same picture. Compress PNGs to PNG or WebP with automatic quality. PNG output is 8–12% smaller than TinyPNG at equal qualit… *(renamed from heydeer/pngdeer)* | Rust | 630 |
| [hoardersam/chiplesslrs](https://github.com/hoardersam/chiplesslrs) | An ExpressLRS receiver with no radio chip | C | 218 |
| [htop-dev/htop](https://github.com/htop-dev/htop) | htop - an interactive process viewer | C | 8.5k |
| [hugo-dz/spritefusion-sprite-normals](https://github.com/hugo-dz/spritefusion-sprite-normals) | A tool to generate normal maps from any sprite and animated sprite sheet. | Rust | 929 |
| [HuhDept/WinRust](https://github.com/HuhDept/WinRust) | Windows shell replacement in Rust: taskbar, file manager, NTFS search, task manager, disk cleaner. One installer exe. | Rust | 22.4k |
| [iamajmeena/neonclipping](https://github.com/iamajmeena/neonclipping) | Paste a link, get captioned 9:16 clips in ~2 min. Free, local, open-source clipping engine (audio-first, YouTube captions, local LLM). | Python | 4k |
| [imagemagick/imagemagick](https://github.com/imagemagick/imagemagick) | ImageMagick is a free, open-source software suite for creating, editing, converting, and displaying images. It supports 200+ formats and of… | C | 18.2k |
| [jaytel0/direct-screen-sharing](https://github.com/jaytel0/direct-screen-sharing) | Real-time, low-latency screen sharing over a direct Thunderbolt connection. Swipe between Macs in Mission Control with one display, keyboar… | Swift | 143 |
| [johncassil/dontallow](https://github.com/johncassil/dontallow) | Auto-dismiss the macOS 'Allow X to find devices on local networks?' prompt. Presses Don't Allow for you, zero CPU idle, survives reboots. | Swift | 102 |
| [jonathanmuller/nomodem](https://github.com/jonathanmuller/nomodem) | LTE on a $5 ESP32-S3: no modem chip, no SIM card. The Wi-Fi radio becomes a software-defined LTE phone with a SoftSIM, real IP, UDP and TCP… | C | 12.6k |
| [joshpuckett/papero-engine](https://github.com/joshpuckett/papero-engine) | Papero’s browser-based scan restoration engine. Straighten pages, correct perspective, soften shadows and match margins in TypeScript. | TypeScript | 170 |
| [jqlang/jq](https://github.com/jqlang/jq) | Command-line JSON processor | C | 36.6k |
| [junegunn/fzf](https://github.com/junegunn/fzf) | A command-line fuzzy finder | Go | 85.2k |
| [justrach/nanolight](https://github.com/justrach/nanolight) | A ⌘Space launcher for the Mac, drawn by nanoui: apps, math, Google suggestions with results in the panel, Grok and X | Zig | 425 |
| [koalaman/shellcheck](https://github.com/koalaman/shellcheck) | ShellCheck, a static analysis tool for shell scripts | Haskell | 40.7k |
| [krisgfx9/wireless-device-battery-monitor](https://github.com/krisgfx9/wireless-device-battery-monitor) | Show the battery level of wireless mice, headsets, keyboards and controllers on the Windows 10/11 taskbar. Lightweight tray app, no vendor… | C++ | 9.2k |
| [ladybirdbrowser/ladybird](https://github.com/ladybirdbrowser/ladybird) | Truly independent web browser | Rust | 73.6k |
| [lishuangqiang/mixbar](https://github.com/lishuangqiang/mixbar) | Per-app volume mixer for macOS — no driver, no account. Built on Core Audio Process Tap. | Swift | 379 |
| [lonthq/overtone-captions](https://github.com/lonthq/overtone-captions) | Reliable transcription, with captions cut for every screen shape from one file. An open caption format, a video.js plugin with style packs,… | TypeScript | 63 |
| [meenic/firing-order](https://github.com/meenic/firing-order) | Engines you can drive from your terminal. Every sound is simulated live in C++ | C++ | 662 |
| [mikefarah/yq](https://github.com/mikefarah/yq) | yq is a portable command-line YAML, JSON, XML, CSV, TOML, HCL and properties processor | Go | 16.5k |
| [minimaxir/qoolr](https://github.com/minimaxir/qoolr) | QR-like color codes that hold kilobytes and survive photos, damage and cropping. | Rust | 36 |
| [obsproject/obs-studio](https://github.com/obsproject/obs-studio) | OBS Studio - Free and open source software for live streaming and screen recording | C | 82.2k |
| [os6/nocamera](https://github.com/os6/nocamera) | read the color of anything you hold to your macbook's screen, with the camera off | Swift | 622 |
| [os6/nospeaker](https://github.com/os6/nospeaker) | make your macbook's trackpad talk using its haptic motor | Swift | 2.6k |
| [remifm/usb-lidar-vl53l9](https://github.com/remifm/usb-lidar-vl53l9) | USB accessory device with VL53L9 Time of Flight sensor (dToF 3D LiDAR) & 6-axis IMU | C | 2.4k |
| [sharkdp/bat](https://github.com/sharkdp/bat) | A cat(1) clone with wings. | Rust | 62.1k |
| [sharkdp/fd](https://github.com/sharkdp/fd) | A simple, fast and user-friendly alternative to 'find' | Rust | 45.7k |
| [sharkdp/hyperfine](https://github.com/sharkdp/hyperfine) | A command-line benchmarking tool | Rust | 29.6k |
| [simpsoka/zigzag](https://github.com/simpsoka/zigzag) | Free, open-source embroidery software for Mac and Windows. Turn SVG artwork into machine embroidery, edit stitches visually, and create des… | Rust | 1.6k |
| [starship/starship](https://github.com/starship/starship) | The minimal, blazing-fast, and infinitely customizable prompt for any shell! | Rust | 61.5k |
| [sunmodza/picgrep](https://github.com/sunmodza/picgrep) | Grep for local images in Rust — search by objects, layout, OCR & CLIP for terminals and AI agents. | Rust | 423 |
| [tealdeer-rs/tealdeer](https://github.com/tealdeer-rs/tealdeer) | A very fast implementation of tldr in Rust. | Rust | 6.8k |
| [th0rgal/satmux](https://github.com/th0rgal/satmux) | Accelerate high-latency GEO inflight Wi-Fi via warm BBR TCP multiplexing + 1-RTT Ground-TLS + zlib (zero dependencies) | Python | 1.4k |
| [tmux/tmux](https://github.com/tmux/tmux) | tmux source code | C | 51.2k |
| [whstudio123/chipcell](https://github.com/whstudio123/chipcell) | A single-chip LTE base station on ESP32-S31. One microcontroller authenticates a test SIM and serves a web page to a phone over 4G. Tested… | C | 1.4k |
| [wquguru/cicada](https://github.com/wquguru/cicada) | 知了 Cicada · 任何会议和直播的实时字幕、同声传译、AI 会议纪要，Mac、Windows、Linux、Android 免费开源。Live subtitles, interpreting and meeting notes for any call or stream,… | Swift | 5k |
| [wrong-nebula/export2](https://github.com/wrong-nebula/export2) | IFTTT for creative files: deterministic conversion & pipelines across 90 formats (Rust CLI, WASM, Tauri v2) | Rust | 101 |
| [xampprocky/tokei](https://github.com/xampprocky/tokei) | Count your code, quickly. | Rust | 15.3k |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | A feature-rich command-line audio/video downloader | Python | 220.1k |
| [zellij-org/zellij](https://github.com/zellij-org/zellij) | A terminal workspace with batteries included | Rust | 37k |
| [zhengnanli/round-gauge](https://github.com/zhengnanli/round-gauge) | Round car gauge for an ESP32-S3 AMOLED display: sixteen faces, OBD data over Bluetooth LE, and an offline OpenStreetMap map | C | 145 |
| [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | AutoClip｜The open-source OpusClip alternative — local-first AI clipping & MCP server, zero subscriptions. 一个链接，一键出片。开源 AI 视频剪辑桌面工具，将播客、访谈、课… | Python | 25.9k |
| [zigaowang/zigzag](https://github.com/zigaowang/zigzag) | Feels great. Weighs nothing. The lightweight browser for Mac. | Swift | 485 |

[Back to categories](#categories)

### Digital independence and long-term personal infrastructure

Projects for digital independence and long-term personal infrastructure.

| Repository | Description | Language | Stars |
| --- | --- | --- | --: |
| [anonaddy/anonaddy](https://github.com/anonaddy/anonaddy) | Anonymous email forwarding | PHP | 5k |
| [appflowy-io/appflowy](https://github.com/appflowy-io/appflowy) | Bring projects, wikis, and teams together with AI. AppFlowy is the AI collaborative workspace where you achieve more without losing control… | Dart | 81.2k |
| [beemdevelopment/aegis](https://github.com/beemdevelopment/aegis) | A free, secure and open source app for Android to manage your 2-step verification tokens. | Java | 14k |
| [daedlock/hyperbox](https://github.com/daedlock/hyperbox) | Hyper fast email client for the modern human, written in Rust. Linux, macOS and Windows. | Rust | 2.7k |
| [element-hq/synapse](https://github.com/element-hq/synapse) | Synapse: Matrix homeserver written in Python/Twisted + Rust | Python | 4.9k |
| [ely-open-source/elyoffice](https://github.com/ely-open-source/elyoffice) | Ely Office: offline-first desktop apps in Rust and GPUI | Rust | 2.3k |
| [ente/ente](https://github.com/ente/ente) | End-to-end encrypted cloud for everything. | Dart | 31.5k |
| [immortal-protocols/lastbook](https://github.com/immortal-protocols/lastbook) | Offline knowledge AI, maps and videos for survival and rebuilding | Python | 3.4k |
| [kiwix/kiwix-tools](https://github.com/kiwix/kiwix-tools) | Command line Kiwix tools: kiwix-serve, kiwix-manage, ... | C++ | 1.1k |
| [kovidgoyal/calibre](https://github.com/kovidgoyal/calibre) | The official source code repository for the calibre ebook manager | Python | 26.9k |
| [laurent22/joplin](https://github.com/laurent22/joplin) | Joplin - the privacy-focused note taking app with sync capabilities for Windows, macOS, Linux, Android and iOS. | TypeScript | 57.9k |
| [lemmynet/lemmy](https://github.com/lemmynet/lemmy) | A decentralised discussion platform for communities. | Rust | 14.7k |
| [mastodon/mastodon](https://github.com/mastodon/mastodon) | Your self-hosted, globally interconnected microblogging community | Ruby | 51k |
| [mirkobrombin/raven](https://github.com/mirkobrombin/raven) | A Windows your apps recognize. | C | 1.3k |
| [mozilla/gecko-dev](https://github.com/mozilla/gecko-dev) | SUPERSEDED by https://github.com/mozilla-firefox/firefox. Read-only Git mirror of the Mercurial gecko repositories at https://hg.mozilla.org *(archived)* | JavaScript | 3.7k |
| [ombrine/ombrine](https://github.com/ombrine/ombrine) | The Ombrine web browser | Go | 203 |
| [organicmaps/organicmaps](https://github.com/organicmaps/organicmaps) | Organic Maps is a free Android & iOS offline maps app for more than 12M travelers, tourists, hikers, and cyclists. It uses crowd-sourced Op… | C++ | 16.6k |
| [osmandapp/osmand](https://github.com/osmandapp/osmand) | OsmAnd | Java | 6.2k |
| [s1dashu/quiet-md](https://github.com/s1dashu/quiet-md) | Quiet — beautiful, lightweight, high-performance local notes, built in Rust. Made for people and agents to work together. Native Rust + GPU… | Rust | 5.4k |
| [signalapp/signal-android](https://github.com/signalapp/signal-android) | A private messenger for Android. | Kotlin | 29.9k |
| [simbasjungles/free-my-tv](https://github.com/simbasjungles/free-my-tv) | A fast, ad-free home screen for Google TV, LG webOS and Samsung Tizen. One button to undo. | Java | 7.5k |
| [simple-login/app](https://github.com/simple-login/app) | The SimpleLogin back-end and web app | Python | 7.2k |
| [standardnotes/app](https://github.com/standardnotes/app) | Think fearlessly with end-to-end encrypted notes and files. For issues, visit https://standardnotes.com/forum or https://standardnotes.com/… | TypeScript | 6.8k |
| [thunderbird/thunderbird-android](https://github.com/thunderbird/thunderbird-android) | Thunderbird for Android – Open Source Email App for Android (fka K-9 Mail) | Kotlin | 14.5k |
| [toeverything/affine](https://github.com/toeverything/affine) | There can be more than Notion and Miro. AFFiNE(pronounced [ə‘fain]) is a next-gen knowledge base that brings planning, sorting and creating… | TypeScript | 83.5k |
| [tutao/tutanota](https://github.com/tutao/tutanota) | Tuta is an email service with a strong focus on security and privacy that lets you encrypt emails, contacts and calendar entries on all you… | TypeScript | 8.3k |
| [twofas/2fas-android](https://github.com/twofas/2fas-android) | Source code for 2FAS Auth Android app | Kotlin | 1.6k |
| [xyproto/tinyhat](https://github.com/xyproto/tinyhat) | Linux distro based on Arch Linux for retro gamedev, for playing DOS, SNES, C64, NES, TIC80, ZX Spectrum, Sega etc. games, for demoscene dev… | C | 436 |
| [yetone/rewind-for-x](https://github.com/yetone/rewind-for-x) | Chrome extension: look back at posts that scrolled past on your X home timeline | JavaScript | 482 |

[Back to categories](#categories)

## Contributing

Know a useful open-source repository that belongs here? See [CONTRIBUTING.md](CONTRIBUTING.md) for how to suggest one.
