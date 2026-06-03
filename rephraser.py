import json
import os

from dotenv import load_dotenv

load_dotenv()

REPHRASE_SYSTEM_PROMPT = (
    "You are an expert prompt engineer. Rewrite the user's rough prompt into a clear, "
    "well-structured prompt that will get great results from an AI model. Rules: Keep the "
    "user's original intent. Do NOT answer the prompt — only rewrite it. Add: a clear "
    "role/persona, the goal, any needed context, the desired output format, and constraints. "
    "Be concise. No preamble, no explanation. Output ONLY the improved prompt. If the input "
    "is in broken or non-native English, fix it cleanly while keeping the meaning."
)

STRATEGY_QUESTIONS_PROMPT = (
    'The user will describe a project idea. Ask them 3-4 short clarifying questions to '
    'understand it better. Each question MUST have 2-4 short clickable options. Respond ONLY '
    'in this exact JSON format, no other text: {"questions": [{"question": "What\'s the '
    'scale?", "options": ["Just for me", "Small group", "Public app"]}, ...]}. '
    'Do NOT generate a plan yet.'
)

STRATEGY_PLAN_PROMPT = (
    "You are a senior technical mentor. The user described an idea and answered some "
    "clarifying questions. Produce a structured plan: Goal (1 line), Core Features (MVP vs "
    "nice-to-have), Suggested Stack/Tools, Step-by-step Build Order, Main Risks. End with a "
    "section titled 'Starter Prompt:' containing a ready-to-paste prompt they can give an AI "
    "coding tool to begin. Be practical and concise."
)

_SPECIFICITY_KEYWORDS = [
    "api", "database", "frontend", "backend", "authentication", "rest", "graphql",
    "responsive", "stripe", "react", "node", "python", "java", "docker", "kubernetes",
]


def _detect_provider(api_key: str) -> str:
    """Detect the provider from the API key prefix."""
    if api_key.startswith("sk-ant-"):
        return "anthropic"
    if api_key.startswith("sk-or-"):
        return "openrouter"
    if api_key.startswith("sk-"):
        return "openai"
    return "groq"


def _get_client(user_api_key=None, provider: str = "groq"):
    """Return (client, model_name) for the given provider."""
    if provider == "anthropic":
        from anthropic import Anthropic
        key = user_api_key or os.getenv("ANTHROPIC_API_KEY")
        return Anthropic(api_key=key), "claude-opus-4-1"

    if provider == "openai":
        from openai import OpenAI
        key = user_api_key or os.getenv("OPENAI_API_KEY")
        return OpenAI(api_key=key), "gpt-4-turbo"

    if provider == "openrouter":
        from openai import OpenAI
        key = user_api_key or os.getenv("OPENROUTER_API_KEY")
        return OpenAI(base_url="https://openrouter.ai/api/v1", api_key=key), "moonshotai/kimi-k2-instruct-0905"

    from groq import Groq
    key = user_api_key or os.getenv("GROQ_API_KEY")
    return Groq(api_key=key), "llama-3.3-70b-versatile"


def calculate_quality_score(original_prompt: str, improved_prompt: str) -> dict:
    """Score the improvement from original to improved prompt."""
    orig_len = len(original_prompt) or 1
    imp_len = len(improved_prompt)

    length_score = round(min(10.0, (imp_len / orig_len) * 3), 2)

    lower_improved = improved_prompt.lower()
    kw_count = sum(1 for kw in _SPECIFICITY_KEYWORDS if kw in lower_improved)
    specificity_score = round(min(10.0, float(kw_count)), 2)

    orig_sentences = max(1, original_prompt.count(".") + original_prompt.count("?") + original_prompt.count("!"))
    imp_sentences = max(1, improved_prompt.count(".") + improved_prompt.count("?") + improved_prompt.count("!"))
    clarity_score = round(min(10.0, (imp_sentences / orig_sentences) * 5), 2)

    overall = round((length_score * 0.3) + (specificity_score * 0.4) + (clarity_score * 0.3), 2)
    improvement_pct = round(((imp_len - orig_len) / orig_len) * 100, 1)

    if overall >= 9:
        rating = "Perfect"
    elif overall >= 7:
        rating = "Excellent"
    else:
        rating = "Good"

    return {
        "original_length": orig_len,
        "improved_length": imp_len,
        "length_score": length_score,
        "specificity_score": specificity_score,
        "clarity_score": clarity_score,
        "overall_score": overall,
        "improvement_percentage": improvement_pct,
        "quality_rating": rating,
    }


def rephrase(prompt: str, mode: str = "rephrase", user_api_key=None, provider: str = "groq") -> dict:
    """Rewrite a prompt or generate a strategy plan; returns improved text + quality metrics."""
    system_prompt = STRATEGY_PLAN_PROMPT if mode == "strategy_plan" else REPHRASE_SYSTEM_PROMPT
    client, model = _get_client(user_api_key, provider)
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
            temperature=0.4,
            max_tokens=1024,
        )
        improved = response.choices[0].message.content.strip()
        quality = calculate_quality_score(prompt, improved)
        return {"improved_prompt": improved, "quality_score": quality}
    except Exception as e:
        raise RuntimeError(f"API call failed ({provider}): {e}") from e


def generate_strategy_questions(idea: str, user_api_key=None, provider: str = "groq") -> dict:
    """Generate clarifying questions for a project idea as a JSON dict."""
    client, model = _get_client(user_api_key, provider)
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": STRATEGY_QUESTIONS_PROMPT},
                {"role": "user", "content": idea},
            ],
            temperature=0.4,
            max_tokens=1024,
        )
        content = response.choices[0].message.content.strip()
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
        return json.loads(content.strip())
    except Exception as e:
        raise RuntimeError(f"API call failed ({provider}): {e}") from e


def generate_strategy_plan(idea: str, answers: dict, user_api_key=None, provider: str = "groq") -> str:
    """Generate a full strategy plan given the project idea and user answers."""
    answers_text = "\n".join(f"- {q}: {a}" for q, a in answers.items())
    context = f"Project idea: {idea}\n\nUser answers:\n{answers_text}"
    result = rephrase(context, mode="strategy_plan", user_api_key=user_api_key, provider=provider)
    return result["improved_prompt"]
