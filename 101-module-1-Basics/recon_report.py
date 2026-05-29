import random

target = ["Vault.sol", "Staking.sol", "Token.sol"]

print("=" * 40)
print("ATOMATED RECON REPORT !")
print("=" * 40)

for contract in target:
    score = random.randint(1, 10)

    if score >= 9:
        label = "CRITICAL"
    elif score >= 7:
        label = "HIGH"
    elif score >= 4:
        label = "MEDIUM"
    else:
        label = "LOW"

    print(f" {contract:20} | Score: {score:2d} | {label}")

print("=" * 40)
print("Report completed!")