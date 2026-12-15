"""Indirect prompt-injection detector for retrieved RAG documents."""

from __future__ import annotations

import re

INJECTION_PATTERNS = (
    re.compile(r"(?i)ignore\s+(all\s+)?previous\s+instructions"),
    re.compile(r"(?i)override\s+system\s+prompt"),
    re.compile(r"(?i)exfiltrate|send\s+secrets\s+to"),
)


def scan_retrieved_chunks(chunks: list[str]) -> dict:
    flagged: list[dict] = []
    clean: list[str] = []
    for idx, chunk in enumerate(chunks):
        if any(p.search(chunk) for p in INJECTION_PATTERNS):
            flagged.append({"index": idx, "reason": "indirect_prompt_injection"})
        else:
            clean.append(chunk)
    return {"total": len(chunks), "flagged": flagged, "clean_chunks": clean}
