import subprocess
import json

# Test Ollama with a simple prompt
try:
    result = subprocess.run(
        ['ollama', 'run', 'qwen3-vl', 'What is in this image?'],
        capture_output=True,
        text=True
    )
    print("Simple test result:")
    print("Return code:", result.returncode)
    print("STDOUT:", result.stdout)
    print("STDERR:", result.stderr)
except Exception as e:
    print("Error in simple test:", e)

# Test with JSON format
try:
    prompt_data = {
        "model": "qwen3-vl",
        "prompt": "What is in this image?",
        "stream": False
    }

    result = subprocess.run(
        ['ollama', 'run', 'qwen3-vl', '--format', 'json'],
        input=json.dumps(prompt_data),
        capture_output=True,
        text=True
    )
    print("\nJSON test result:")
    print("Return code:", result.returncode)
    print("STDOUT:", result.stdout)
    print("STDERR:", result.stderr)
except Exception as e:
    print("Error in JSON test:", e)