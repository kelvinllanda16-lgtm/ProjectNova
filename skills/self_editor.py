import os

SKILLS_DIR = os.path.expanduser("~/nova/skills")

def handle(command: str) -> bool:
    cmd = command.lower().strip()

    if cmd.startswith("nova, show file"):
        parts = cmd.split()
        filename = parts[-1].replace("'", "").replace('"', '')
        path = os.path.join(SKILLS_DIR, filename)
        if os.path.exists(path):
            with open(path, "r") as f:
                content = f.read()
                print(f"Nova: Showing contents of {filename}:\n")
                print(content)
        else:
            print(f"Nova: File '{filename}' not found.")
        return True

    if "replace" in cmd and "in" in cmd:
        try:
            parts = cmd.split("replace")[1].strip().split(" in ")
            old_new = parts[0].split(" with ")
            old = old_new[0].strip().replace("'", "").replace('"', '')
            new = old_new[1].strip().replace("'", "").replace('"', '')
            filename = parts[1].strip().replace("'", "").replace('"', '')
            filepath = os.path.join(SKILLS_DIR, filename)

            if not os.path.exists(filepath):
                print(f"Nova: File '{filename}' not found.")
                return True

            with open(filepath, "r") as f:
                content = f.read()

            updated = content.replace(old, new)
            with open(filepath, "w") as f:
                f.write(updated)

            print(f"Nova: Replaced '{old}' with '{new}' in '{filename}', Sir.")
        except Exception as e:
            print(f"Nova: Failed to modify file: {e}")
        return True

    if "insert" in cmd and "at the top of" in cmd:
        try:
            insert_part = cmd.split("insert")[1].split("at the top of")
            insert_line = insert_part[0].strip().replace("'", "").replace('"', '')
            filename = insert_part[1].strip().replace("'", "").replace('"', '')
            filepath = os.path.join(SKILLS_DIR, filename)

            if not os.path.exists(filepath):
                print(f"Nova: File '{filename}' not found.")
                return True

            with open(filepath, "r") as f:
                lines = f.readlines()

            insert_line += "\n" if not insert_line.endswith("\n") else ""
            lines.insert(0, insert_line)

            with open(filepath, "w") as f:
                f.writelines(lines)

            print(f"Nova: Inserted line at the top of '{filename}', Sir.")
        except Exception as e:
            print(f"Nova: Failed to insert line: {e}")
        return True

    return False
