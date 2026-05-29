import os
from pathlib import Path
import subprocess

# ====================== ROBUST PROJECT PATHS ======================
# Determine the root directory of the repository once
ROOT_DIR = Path(__file__).parent.resolve()   # Folder where agent.py is located

# Absolute paths (recommended)
CONTRACTS_DIR = ROOT_DIR / "contracts"

print(f"✅ Root directory: {ROOT_DIR}")
print(f"✅ Contracts directory: {CONTRACTS_DIR}")
# =================================================================

def safe_run_robuste(command: list[str]) -> str:
    """Run a terminal command safely with timeout and error handling"""
    try:
        result = subprocess.run(
            command, 
            capture_output=True, 
            text=True, 
            timeout=15,
            cwd=ROOT_DIR                    # Force execution from project root
        )
 
        if result.returncode == 0:
            output = result.stdout.strip()
            if len(output) > 2000:
                return output[:2000] + "\n...[TRUNCATED]"
            return output
        else:
            return f"Command failed (code {result.returncode}): {result.stderr.strip()}"
    
    except subprocess.TimeoutExpired:
        return "ERROR: Command timed out after 15 seconds"
    except Exception as e:
        return f"ERROR: {e}"