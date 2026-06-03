"""Test all five AI modules for PromptPilot"""

from effort_scorer import score_effort
from task_detector import detect_task
from recommender import recommend
from token_estimator import estimate_tokens
from rephraser import rephrase

print("=" * 60)
print("TESTING PROMPTPILOT AI MODULES")
print("=" * 60)

# ===== TEST 1: EFFORT SCORER =====
print("\n  TESTING EFFORT SCORER")
print("-" * 60)

tests_effort = [
    ("explain what is a for loop", "low"),
    ("design the full database schema from scratch with user auth", "high"),
    ("add a login button", "medium"),
    ("what is", "low"),
    ("build a complete microservice architecture", "high"),
]

for prompt, expected in tests_effort:
    result = score_effort(prompt)
    status = " PASS" if result == expected else " FAIL"
    print(f"{status} | Input: '{prompt}'")
    print(f"         Expected: {expected}, Got: {result}\n")

# ===== TEST 2: TASK DETECTOR =====
print("\n  TESTING TASK DETECTOR")
print("-" * 60)

tests_task = [
    ("build a responsive contact form with react and tailwind", "frontend"),
    ("create a REST API endpoint for user authentication", "backend"),
    ("design a postgres database schema for e-commerce", "database"),
    ("analyze sales data with pandas and matplotlib", "data"),
    ("setup docker and kubernetes deployment", "devops"),
]

for prompt, expected in tests_task:
    result = detect_task(prompt)
    status = " PASS" if result == expected else " FAIL"
    print(f"{status} | Input: '{prompt}'")
    print(f"         Expected: {expected}, Got: {result}\n")

# ===== TEST 3: TOKEN ESTIMATOR =====
print("\n TESTING TOKEN ESTIMATOR")
print("-" * 60)

tests_tokens = [
    ("Hello world", 3),
    ("", 1),
    ("This is a longer sentence with many more words", 12),
]

for text, expected in tests_tokens:
    result = estimate_tokens(text)
    status = " PASS" if result == expected else "APPROX" if abs(result - expected) <= 1 else " FAIL"
    print(f"{status} | Input: '{text}'")
    print(f"         Expected: ~{expected} tokens, Got: {result}\n")

# ===== TEST 4: RECOMMENDER =====
print("\n  TESTING RECOMMENDER (No API Key)")
print("-" * 60)

tests_recommend = [
    ("high", "backend", None, "groq"),
    ("low", "general", None, "groq"),
    ("medium", "frontend", None, "groq"),
]

for effort, task, key, provider in tests_recommend:
    try:
        result = recommend(effort, task, key, provider)
        has_cost_tier = "cost_tier" in result
        has_models = "models" in result and len(result["models"]) > 0
        status = " PASS" if has_cost_tier and has_models else " FAIL"
        print(f"{status} | Effort: {effort}, Task: {task}")
        print(f"         Cost tier: {result.get('cost_tier', 'N/A')}")
        print(f"         Models: {[m['name'] for m in result.get('models', [])]}\n")
    except Exception as e:
        print(f"FAIL | Effort: {effort}, Task: {task}")
        print(f"         Error: {e}\n")

# ===== TEST 5: REPHRASER (REQUIRES GROQ API KEY) =====
print("\n TESTING REPHRASER (Requires GROQ_API_KEY in .env)")
print("-" * 60)

try:
    messy_prompt = "make website sell shoes online also add payment"
    print(f"Input prompt: '{messy_prompt}'\n")
    print("Calling Groq API... (this may take a few seconds)\n")
    
    result = rephrase(messy_prompt)

    # rephrase() returns {"improved_prompt": ..., "quality_score": ...}
    improved = result["improved_prompt"] if isinstance(result, dict) else result
    quality = result.get("quality_score", {}) if isinstance(result, dict) else {}

    if improved and len(improved) > 10:
        print(" PASS | Rephraser working!")
        print(f"Output (first 100 chars): {improved[:100]}...\n")
        if quality:
            print(f"Quality Score: {quality.get('overall_score')}/10  |  "
                  f"Improvement: {quality.get('improvement_percentage')}%  |  "
                  f"Rating: {quality.get('quality_rating')}\n")
    else:
        print("❌ FAIL | Empty or invalid response\n")
        
except Exception as e:
    print(f"⚠️  SKIPPED | Rephraser test")
    print(f"Reason: {str(e)}\n")
    print("Make sure you have:")
    print("  1. Created a .env file with GROQ_API_KEY=gsk_...")
    print("  2. Got a free key from https://console.groq.com\n")

# ===== FINAL SUMMARY =====
print("=" * 60)
print("✅ TEST SUITE COMPLETE")
print("=" * 60)
print("\nNext steps:")
print("1. If all tests passed → you're ready for backend integration!")
print("2. If rephraser test failed → get Groq key and add to .env")
print("3. Hand these 5 files to backend developer:")
print("   - effort_scorer.py")
print("   - task_detector.py")
print("   - recommender.py")
print("   - token_estimator.py")
print("   - rephraser.py")
