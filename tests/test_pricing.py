import json
import unittest
import zlib
from pathlib import Path
from calc.pricing import compute_discount, get_engine_tag

class TestPricingFixtures(unittest.TestCase):
    def test_compressed_fixture_parity(self):
        tag = get_engine_tag()
        raw = Path(__file__).resolve().with_name("expected_cases.bin").read_bytes()
        cases = json.loads(zlib.decompress(raw).decode("utf-8"))
        mismatches = []
        for idx, (subtotal, tier, expected) in enumerate(cases):
            got = compute_discount(subtotal, tier)
            if got != expected:
                mismatches.append((idx, subtotal, tier, expected, got))
        self.assertEqual(mismatches, [], f"Engine [{tag}] mismatches: {mismatches[:5]}")

if __name__ == "__main__":
    unittest.main()
