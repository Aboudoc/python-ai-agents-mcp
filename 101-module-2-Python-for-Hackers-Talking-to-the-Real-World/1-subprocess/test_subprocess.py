# 1. subprocess is how you make Python run grep, gfunc, nmap, curl, or ANY terminal command
# basics stuff (NOT SAFE)
import subprocess

result = subprocess.run(["ls", "-la", "contracts/"], 
                        capture_output=True, text=True)

print("STDOUT:", result.stdout) # What the command printed
print("STDERR:", result.stderr) # Error message (if any)
print("EXIT CODE:", result.returncode) # 0 = success, anything else = error 

# making it safe (CRITICAL FOR AGENTS), with timeout and error handling
# ⚠️ This is the EXACT skeleton of every tool in our agent.py -> produciton ready bc it handles errors, timeouts, and output truncation
def safe_run(command: list[str]) -> str:
    """Run a terminal command safely with timeout and error handling"""
    try: # ⚠️
        result = subprocess.run(command, capture_output=True, text=True, timeout=15) # ⚠️
 
        if result.returncode == 0:
            output = result.stdout.strip()
            if len(output) > 2000:
                return output[:2000] + "\n...[TRUNCATED]" # ⚠️
            return output
        return f"Command failed: {result.stderr}"
    
    except subprocess.TimeoutExpired:
        return "ERROR: Command timed out after 15 seconds"
    except Exception as e:
        return f"ERROR: {e}"

# Test it 
print(safe_run(["grep", "-Rn", "pragma solidity", "contracts/"]))

#--------------------------------
# Exercise 2.1
# Build a tool that counts lines in all .sol files 

# Full translated command:
# find contracts/ -name "*.sol" -exec wc -l {} \;

def count_sol_files() -> str:
    """Count lines in all .sol files"""
    return safe_run(["find", "contracts/", "-name", "*.sol", "-exec", "wc", "-l", "{}", ";"])

print(count_sol-lines())


#--------------------------------
# 2. HTTP Requests: Talking to APIs and Websites
# Bug bounty hunters live on HTTP. The requests library lets you send GET, POST, PUT, DELETE requests from Python.

import request 

# GET request, like opening a URL in your browser 
response = requests.get("https://api.github.com")
print(f"Status: {response.status_code}")                # 200 = ok
print(f"Headers: {response.headers['content-type']}")
print(f"Body: {response.text[:500]}")

# Sending POST requests (like submitting a form)
data = {"username": "admin", "password": "admin123"}
response = requests.post("https://targetcom/api/login"/ json=data)

if response.status_code == 200:
    print("CRITICAL: default credential accepted")

else: 
    print(f"Login rejected: {response.status_code}")