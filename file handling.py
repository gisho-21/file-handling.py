#!/usr/bin/env python3
"""
File Read & Write Challenge + Error Handling Lab
- Ask the user for a filename
- Read it (with friendly error messages)
- Write a modified version to <name>_modified<ext>
"""

from pathlib import Path

def main():
    src_name = input("Enter the path to a text file: ").strip()

    if not src_name:
        print("No filename given. Exiting.")
        return

    src_path = Path(src_name)

    # Basic validations before trying to read
    if not src_path.exists():
        print(f"Error: '{src_path}' does not exist.")
        return
    if src_path.is_dir():
        print(f"Error: '{src_path}' is a directory, not a file.")
        return

    # Try to read the file as UTF-8 text (replace bad bytes if any)
    try:
        text = src_path.read_text(encoding="utf-8", errors="replace")
    except PermissionError:
        print(f"Error: you don't have permission to read '{src_path}'.")
        return
    except OSError as e:
        print(f"Error reading '{src_path}': {e}")
        return

    # ----- MODIFY THE CONTENT HERE -----
    # Simple example: add line numbers to each line
    lines = text.splitlines()
    modified = "\n".join(f"{i+1:>4}: {line}" for i, line in enumerate(lines))
    # Preserve trailing newline if the original had one
    if text.endswith("\n"):
        modified += "\n"
    # -----------------------------------

    # Choose an output path like mynotes_modified.txt
    out_path = src_path.with_name(src_path.stem + "_modified" + src_path.suffix)

    try:
        out_path.write_text(modified, encoding="utf-8")
    except PermissionError:
        print(f"Error: no permission to write to '{out_path}'.")
        return
    except OSError as e:
        print(f"Error writing '{out_path}': {e}")
        return

    print(f"Success! Wrote {len(lines)} lines to '{out_path}'.")

if __name__ == "__main__":
    main()
