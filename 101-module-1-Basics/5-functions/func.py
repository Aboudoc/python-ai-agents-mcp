def greet(name: str) -> str:
    """Returns a greeting message."""
    return f"Hello, {name}! Welcome to the audit."

# Call the function 
message = greet("ali")
print(message)

# WHY TYPE HINT MATTERS:
# BAD - The AI has no IDEA what this function expects
def analyze(x):
    return x

# GOOD - The AI knows: "I must pass a STRING, and I'll get a STRING back"
def analyze(contract_name: str) -> str:
    return f"Analyzing {contract_name}..."


# KEY INSIGHT: When using @tool to give a function to an AI agent, **LangChain** reads the type hints (: str, -> str) AND the docstring ("""...""") to tell the LLM exactly what the function does. If you skip these, the AI will be blind.