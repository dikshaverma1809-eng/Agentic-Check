import sys
sys.stdout.reconfigure(encoding='utf-8')
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load API Key from .env
load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI Client connected with Groq API
client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

def fix_code_with_prompt(target_file, prompt_file):
    print("🤖 Coder Agent: Reading your instruction and rewriting the code...")
    
    # Buggy code padhna
    with open(target_file, "r") as file:
        buggy_code = file.read()
        
    # User ka prompt (instruction) padhna
    try:
        with open(prompt_file, "r") as file:
            user_instruction = file.read()
    except FileNotFoundError:
        user_instruction = "Fix the code and make it correct."
        
    prompt = f"""
    You are an expert Python developer. 
    Here is a python code piece:
    {buggy_code}
    
    Here is the user's instruction on what this code should do:
    {user_instruction}
    
    Fix or rewrite the code completely so it fulfills the user's instruction. 
    RETURN ONLY THE RAW PYTHON CODE. Do not include markdown like ```python or any explanations.
    """
    
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b", 
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )
    
    fixed_code = response.choices[0].message.content.strip()
    if fixed_code.startswith("```python"):
        fixed_code = fixed_code[9:]
    if fixed_code.endswith("```"):
        fixed_code = fixed_code[:-3]
    fixed_code = fixed_code.strip()
    
    # Naya theek kiya hua code save karna
    with open(target_file, "w") as file:
        file.write(fixed_code)
        
    print("✅ Coder Agent: Code successfully updated based on your prompt!")

def start_agentic_loop(target_file="target_code.py", prompt_file="prompt.txt"):
    print("🚀 Starting Prompt-Driven Agentic Workflow...\n")
    
    print("--- Step 1: Reading Code & Prompt ---")
    
    # Seedha AI ko call karenge jo prompt ke base par code theek kar dega
    fix_code_with_prompt(target_file, prompt_file)
    
    print("🎉 SUCCESS: Code has been refactored according to your instructions!")

if __name__ == "__main__":
    start_agentic_loop(*sys.argv[1:3])