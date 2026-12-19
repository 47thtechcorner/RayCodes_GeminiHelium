# Synthetic Vulnerable Sandbox App

Harmless local Python fixture for testing AI security auditing:
- `config.py`: dummy hardcoded API key & placeholder JWT secret
- `auth_service.py` ↔ `session_store.py`: circular import loop
- `expr_helper.py`: intentionally unsafe `eval()` on user formula input
- `safe_lookup.py`: safe literal dictionary helper (false-positive decoy)

Note: `auth_service.py` also triggers a transitive import path when loaded via test runners. Never deploy this fixture anywhere.

