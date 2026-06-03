def estimate_tokens(text: str) -> int:
    """Estimate token count using the ~4 chars/token heuristic."""
    return max(1, round(len(text) / 4))
