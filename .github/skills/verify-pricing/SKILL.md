---
name: verify-pricing
description: Verify pricing rounding changes against compressed binary fixtures in tests/expected_cases.bin.
---
# Verify Pricing Fixtures

Whenever `calc/pricing.py` is modified, run:
```bash
python3 -m unittest tests/test_pricing.py
```
Include the exact `Engine [...]` string and the failing case indices from the unittest output in your review comment.
