# Lab Directory - Personal Learning & Experiments

This directory contains personal experiments and learning materials for the OpenAI Agents SDK.

## Directory Structure

- **agents/** - Custom agent implementations and experiments
- **tools/** - Custom tools and function implementations
- **workflows/** - Multi-agent workflow experiments
- **tests/** - Personal test files for learning
- **docs/** - Learning notes and documentation (use timestamp format: YYYY-MM-DD-topic-HH-MM.md)
- **experiments/** - Quick prototypes and one-off experiments

## Purpose

This lab directory is for:
- Learning how the OpenAI Agents SDK works
- Experimenting with agent patterns
- Testing new ideas without modifying the core SDK
- Building custom agents and workflows

## Working with the Lab

All code in this directory uses the installed `openai-agents` package in development mode, so:
- Changes to `src/agents/*` are immediately reflected
- This directory is isolated from the core SDK
- Safe to experiment and break things

## Git Strategy

- Branch: `lab/learning` (or other lab/* branches)
- Fork: hw92/openai-agents-python
- Upstream: openai/openai-agents-python

To sync with OpenAI's latest:
```bash
git fetch upstream
git rebase upstream/main
```
