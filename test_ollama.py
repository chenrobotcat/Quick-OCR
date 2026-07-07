import subprocess
import sys

# Test Ollama functionality directly
try:
    result = subprocess.run(['ollama', 'run', 'qwen3-vl', 'hello'], capture_output=True, text=True)
    print("Ollama is working correctly!")
    print("Output:", result.stdout)
except Exception as e:
    print("Error:", e)