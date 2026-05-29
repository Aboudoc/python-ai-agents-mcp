# safe_run.py - Notes
script_notes:

## Script Location & Working Directory

- The script does **not** need to be placed inside the `contracts/` folder.
- Commands are executed from the **current working directory** (where the Python script is launched).
- Paths like `"contracts/"` are relative to the folder where you run the script.

## `result.returncode == 0`:

- `returncode` is the **exit code** returned by the command (always an integer).
- `0` = success (standard Unix/Linux convention).
- Any other value = command failed (file not found, permission denied, etc.).
- The actual text output lives in `stdout` or `stderr`, never in the return code.

## `.strip()`:
- Removes whitespace (spaces, tabs, newlines) from the **beginning and end** of the string.
- Used to clean the command output before returning it.

## `except subprocess.TimeoutExpired`:
- Catches the error when a command exceeds the 15-second timeout.
- Returns a clean error message instead of letting the program crash.

## `except Exception as e`:
- General catch-all error handler.
- Standard Python syntax for catching exceptions.
- Converts any unexpected error into a readable message: "ERROR: {e}".

## summary:
- This `safe_run()` function is production-ready.
- Includes timeout protection, proper error handling, and output truncation.

---

# safe_run_robuste.py - Notes

## Good examples:
```python
print(safe_run(["ls", "-la", str(CONTRACTS_DIR)]))
print(safe_run(["grep", "-Rn", "pragma solidity", str(CONTRACTS_DIR)]))
```

## Advantages

- Works no matter from which folder you launch the script
- All paths are absolute and reliable

---

# Useful `ls` Flags for Agents

## Essential Flags

| Flag     | Description                                      | Purpose |
|----------|--------------------------------------------------|--------|
| `-l`     | Long format (permissions, owner, size, date)    | Most important for detailed info |
| `-a`     | All files (shows hidden files starting with `.`) | See `.gitignore`, `.env`, config files |
| `-h`     | Human-readable sizes (KB, MB, GB)                | Easy to read file sizes |
| `-S`     | Sort by file size (largest first)                | Analyze big files |
| `-t`     | Sort by modification time (newest first)         | See recently changed files |
| `-r`     | Reverse order                                    | Use with `-t` or `-S` |
| `-R`     | Recursive (list subdirectories)                  | Explore full folder tree |
| `-la`    | Long + All (most common combination)             | Default for debugging |
| `-lah`   | Long + All + Human-readable                      | **Best everyday command** |

---

# Recommended Commands for Your Agent

## Best commands to use with safe_run()

### 1. Most recommended
```python
safe_run(["ls", "-lah", str(CONTRACTS_DIR)])
```

### 2. Other useful ones
```python
safe_run(["ls", "-la", str(CONTRACTS_DIR)])           # Everything (hidden + details)
safe_run(["ls", "-laht", str(CONTRACTS_DIR)])         # Sorted by time (newest on top)
safe_run(["ls", "-lahS", str(CONTRACTS_DIR)])         # Sorted by size (largest first)
safe_run(["ls", "-laR", str(CONTRACTS_DIR)])          # Recursive (full tree)
```

## Insight 

The single most useful command for agents is:

```bash
ls -lah
```

→ Long format + hidden files + human-readable sizes.


---

# Command Parts Explanation - count_sol_files()

`["find", "contracts/", "-name", "*.sol", "-exec", "wc", "-l", "{}", ";"]` = command: 

```bash
find contracts/ -name "*.sol" -exec wc -l {} \;
```


| Part                  | Description                                              | Purpose |
|-----------------------|----------------------------------------------------------|---------|
| `find`                | Command to search files and directories recursively     | Starts the search operation |
| `contracts/`          | Starting search directory                                | Tells `find` where to begin looking |
| `-name "*.sol"`       | Filter files by name pattern                             | Only select files ending with `.sol` |
| `-exec`               | Execute a command on each matched file                   | Runs the next command for every file found |
| `wc -l`               | Word Count with line option                              | Counts the number of lines in a file |
| `{}`                  | Placeholder for current filename                         | Replaced automatically by each found file |
| `;`                   | Terminator for the `-exec` command                       | Required syntax to end the `-exec` statement |