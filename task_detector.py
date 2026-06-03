TASK_KEYWORDS = {
    "frontend": [
        "react", "vue", "angular", "svelte", "css", "tailwind", "html", "ui", "ux",
        "responsive", "component", "layout", "design", "interface", "button", "form",
        "animation", "navbar", "sidebar", "modal", "dashboard ui"
    ],
    "backend": [
        "backend", "api", "rest", "graphql", "server", "fastapi", "express", "django",
        "flask", "node.js", "endpoint", "middleware", "authentication", "auth", "jwt",
        "oauth", "microservice"
    ],
    "database": [
        "database", "db", "sql", "postgres", "postgresql", "mysql", "mongo", "mongodb",
        "schema", "migration", "query", "table", "index", "orm", "prisma", "supabase",
        "firebase"
    ],
    "data": [
        "data analysis", "pandas", "numpy", "chart", "visualization", "csv", "dataset",
        "statistics", "machine learning", "ml", "model training", "matplotlib", "seaborn"
    ],
    "devops": [
        "docker", "kubernetes", "ci/cd", "deploy", "nginx", "aws", "cloud", "terraform",
        "pipeline", "github actions"
    ],
}


def detect_task(prompt: str) -> str:
    """Detect the kind of task described in the prompt."""
    lower = prompt.lower()
    scores = {task: sum(1 for kw in keywords if kw in lower)
              for task, keywords in TASK_KEYWORDS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "general"
