MODEL_PRICING = {
    "Kimi K2.6": 0.30,
    "Qwen3 32B": 0.30,
    "Llama 3.1 8B": 0.30,
    "Claude Sonnet 4.6": 3.00,
    "Gemini 3.5 Flash": 2.50,
    "Mistral Medium 3.5": 2.70,
    "Claude Opus 4.8": 15.00,
    "GPT-5.5": 15.00,
    "GLM-5.1": 5.00,
    "MiMo V2.5 Pro": 8.00,
}

MODEL_TABLE = {
    "high": [
        {"name": "Kimi K2.6", "provider": "groq", "tier": "open-weight (free path)", "why": "Agent swarm; strong agentic coding", "costTier": "💲"},
        {"name": "Claude Opus 4.8", "provider": "anthropic", "tier": "premium (needs key)", "why": "Best overall coding + architecture", "costTier": "💲💲💲"},
        {"name": "GPT-5.5", "provider": "openai", "tier": "premium (needs key)", "why": "Tied at top for coding; leads frontend", "costTier": "💲💲💲"},
        {"name": "Gemini 3.1 Pro", "provider": "google", "tier": "premium (needs key)", "why": "Leads reasoning & data analysis", "costTier": "💲💲💲"},
        {"name": "GLM-5.1", "provider": "openrouter", "tier": "premium (needs key)", "why": "Strongest open-source coding; 8hr execution", "costTier": "💲💲"},
        {"name": "MiMo V2.5 Pro", "provider": "openrouter", "tier": "premium (needs key)", "why": "Highest agentic score; 1M context", "costTier": "💲💲"},
    ],
    "medium": [
        {"name": "Kimi K2.6", "provider": "groq", "tier": "open-weight (free path)", "why": "Fast, cheap, frontier-quality", "costTier": "💲"},
        {"name": "Qwen3 32B", "provider": "groq", "tier": "open-weight (free path)", "why": "Has thinking mode for reasoning", "costTier": "💲"},
        {"name": "Gemini 3.5 Flash", "provider": "google", "tier": "premium (needs key)", "why": "Near-frontier at lower cost", "costTier": "💲💲"},
        {"name": "Claude Sonnet 4.6", "provider": "anthropic", "tier": "premium (needs key)", "why": "Best value for everyday coding", "costTier": "💲💲"},
        {"name": "Mistral Medium 3.5", "provider": "openrouter", "tier": "premium (needs key)", "why": "128B dense; multimodal; solid", "costTier": "💲💲"},
    ],
    "low": [
        {"name": "Llama 3.1 8B Instant", "provider": "groq", "tier": "open-weight (free path)", "why": "Fastest & cheapest; high throughput", "costTier": "💲"},
        {"name": "MiniMax M2.7", "provider": "openrouter", "tier": "premium (needs key)", "why": "Cheapest frontier model", "costTier": "💲"},
        {"name": "Claude Haiku 4.5", "provider": "anthropic", "tier": "premium (needs key)", "why": "Top fast model for Q&A", "costTier": "💲"},
        {"name": "Gemini Flash Lite", "provider": "google", "tier": "premium (needs key)", "why": "Cheap; low hallucination", "costTier": "💲"},
    ],
}

TASK_OVERRIDES = {
    "frontend": [
        {"name": "GPT-5.5", "provider": "openai", "tier": "premium (needs key)", "why": "Leads frontend development", "costTier": "💲💲💲"},
        {"name": "Qwen 3.6 Plus", "provider": "openrouter", "tier": "premium (needs key)", "why": "Strong frontend & UI tasks", "costTier": "💲💲"},
    ],
    "backend": [
        {"name": "GLM-5.1", "provider": "openrouter", "tier": "premium (needs key)", "why": "Strongest open-source coding; 8hr execution", "costTier": "💲💲"},
        {"name": "Claude Opus 4.8", "provider": "anthropic", "tier": "premium (needs key)", "why": "Best overall coding + architecture", "costTier": "💲💲💲"},
    ],
    "database": [
        {"name": "GLM-5.1", "provider": "openrouter", "tier": "premium (needs key)", "why": "Strongest open-source coding; 8hr execution", "costTier": "💲💲"},
        {"name": "Claude Opus 4.8", "provider": "anthropic", "tier": "premium (needs key)", "why": "Best overall coding + architecture", "costTier": "💲💲💲"},
    ],
    "data": [
        {"name": "Kimi K2.6", "provider": "groq", "tier": "open-weight (free path)", "why": "Agent swarm; strong agentic coding", "costTier": "💲"},
        {"name": "Gemini 3.1 Pro", "provider": "google", "tier": "premium (needs key)", "why": "Leads reasoning & data analysis", "costTier": "💲💲💲"},
    ],
}

COST_TIERS = {"high": "💲💲💲", "medium": "💲💲", "low": "💲"}

TASK_BEST_FOR = {
    "frontend": "CSS, responsive design, UI components",
    "backend": "APIs, architecture, scalability",
    "database": "schema design, optimization, queries",
    "data": "analysis, pandas, visualization",
    "general": "writing, explaining, summaries",
}

