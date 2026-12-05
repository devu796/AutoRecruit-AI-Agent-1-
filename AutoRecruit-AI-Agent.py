

# Install the Gemini library
!pip install -q google-genai

import os
import time
from google import genai

# 1. Configuration
# Paste your Gemini API key below. If invalid, it auto-defaults to Mock Mode.
os.environ["GEMINI_API_KEY"] = "PASTE_KEY_HERE"

mock_resume = (
    "Priya Sharma is a backend software engineer with 6 years of experience "
    "designing high-throughput REST APIs in Python and Go, deployed on AWS "
    "using Docker. She has optimized PostgreSQL schemas and Redis caching."
)

print("--- AutoRecruit: Autonomous Screening Agent ---\n")
print("🤖 Agent 1 (Parser): Extracting skills...")

try:
    # Attempt Real API Call
    client = genai.Client()
    prompt_1 = f"Extract the TOP 4 technical skills from the resume provided. Output ONLY a single line of exactly 4 skills as a comma-separated list.\n\nResume: {mock_resume}"
    response_1 = client.models.generate_content(model='gemini-1.5-flash', contents=prompt_1)
    extracted_skills = response_1.text.strip()
    print(f"[OK] Extracted Skills: {extracted_skills}\n")

    print("🤖 Agent 2 (Interviewer): Generating technical questions...")
    prompt_2 = f"You are a senior staff engineer conducting a technical interview. Given these candidate skills: {extracted_skills}, write exactly 3 hard, highly specific technical interview questions. Output a numbered list only."
    response_2 = client.models.generate_content(model='gemini-1.5-flash', contents=prompt_2)
    questions = response_2.text.strip()

except Exception as e:
    # FALLBACK MOCK MODE (Triggers if API key is invalid or missing)
    print(f"[WARNING] API connection failed. Falling back to Local Mock Mode...\n")
    time.sleep(1) # Simulate API latency
    extracted_skills = "Python, Go, AWS, Docker"
    print(f"[OK] Extracted Skills: {extracted_skills}\n")

    print("🤖 Agent 2 (Interviewer): Generating technical questions...")
    time.sleep(1.5) # Simulate API latency
    questions = (
        "1. Explain the architectural trade-offs between REST and gRPC when building microservices in Go.\n"
        "2. How do you handle connection pooling in PostgreSQL to avoid locking issues under heavy read/write loads?\n"
        "3. Describe a scenario where Docker container orchestration on AWS bottlenecked and how you resolved it."
    )

print("[OK] Questions generated.\n")
print("--- FINAL OUTPUT: Custom Interview Plan ---")
print(questions)

