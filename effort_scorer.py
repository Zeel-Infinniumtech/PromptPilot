HIGH_EFFORT_KEYWORDS = [
    "architecture", "architect", "design the", "whole", "entire", "system",
    "multi-file", "debug", "refactor", "scalable", "production", "optimize",
    "step by step", "full plan", "from scratch", "database schema",
    "long-running", "autonomous", "multi-step"
]

LOW_EFFORT_KEYWORDS = [
    "fix", "rename", "what is", "explain", "typo", "small", "quick",
    "one line", "format", "summarize", "translate", "simple"
]


def score_effort(prompt: str) -> str:
    """Classify a prompt as 'low', 'medium', or 'high' effort."""
    lower = prompt.lower()
    word_count = len(prompt.split())

    if any(kw in lower for kw in HIGH_EFFORT_KEYWORDS) or word_count > 120:
        return "high"
    if any(kw in lower for kw in LOW_EFFORT_KEYWORDS) and word_count < 30:
        return "low"
    if word_count > 60:
        return "high"
    return "medium"
