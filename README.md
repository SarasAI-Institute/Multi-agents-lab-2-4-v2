# Lab 2.4 — Cross-Framework Comparison: LangGraph vs CrewAI

**Module 2 · Lab 2.4**
Build Autonomous Multi-Agent Systems · Saras AI Institute

---

> **Python version:** Use **Python 3.11–3.13** (Python 3.14+ is not yet supported by all dependencies such as `chromadb`/`onnxruntime`).

## What you are building

In Labs 2.1–2.3 you built the PM + Coder pipeline entirely in LangGraph.
In this lab you step back and ask: was LangGraph the right tool? How
does the same PM planning step look and perform when expressed in CrewAI,
a role-first framework?

You will replicate the PM agent's two-step planning workflow (spec
generation → task decomposition) in CrewAI, measure its token cost and API
call count against the LangGraph reference, and write a structured
comparison document that justifies a framework recommendation for the
capstone project.

This is the only lab in Module 2 with a written deliverable alongside code.

---

## Architecture Diagram

- CrewAI call sequence: [`crewai_call_sequence.svg`](crewai_call_sequence.svg)

## Repo structure

```
lab2.4/
├── .devcontainer/
│   └── devcontainer.json
├── implementations/
│   ├── langgraph_impl.py       # Pre-provided reference — do not modify
│   └── crewai_impl.py          # ← YOUR WORK (Task 1)
├── tests/
│   └── test_lab24.py           # Test suite — do not modify
├── llm_client.py               # Shared LLM config — do not modify
├── shared_types.py             # PlanningResult schema — do not modify
├── run_comparison.py           # Comparison runner — do not modify
├── COMPARISON.md               # ← YOUR WORK (Task 2)
└── requirements.txt
```

**You edit two files: `crewai_impl.py` and `COMPARISON.md`.**

---

## Setup

```bash
python -c "from llm_client import get_llm_client; print('Client OK')"
python -c "from crewai import Agent; print('CrewAI OK')"
```

---

## Your tasks

### Task 1 — `implementations/crewai_impl.py`

Implement `run(requirement) -> PlanningResult` using CrewAI.

Use a sequential Crew with two agents (spec writer + task decomposer)
and two tasks with `context=[write_spec]` to pass the spec to the
decomposer. Return a `PlanningResult` with token counts from
`result.token_usage`.

Read the full docstring in `crewai_impl.py` before starting.

### Task 2 — `COMPARISON.md`

Fill in all six required sections of `COMPARISON.md` using the measured
data from `python run_comparison.py`. Every section marked **[REQUIRED]**
must be completed — the test suite checks for placeholder text and empty
table cells.

---

## Running the tests

```bash
# Schema and structural tests — no API calls required
pytest tests/test_lab24.py -v -k "not live"

# Live API tests — makes real API calls (~$0.10 per full run)
pytest tests/test_lab24.py -v -m live
```

Run the live tests once per implementation to verify your `PlanningResult`
schema is correct before filling in `COMPARISON.md`.

---

## Running the comparison

```bash
# Run both frameworks and print the comparison table
python run_comparison.py

# Run a single framework to debug it in isolation
python run_comparison.py crewai
python run_comparison.py langgraph
```

The runner saves results to `comparison_results.json`. Use these figures
in `COMPARISON.md`.

---

## Success criteria

- `pytest tests/test_lab24.py -v -k "not live"` passes all non-live tests
- `pytest tests/test_lab24.py -v -m live` passes all live tests for CrewAI
- `python run_comparison.py` prints a two-row comparison table with
  non-zero token counts for both frameworks
- `COMPARISON.md` has all six required sections filled in with real data,
  no placeholder text remaining, and a specific recommendation backed by
  at least two measured data points

---

## Key concepts this lab teaches

**Framework abstraction cost.** CrewAI adds convenience at the cost of
tokens. The LangGraph/raw-API implementation gives you exact control over
what goes into every prompt; CrewAI injects overhead (role/goal/backstory
concatenation, tool-use instructions) that you can measure but not fully
suppress.

**The PlanningResult schema as a comparison harness.** By requiring both
implementations to return the same TypedDict, you can compare them
objectively. The schema is the test fixture — it makes framework differences
measurable rather than impressionistic.

**Token counting is framework-specific.** LangGraph: `response.usage`.
CrewAI: `result.token_usage`. Neither is hard, but they are not the same. This matters for cost tracking
in production (Module 4).

**Reading a framework's source to understand overhead.** The most common
observation students make is that CrewAI's prompt is larger than expected
because the role/goal/backstory are concatenated. Looking at what actually
reaches the LLM (via OpenRouter) is more informative than reading the docs.

---

## Common errors

| Symptom | Likely cause |
|---------|-------------|
| `total_tokens == 0` in CrewAI | Older CrewAI version returns empty usage — fall back to summing prompt + completion and note it in `notes` |
| CrewAI JSON parse fails | `context=[write_spec]` injects extra prose around the JSON — apply fence stripping |
| COMPARISON.md tests fail | Placeholder text still present — search for `_(describe` in the file |
