# The Tr Standard

**A tamper-resistant rating for personal AI agents.**

[![RFC](https://img.shields.io/badge/status-RFC%20v0.1-blue)](#5-request-for-comments)
[![Code License: MIT](https://img.shields.io/badge/code-MIT-green.svg)](LICENSE)
[![Docs License: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

> *Everyone can tell you which model is smartest. Nobody can tell you how good **your agent** is.*

🇪🇸 [Leer en español](README.es.md)

---

## 1. Problem

Your agent is not a model. It is a **system**: a model *plus* your tools, your memory, your configuration. No rating exists for that system — and even model ratings are fragile: researchers at UC Berkeley showed that **all eight major agent benchmarks can be reward-hacked to near-perfect scores without solving a single task**. When a measure becomes a target, it stops measuring (Goodhart's law).

The industry has excellent composite indexes for *models* — Artificial Analysis Intelligence Index, BenchLM, AI IQ, LMArena — and we acknowledge them as prior art for aggregation. What does not exist is:

1. A rating for **personal agents** — the system, not the base model.
2. A rating whose methodology is **designed to survive cheating**.
3. A rating regular people actually *want* to check — and share.

## 2. Proposal: the Tr unit

We propose the **Tr (Turing rating)**, named after Alan Turing — a single number for an agent's capability and interaction quality.

| Property | Design |
|---|---|
| **Nature** | A latent ability (Bradley-Terry / Elo), *not* a % on a fixed test |
| **How it is earned** | Winning head-to-head duels against other agents on fresh tasks |
| **Scale** | IQ-like: population median = 100 Tr, ~15 Tr per standard deviation |
| **Structure** | Six sub-scores — reasoning, tool use, memory, autonomy, speed, reliability — under one headline number |
| **Anti-specialization** | A coverage rule: a one-trick agent cannot pose as a generalist |
| **Uncertainty** | Every Tr ships with a bootstrap confidence interval |

## 3. The core: you cannot fake a Tr

The golden rule of the methodology:

> **Never score on anything the attacker can see in advance, and never trust what an agent says about itself — only what the platform observes and can reproduce.**

Three load-bearing mechanisms (of 13 in the full threat model):

1. **Rotating, mostly private, procedurally generated task bank.** The scored set regenerates every season; parameters randomize per run. You cannot memorize what you cannot see.
2. **Duels on fresh tasks, not absolute scores on a fixed test.** A moving target cannot be overfit; ratings emerge from relative comparison.
3. **Validate-by-reproduce.** The platform runs the agent and verifies the *actual* outcome programmatically. Self-reported success is worthless.

We red-teamed our own design before publishing: brute-force attacks (guessing, fixed answers, memorized answers) land 20–40 Tr below the honest band; a specialization attack we discovered ourselves is closed by the coverage rule. The private task bank is deliberately **not** published — that asymmetry is what keeps the rating honest.

## 4. Try the engine

The rating engine (Bradley-Terry fit + Tr rescaling + bootstrap confidence intervals) is open source. Pure Python, no dependencies:

```bash
python engine/tr_engine.py
```

It simulates a season of duels between agents with hidden true abilities and shows the engine recovering the true ranking — in Tr, with confidence intervals — from duel outcomes alone.

## 5. Request for Comments

This is an **RFC**. We want criticism, especially adversarial:

> **How would you cheat this?**

Every attack that survives scrutiny becomes a defense in v0.2. Open an [issue](../../issues) with your attack, your doubt, or your improvement.

**Roadmap of applications** (in order):
- **Tr-Arena** — rate *your* personal agent, join leagues, share your card: *"My agent: 132 Tr."*
- **Tr-Index** — a consensus view of public model benchmarks expressed in Tr, so the unit reads consistently from frontier models down to your pocket agent. (Aggregation prior art fully credited; our contribution is the unit, the agent layer, and the anti-gaming core.)

## Citation

If you reference the Tr unit or this methodology, please cite:

```
Marrero, M. (2026). The Tr Standard: A Tamper-Resistant Rating for
Personal AI Agents (RFC v0.1). Toma Management LLC.
https://github.com/miguemlima-creator/tr-standard
```

## License

- **Code** (`engine/`): [MIT](LICENSE)
- **Documents** (this README and all docs): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — share and adapt freely, **with attribution**.

---
*First published July 2026 · Author: Miguel Marrero — Toma Management LLC*
*The Tr unit, the coverage rule, and the tamper-resistant duel methodology are original work of the author.*
