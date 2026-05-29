# A finding from your audit 
finding = {
    "title": "Reentrancy in withdraw()",
    "severity": "CRITICAL",
    "file": "Vault.sol",
    "line": 15,
    "confirmed": True
}

# print
print(finding["severity"])
print(finding["file"])

# Add a new key-value pair
finding["poc_ready"] = False

# Loop through all keys

for key in finding:
    print(f"{key}: {finding[key]}")
# or 
for value, key in finding.items():
    print(f"{key}: {value}")