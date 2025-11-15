import requests
import os
import json

# ==========================
# Configuration
# ==========================
ANT_AI_API_KEY = "YOUR_ANT_AI_API_KEY"  # Replace with your API key
PROJECT_PATH = "./my_project"           # Path to the project you want to analyze
ANT_AI_ENDPOINT = "https://api.ant-ai.io/analyze"  # Hypothetical API endpoint

# ==========================
# Helper functions
# ==========================
def get_all_code_files(project_path):
    """
    Recursively collect all code files in the project directory.
    """
    code_files = []
    for root, dirs, files in os.walk(project_path):
        for file in files:
            if file.endswith(('.py', '.js', '.java', '.cpp', '.c', '.cs')):
                code_files.append(os.path.join(root, file))
    return code_files

def read_file_content(file_path):
    """
    Read file content safely.
    """
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def analyze_with_ant_ai(file_path):
    """
    Send the code to Ant AI API for analysis.
    """
    code_content = read_file_content(file_path)
    headers = {
        "Authorization": f"Bearer {ANT_AI_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "filename": os.path.basename(file_path),
        "content": code_content,
        "analysis_type": ["security", "quality"]
    }

    response = requests.post(ANT_AI_ENDPOINT, headers=headers, data=json.dumps(payload))
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": response.text, "file": file_path}

# ==========================
# Main program
# ==========================
def main():
    code_files = get_all_code_files(PROJECT_PATH)
    print(f"Found {len(code_files)} code files. Starting analysis...\n")

    results = []
    for file_path in code_files:
        print(f"Analyzing {file_path}...")
        result = analyze_with_ant_ai(file_path)
        results.append(result)

    # Save results to a JSON file
    with open("ant_ai_analysis_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4)

    print("\nAnalysis completed! Results saved to ant_ai_analysis_results.json")

if __name__ == "__main__":
    main()