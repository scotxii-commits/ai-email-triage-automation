import unittest
from triage import Email, MockLLMClassifier, classify_email, triage_inbox


class TestTriage(unittest.TestCase):
    def test_billing(self):
        result = classify_email(Email("Invoice", "Payment failed for this invoice"))
        self.assertEqual(result.category, "billing")

    def test_urgent_technical_is_high_priority(self):
        result = classify_email(Email("Urgent error", "Login problem, help ASAP"))
        self.assertEqual((result.category, result.priority), ("technical", "high"))

    def test_spam_is_low_priority(self):
        result = classify_email(Email("Winner", "Free money, click now"))
        self.assertEqual((result.category, result.priority), ("spam", "low"))

    def test_unknown_goes_to_human_review(self):
        result = classify_email(Email("Hello", "A short synthetic note"))
        self.assertEqual(result.category, "general")
        self.assertEqual(result.suggested_action, "Human review")

    def test_mock_llm_interface(self):
        result = MockLLMClassifier().classify(Email("Pricing", "Send a quote"))
        self.assertEqual(result.category, "sales")
        self.assertEqual(result.source, "mock-llm-interface")

    def test_inbox_sorted_by_priority(self):
        emails = [Email("Winner", "free money"), Email("Urgent", "outage error")]
        self.assertEqual(triage_inbox(emails)[0][1].priority, "high")


if __name__ == "__main__":
    unittest.main()