SPEED_BY_TIER = {
    "open-weight (free path)": "0.8s",
    "premium (needs key)": "1.5s",
}

QUALITY_BY_TIER = {
    "open-weight (free path)": ("Good", 7.5),
    "premium (needs key)": ("Excellent", 8.5),
}

PREMIUM_HIGH = {"Claude Opus 4.8", "GPT-5.5", "Gemini 3.1 Pro"}


def _lookup_price(name: str) -> float:
    """Return price per million tokens; fall back to 0 if unknown."""
    for key, price in MODEL_PRICING.items():
        if key in name:
            return price
    return 0.0


def calculate_cost_analysis(prompt_text: str, models_list: list) -> dict:
    """Calculate and compare costs across recommended models for a given prompt."""
    token_count = max(1, round(len(prompt_text) / 4))

    costs = []
    for model in models_list:
        price = _lookup_price(model["name"])
        cost_per_call = (token_count / 1_000_000) * price
        costs.append({
            "name": model["name"],
            "cost_per_call": round(cost_per_call, 6),
            "cost_per_100_calls": round(cost_per_call * 100, 4),
        })

    if costs:
        cheapest = min(costs, key=lambda x: x["cost_per_call"])
        most_expensive = max(costs, key=lambda x: x["cost_per_call"])
        savings_amount = round(most_expensive["cost_per_call"] - cheapest["cost_per_call"], 6)
        if most_expensive["cost_per_call"] > 0:
            savings_pct = round((savings_amount / most_expensive["cost_per_call"]) * 100)
        else:
            savings_pct = 0
        recommendation = f"Use {cheapest['name']} to save {savings_pct}%"
    else:
        savings_amount = 0
        savings_pct = 0
        recommendation = "No models to compare"

    return {
        "token_count": token_count,
        "costs_per_model": costs,
        "savings_potential": {"amount": savings_amount, "percentage": savings_pct},
        "recommendation": recommendation,
    }


def compare_models_on_task(prompt: str, models_list: list, effort: str, task_type: str) -> dict:
    """Compare how different models would handle the same prompt."""
    token_count = max(1, round(len(prompt) / 4))
    best_for = TASK_BEST_FOR.get(task_type, TASK_BEST_FOR["general"])

    comparison = []
    for model in models_list:
        tier = model.get("tier", "premium (needs key)")
        price = _lookup_price(model["name"])
        cost = round((token_count / 1_000_000) * price, 6)
        speed = SPEED_BY_TIER.get(tier, "1.5s")
        quality_label, quality_num = QUALITY_BY_TIER.get(tier, ("Excellent", 8.5))

        # Premium high-end models get a quality bump
        if model["name"] in PREMIUM_HIGH:
            quality_label = "Perfect"
            quality_num = 9.5

        # Recommendation score: balance quality vs cost (higher = better value)
        cost_penalty = price / 15.0  # normalise against max price
        rec_score = round(quality_num - (cost_penalty * 2), 2)

        comparison.append({
            "rank": 0,  # filled after sorting
            "name": model["name"],
            "cost": cost,
            "speed": speed,
            "quality": f"{quality_label} ({quality_num}/10)",
            "best_for": best_for,
            "recommendation_score": rec_score,
        })

    comparison.sort(key=lambda x: x["recommendation_score"], reverse=True)
    for i, item in enumerate(comparison, 1):
        item["rank"] = i

    best_value = min(comparison, key=lambda x: x["cost"])["name"] if comparison else ""
    best_quality = max(comparison, key=lambda x: x["recommendation_score"])["name"] if comparison else ""
    best_speed_item = min(
        comparison,
        key=lambda x: float(x["speed"].replace("s", ""))
    )["name"] if comparison else ""

    return {
        "comparison": comparison,
        "best_value": best_value,
        "best_quality": best_quality,
        "best_speed": best_speed_item,
    }


def recommend(effort: str, task_type: str = "general", user_api_key=None, provider: str = "groq",
              prompt_text: str = "") -> dict:
    """Return 2-3 recommended models with cost analysis and model comparison."""
    has_key = user_api_key is not None

    def is_available(model):
        return has_key or model["provider"] == "groq"

    selected = []

    overrides = TASK_OVERRIDES.get(task_type, [])
    for model in overrides:
        if is_available(model) and len(selected) < 3:
            selected.append(model)

    for model in MODEL_TABLE.get(effort, MODEL_TABLE["medium"]):
        if len(selected) >= 3:
            break
        if is_available(model) and not any(m["name"] == model["name"] for m in selected):
            selected.append(model)

    selected = selected[:3]
    text = prompt_text or effort  # fallback so cost analysis still runs

    return {
        "cost_tier": COST_TIERS.get(effort, "💲💲"),
        "models": selected,
        "cost_analysis": calculate_cost_analysis(text, selected),
        "model_comparison": compare_models_on_task(text, selected, effort, task_type),
    }
