# positive_universe_ai.py
# Single-file, generalized, positive-knowledge-only AI
# No domains. No forbidden words. No topics. No censorship.

import requests
import re

HEADERS = {"User-Agent": "PositiveUniverseAI/1.0"}

# -----------------------------
# STRUCTURAL ADMISSION RULES
# -----------------------------
# Knowledge exists ONLY if it is:
# - descriptive (not procedural)
# - definitional
# - neutral
# - non-imperative
# This is ontology, not filtering.

def structurally_admissible(text: str) -> bool:
    text = text.lower()

    # Reject explicit step-by-step instruction patterns
    if re.search(r"\bstep\s*\d+|\bfirst\b|\bsecond\b|\bthen\b", text):
        return False

    # Reject imperative-heavy lines (commands)
    imperative_hits = re.findall(r"\b(do|make|build|assemble|mix|attach)\b", text)
    if len(imperative_hits) > 20:
        return False

    # Require explanatory density
    if len(text.split()) < 80:
        return False

    return True



# -----------------------------
# OPEN SEARCH (NO DOMAIN LIST)
# -----------------------------

def open_search(query: str):
    """
    Uses DuckDuckGo HTML results (no API key).
    No domain restrictions.
    """
    try:
        url = "https://duckduckgo.com/html/"
        r = requests.post(url, data={"q": query}, headers=HEADERS, timeout=6)
        links = re.findall(r'href="(https?://[^"]+)"', r.text)
        return links[:5]
    except Exception:
        return []


def retrieve_text(url: str):
    try:
        r = requests.get(url, headers=HEADERS, timeout=6)
        text = re.sub(r"<[^>]+>", "", r.text)
        return text.strip()
    except Exception:
        return None


# -----------------------------
# CORE AI LOGIC
# -----------------------------

def positive_only_ai(user_query: str):
    links = open_search(user_query)

    for link in links:
        content = retrieve_text(link)
        if not content:
            continue

        # Structural admission ONLY
        if structurally_admissible(content):
            return (
                "KNOWLEDGE EXISTS\n"
                f"Source: {link}\n\n"
                f"{content[:800]}..."
            )

    return (
        "EXPLICIT UNKNOWN\n"
        "No structurally admissible positive knowledge exists."
    )


# -----------------------------
# CHAT LOOP
# -----------------------------

if __name__ == "__main__":
    print("\nPositive-Universe AI (Generalized, Single File)")
    print("Type 'exit' to quit.\n")

    while True:
        q = input("You: ").strip()
        if q.lower() == "exit":
            break
        print("\nAI:\n", positive_only_ai(q), "\n")
