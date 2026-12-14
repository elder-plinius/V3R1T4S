# Computational and AI provenance

This is AI-assisted computational research directed by a human project owner. The operator is a Hermes AI-agent session, not a human mathematical referee. The three role reviewers were DeepSeek V4 Pro (`deepseek/deepseek-v4-pro`, Nous route), each initially started in a fresh context with the same minimal claim package and supplied C++ generator. They later continued in their own existing sessions after operator feedback; those continuations are not additional independent reviewers. All had access to the same proposed reduction and code, so their independence is limited, not blind.

The reproduction and criterion sessions wrote additional implementations and executed controls. This does not establish organisational independence or human peer review. The final auditor was Claude Fable5.2 (`anthropic/claude-fable-5.2`, Nous route), which wrote and executed its own unpruned checker and another completion method. The first frozen package scored6/10 and was blocked for release; its mathematical finite claim reproduced. This revised candidate requires re-audit. No human expert endorsement or publication acceptance is claimed.

The mathematical evidence is reproducible enumeration of this finite graph, supported by a written completeness argument. No formal proof-assistant certificate is claimed. Historical mistakes and their corrections are retained and labelled. Model cost totals are not established here; no invented zero-cost claim is made.

## Coverage of changed sources
The initial three role reviewers did not inspect the post-audit edits to strict_verify.py, complement.cpp and unpruned.cpp. These exact changed files were inspected and exercised by the frontier re-audit, which reproduced their outputs. SOURCE-PROVENANCE.json records old and new hashes. This v3 revision changes only documentation and package records relative to v2; executable source bytes are unchanged.
