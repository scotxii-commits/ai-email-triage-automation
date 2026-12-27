"""Rule-based email triage demo with an LLM-ready mock interface.

Self-made learning project. All examples are synthetic; no real email,
no credentials and no API keys are used.
"""
from dataclasses import dataclass


@dataclass
class Email:
    subject: str
    body: str
    sender: str = "synthetic@example.com"


@dataclass
class TriageResult:
    category: str
    priority: str
    suggested_action: str
    confidence: float
    source: str = "rules"


RULES = [
    ("billing", ("invoice", "payment failed", "refund", "charged")),
    ("technical", ("error", "bug", "not working", "login problem")),
    ("sales", ("price", "quote", "demo", "pricing")),
    ("spam", ("winner", "free money", "click now")),
]
URGENT = ("urgent", "asap", "immediately", "outage")


def classify_email(email):
    text = f"{email.subject} {email.body}".lower()
    category, hits = "general", 0
    for name, keywords in RULES:
        found = sum(keyword in text for keyword in keywords)
        if found > hits:
            category, hits = name, found
    priority = "high" if any(word in text for word in URGENT) else "normal"
    if category == "spam":
        priority = "low"
    actions = {
        "billing": "Route to billing queue",
        "technical": "Route to technical support",
        "sales": "Route to sales follow-up",
        "spam": "Quarantine for review",
        "general": "Human review",
    }
    confidence = min(0.95, 0.45 + 0.2 * hits) if hits else 0.4
    return TriageResult(category, priority, actions[category], round(confidence, 2))


class MockLLMClassifier:
    """LLM-ready interface mock.

    A real adapter could call an LLM here, but this demo deliberately
    returns the transparent rule-based result instead. No key is read.
    """

    def classify(self, email):
        result = classify_email(email)
        result.source = "mock-llm-interface"
        return result


def triage_inbox(emails):
    order = {"high": 0, "normal": 1, "low": 2}
    results = [(email, classify_email(email)) for email in emails]
    return sorted(results, key=lambda pair: order[pair[1].priority])


SYNTHETIC_INBOX = [
    Email("Invoice question", "Please explain this invoice charge."),
    Email("Urgent: login problem", "Error when signing in, please help ASAP."),
    Email("Pricing", "Could you send a quote and price list?"),
    Email("You are a winner", "Free money, click now."),
]


if __name__ == "__main__":
    for email, result in triage_inbox(SYNTHETIC_INBOX):
        print(email.subject, "->", result)
