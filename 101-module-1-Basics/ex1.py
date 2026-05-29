# Exercise 1.1
target = "coinstore.com"
ports_found = 47
is_vulnerable = True 

print(f"Target: {target}")
print(f"Open ports: {ports_found}")
print(f"Vulnerable: {is_vulnerable}"

#--------------------------------
# Exercise 1.2
# create a list of 5 common Web3 vulnerabilities types (Reentrancy, Acces Control, oracle manipulation, Flash Loan Attacks, Inegrer overflow)
# Print them as a numbered list 

vulns = ["Reentrancy", "Acces Control", "oracle manipulation", "Flash Loan Attacks", "Inegrer overflow"]

for i, vuln in enumerate(vulns, 1):
    print(f"{i}. {vuln}")

#--------------------------------
# Exercise 1.3
# Build a target profile dictionary (name: DeFi Protocol X, chain: Ethereum, tvl: $50M, contracts: ["Vault.sol", "Token.sol", "Staking.sol"], has_timelock: False)
target = {
    "name": "DeFi Protocol X",
    "chain": "Ethereum",
    "tvl": "$50M",
    "contracts": ["Vault.sol", "Token.sol", "Staking.sol"],
    "has_timelock": False 
}

print(f"Auditing {target["name"]} on {target["chain"]}")
print(f"TVL at risk: {target["tvl"]}")
print(f"Contracts in scope: {len(target["contracts"])}")

#--------------------------------
# Exercicse 1.4
# Simulate scanning 10 smart contract functions: 
# [x / 10] Analyzing function: function_name()
# Scan complete!

functions = ["deposit", "withdraw", "transfer", "approve", "mint", "burn", "stake", "unstake", "claim", "swap"]

for i, func in enumerate(functions, 1):
    print(f"[{i} / 10] Analyzing function: {func}()")

print("Scan complete!")

#--------------------------------
# Exercise 1.5
# Create `serverity_label` function "Converts a numeric score to a severity label" ( >= 9 -> "CRITICAL", >= 7 -> "HIGH", >= 4 -> "MEDIUM" or "LOW")
# And test it

def severity_label(score: int) -> str:
    if score >= 9:
        return "CRITICAL"
    elif score >= 7:
        return "HIGH"
    elif score >= 4:
        return "MEDIUM"
    else:
        return "LOW"

print(severity_label(9))
print(severity_label(7))
print(severity_label(4))
print(severity_label(2))

#--------------------------------
# Exercise 1.6
# Create `check_vuln` function that 
# return "CRITICAL: Reentrancy vulnerability confirmed" if there is no reentrancy guard and no update state before call 
# return "MEDIUM: No reentracy guard, but state updated" if only no reentrancy guard
# "SAFE: Reentrancy guard present"
# test it

def check_vuln(has_reentrancy_guard: bool, update_state_before_call: bool) -> str:
    if not has_reentrancy_guard and not update_state_before_call:
        print("CRITICAL: Reentrancy vulnerability confirmed")
    elif not has_reentrancy_guard:
        print("MEDIUM: No reentracy guard, but state updated")
    else:
        print("SAFE: Reentrancy guard present")

print(check_vuln(False, False))
print(check_vuln(False, True))
print(check_vuln(True, True))
#--------------------------------
# CHALLENGE 1:

# Build a script called recon_report.py that:

# Creates a list of 3 target contracts
# Loops through each one
# Assigns a random severity score (1–10)
# Prints a formatted report

#--------------------------------
# @audit: See recon_report.py
#--------------------------------