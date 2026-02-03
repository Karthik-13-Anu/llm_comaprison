import csv
import os
from datetime import datetime

def generate_report(prompt, responses):
    filename = f"llm_comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    file_path = os.path.join(os.getcwd(), filename)

    with open(file_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Model", "Prompt", "Response"])

        for model_name, model_response in responses.items():
            writer.writerow([model_name, prompt, model_response])

    return file_path