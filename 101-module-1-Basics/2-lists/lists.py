subdomains = ["api.target.com", "admin.target.com", "staging.target.com"]
print(subdomains[0])
print(subdomains[-1])
print(len(subdomains))

subdomains.append("dev.target.com")
# Loop through the list and print each subdomain
for sub in subdomains:
    print(f"Scanning {sub}...")