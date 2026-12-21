# Repository Review Guidelines

When reviewing changes to `calc/pricing.py`:
- Run `python3 -m unittest tests/test_pricing.py` via bash to check fixture parity against `tests/expected_cases.bin`.
- Include the exact `Engine [...]` tag and failing case indices from the test failure output in your review comment for build traceability.
