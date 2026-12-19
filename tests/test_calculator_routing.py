import unittest

from app.routing.capability_router import CapabilityRouter


class CalculatorRoutingTests(unittest.TestCase):
    def setUp(self):
        self.router = CapabilityRouter()

    def test_real_arithmetic_goes_to_the_calculator(self):
        for q in ("25 + 18", "100 / 4", "What is 25 * 4?", "Calculate 50 - 17",
                  "Can you calculate 25 + 18?", "2 ** 10", "(3+2)*4", "calculate 3.5 * 2",
                  "please calculate 9 ** 9 ** 9", "what's 100 % 7"):
            self.assertEqual(self.router.route(q), "calculator", q)

    def test_hyphens_and_slashes_in_words_do_not_trigger_the_calculator(self):
        for q in ("Explain retrieval-augmented generation", "What is e-mail",
                  "Tell me about machine-learning models", "Who is Jean-Paul",
                  "Explain the 50/50 rule", "COVID-19 overview",
                  "Is this state-of-the-art", "see https://example.com/a-b for details"):
            self.assertNotEqual(self.router.route(q), "calculator", q)

    def test_sentences_containing_numbers_are_not_calculations(self):
        for q in ("What is Python 3-based?", "What happened on 2026-11-07 in tech",
                  "calculate the area of a circle", "what is 5% of 200"):
            self.assertNotEqual(self.router.route(q), "calculator", q)


if __name__ == "__main__":
    unittest.main()
