# Articode

AI Technical Writing Assistant for Engineers.

Code-aware linting, fixing, and templates for technical documentation — right in VS Code.

## Quick Start

```powershell
.\scripts\setup.ps1
```

## Architecture

- **VS Code Extension** (TypeScript) — editor UI, diagnostics, commands
- **Python Sidecar** (FastAPI) — lint rules, LLM orchestration, code analysis
- **Inference** — Ollama (local) or cloud (GPT-4, Claude) via litellm

## Status

✅ Production-ready — v1.0.0

## Features

- **Code-aware linting** — 6 rules (3 rule-based + 3 AI-powered): passive voice, sentence length, document structure, undefined terms, ambiguous pronouns, code-accuracy
- **Real-time diagnostics** — wavy underlines, Problems panel, hover cards, lightbulb quick-fixes
- **Templates** — README, RFC, Design Doc, API Doc generation via Jinja2
- **Changelog** — auto-generate from conventional commits
- **Code reflection** — select code, generate documentation automatically
- **Edge case analysis** — AI-powered edge case detection for docs
- **RAG context** — vector store (ChromaDB + sentence-transformers) enriches AI lint rules
- **Feedback system** — rate suggestions, stored in aiosqlite
- **Dashboard** — live health score, issue breakdown, feedback stats
- **Local-first** — runs on Ollama (qwen2.5:7b), with cloud fallback (GPT-4, Claude)
