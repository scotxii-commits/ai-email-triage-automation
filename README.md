# AI Email Triage Automation

A small, self-made demo by Mohammed Abdelsalam that classifies synthetic emails into billing, technical, sales, spam, or general categories, assigns a priority, and suggests a routing action.

## Honest scope

- Learning/demo project, not a client or production system.
- All inbox examples are synthetic. No real email, credentials, or API keys are used.
- The classifier is transparent and rule-based. `MockLLMClassifier` shows where an LLM adapter could be added later, but it deliberately makes no external call.

## Run

```bash
python triage.py
python -m unittest -v
```

## Files

- `triage.py` — classifier, priority sorting, mock LLM interface, synthetic inbox.
- `test_triage.py` — unit tests for categories, priority, fallback, and sorting.

## Possible next steps

Add Arabic keyword rules, evaluate on a larger labelled synthetic set, and only then consider a real LLM adapter behind explicit configuration.
