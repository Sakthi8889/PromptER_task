import pandas as pd
import os
import time
from config import get_groq_client
from prompts import prompt1, prompt2, prompt3, prompt4, prompt5, prompt6

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, "orders.csv")

PROMPT_MAP = {
    1: (prompt1, "Basic EDA"),
    2: (prompt2, "Expert Analysis"),
    3: (prompt3, "Stepwise Reasoning"),
    4: (prompt4, "Pipeline Design"),
    5: (prompt5, "Data Cleaning Rules"),
    6: (prompt6, "Example-Based Analysis"),
}

def generate_report(file_path, prompt_number=1):
    df = pd.read_csv(file_path)
    sample = df.head(10).to_dict(orient="records")

    prompt_fn, name = PROMPT_MAP.get(prompt_number)
    prompt = prompt_fn(sample)

    print(f"\n🔍 Running Strategy {prompt_number}: {name}")
    print("⏳ Processing...\n")

    client = get_groq_client()

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def run_all(file_path):
    results = {}

    for i in range(1, 7):
        output = generate_report(file_path, i)
        results[i] = output
        print(output)
        print("\n")
        time.sleep(2)

    # Save results
    out_file = os.path.join(BASE_DIR, "analysis_output.txt")
    with open(out_file, "w", encoding="utf-8") as f:
        for i, text in results.items():
            f.write(f"\n===== PROMPT {i} =====\n")
            f.write(text + "\n")

    print(f"\n✅ Saved at: {out_file}")

if __name__ == "__main__":
    print("🚀 Running Prompt Engineering Task")
    run_all(file_path)