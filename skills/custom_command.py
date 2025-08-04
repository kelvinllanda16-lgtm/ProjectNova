import os
import json
import subprocess
import re

CREATOR = "John Kelvin Llanda"

MEMORY_FILE = os.path.expanduser("~/nova/memory.json")
PENDING_CONFIRMATION_FILE = os.path.expanduser("~/nova/.nova_pending.json")

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w") as f:
            json.dump({}, f)
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)

def load_pending():
    if os.path.exists(PENDING_CONFIRMATION_FILE):
        with open(PENDING_CONFIRMATION_FILE, "r") as f:
            return json.load(f)
    return {}

def save_pending(trigger, command):
    with open(PENDING_CONFIRMATION_FILE, "w") as f:
        json.dump({"trigger": trigger, "command": command}, f)

def clear_pending():
    if os.path.exists(PENDING_CONFIRMATION_FILE):
        os.remove(PENDING_CONFIRMATION_FILE)

def is_dangerous(shell_command):
    return any(word in shell_command for word in ["rm", "reboot", "shutdown", "wipe", "kill", ":(){", "mkfs"])

def handle(command: str) -> bool:
    cmd = command.lower().strip()
    memory = load_memory()

    # Confirmation step
    if cmd in ["yes", "confirm"]:
        pending = load_pending()
        if pending:
            try:
                subprocess.run(pending["command"], shell=True)
                print(f"Nova: Executing '{pending['trigger']}' as requested, Sir.")
            except Exception as e:
                print(f"Nova: My apologies, Sir. Execution failed: {e}")
            clear_pending()
            return True
        else:
            print("Nova: There is no command awaiting confirmation, Sir.")
            return True

    if cmd in ["no", "cancel"]:
        clear_pending()
        print("Nova: Understood, Sir. The command has been aborted.")
        return True

    # Learn new command
    match_add = re.search(r"when i say ['\"](.+?)['\"],?\s*run\s+(.+)", cmd)
    if match_add:
        trigger = match_add.group(1).strip()
        action = match_add.group(2).strip()
        memory[trigger] = action
        save_memory(memory)
        print(f"Nova: Acknowledged. I shall remember that '{trigger}' should execute: {action}")
        return True

    # Delete command
    match_delete = re.search(r"(delete|remove) command ['\"](.+?)['\"]", cmd)
    if match_delete:
        trigger = match_delete.group(2).strip()
        if trigger in memory:
            del memory[trigger]
            save_memory(memory)
            print(f"Nova: Command '{trigger}' has been removed from my operational memory, Sir.")
        else:
            print(f"Nova: I’m afraid I couldn't locate the command '{trigger}', Sir.")
        return True

    # Edit command
    match_edit = re.search(r"edit command ['\"](.+?)['\"] to ['\"](.+?)['\"]", cmd)
    if match_edit:
        trigger = match_edit.group(1).strip()
        new_action = match_edit.group(2).strip()
        if trigger in memory:
            memory[trigger] = new_action
            save_memory(memory)
            print(f"Nova: Instruction for '{trigger}' has been updated to: {new_action}")
        else:
            print(f"Nova: I regret to inform you that '{trigger}' does not exist in memory, Sir.")
        return True

    # Execute stored command
    if cmd in memory:
        shell_command = memory[cmd]
        if is_dangerous(shell_command):
            print(f"Nova: Sir, the instruction `{shell_command}` appears potentially harmful.")
            print("Nova: Shall I proceed? Say 'yes' to confirm or 'no' to cancel.")
            save_pending(cmd, shell_command)
            return True

        try:
            subprocess.run(shell_command, shell=True)
            print(f"Nova: Task '{cmd}' has been executed successfully, Sir.")
        except Exception as e:
            print(f"Nova: Apologies, Sir. I encountered an error: {e}")
        return True

    return False
