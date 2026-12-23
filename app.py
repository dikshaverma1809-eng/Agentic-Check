import streamlit as st
import subprocess
import sys
import os
import tempfile

# Page Configuration
st.set_page_config(page_title="Agentic Check", page_icon="⚡", layout="wide")

st.title("⚡ Agentic Check: Self-Healing AI")
st.markdown("**Paste your buggy Python code and what it should do. The AI will fix it automatically!**")
st.divider()

# Default values
try:
    with open("target_code.py", "r") as f: default_code = f.read()
except FileNotFoundError:
    default_code = "def add_numbers(a, b):\n    return a * b"

default_prompt = "Fix this function. It should add two numbers correctly instead of multiplying them."

# 2 Columns: Code Box aur Prompt Box
col1, col2 = st.columns(2)

with col1:
    st.subheader("📝 1. Paste Buggy Python Code")
    user_code = st.text_area("target_code.py", value=default_code, height=250)

with col2:
    st.subheader("💡 2. What should this code do? (Prompt)")
    user_prompt = st.text_area("Instructions", value=default_prompt, height=250)

st.divider()

# Action Button
if st.button("🚀 Run Agentic Workflow & Fix"):
    env = os.environ.copy()
    try:
        env["OPENAI_API_KEY"] = st.secrets["OPENAI_API_KEY"]  # hosted demo
    except Exception:
        pass  # local run: agent_core.py reads .env

    # A private folder per run, so visitors never see each other's code
    with tempfile.TemporaryDirectory() as tmp:
        code_path = os.path.join(tmp, "target_code.py")
        prompt_path = os.path.join(tmp, "prompt.txt")
        with open(code_path, "w") as f: f.write(user_code)
        with open(prompt_path, "w") as f: f.write(user_prompt)

        with st.status("🤖 Agent at work...", expanded=True) as status:
            st.write("🤖 Coder Agent rewriting the code...")
            process = subprocess.run(
                [sys.executable, "agent_core.py", code_path, prompt_path],
                capture_output=True, text=True, encoding="utf-8", env=env)
            ok = process.returncode == 0
            status.update(label="✅ Done" if ok else "❌ Failed",
                          state="complete" if ok else "error", expanded=False)

        with open(code_path, "r") as f:
            fixed_code = f.read()

    st.subheader("🖥️ Agent Logs")
    st.code(process.stdout, language="text")
    if ok:
        st.subheader("✅ 3. Fixed Python Code")
        st.code(fixed_code, language="python")
        st.success("🎉 Workflow completed successfully!")
    else:
        st.error("The agent could not fix the code.")
        st.code(process.stderr, language="text")
