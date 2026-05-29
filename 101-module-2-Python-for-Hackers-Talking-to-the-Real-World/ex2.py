# Exercise 2.1
# Build a tool that counts lines in all .sol files 

# Full translated command:
# find contracts/ -name "*.sol" -exec wc -l {} \;

import subprocess

def count_sol_files() -> str:
    """Count lines in all .sol files"""
    return safe_run(["find", "contracts/", "-name", "*.sol", "-exec", "wc", "-l", "{}", ";"])

print(count_sol-lines())


# Exercise 2.2 
# Build a Header Scanner
