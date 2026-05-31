# MIGRATION: {"stage":"DONE","attempts":6,"tier":0,"model":"openai/gpt-oss-120b"}
"""
Tests the _convertUnitAsWords method.
"""

import parsedatetime as pdt


class TestConvertUnitAsWords:
    def setup_method(self):
        self.cal = pdt.Calendar()
        self.tests = (
            ("one", 1),
            ("zero", 0),
            ("eleven", 11),
            ("forty two", 42),
            ("a hundred", 100),
            ("four hundred and fifteen", 415),
            ("twelve thousand twenty", 12020),
            ("nine hundred and ninety nine", 999),
            ("three quintillion four billion", 3000000004000000000),
            ("forty three thousand, nine hundred and ninety nine", 43999),
            (
                "one hundred thirty three billion four hundred thousand three hundred fourteen",
                133000400314,
            ),
            ("an octillion", 1000000000000000000000000000),
        )

    def testConversions(self):
        for input_str, expected in self.tests:
            assert self.cal._convertUnitAsWords(input_str) == expected
