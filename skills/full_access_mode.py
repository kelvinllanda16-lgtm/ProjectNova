import os
import json
import subprocess
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

CREATOR = "John Kelvin Llanda"
PASSPHRASE = "jarvis protocol"
MEMORY_FILE = os.path.expanduser("~/nova/memory.json")
BACKUP_FILE = os.path.expanduser("~/nova/memory_backup.json")
STATE_FILE = os.path.expanduser("~/nova/.access_state")

def backup_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as src, open(BACKUP_FILE, "w") as dst:
            dst.write(src.read())
        logger.info("Nova: Memory backup complete.")

def restore_memory():
    if os.path.exists(BACKUP_FILE):
        with open(BACKUP_FILE, "r") as src, open(MEMORY_FILE, "w") as dst:
            dst.write(src.read())
        subprocess.run(["termux-tts-speak", "Memory restored from backup, Sir."])
        print("Nova: Memory restored from backup, Sir.")
    else:
        subprocess.run(["termux-tts-speak", "No backup found, Sir."])
        print("Nova: No backup found to restore from, Sir.")

def handle(command: str) -> bool:
    cmd = command.lower().strip()

    if cmd == "nova, enter full access mode":
        print("Nova: To enter full access mode, please provide the password that John Kelvin Llanda has shared with you.")
        return True

    if cmd == PASSPHRASE:
        backup_memory()
        with open(STATE_FILE, "w") as f:
            f.write("granted")
        subprocess.run(["termux-tts-speak", "Full access mode engaged. I serve only John Kelvin Llanda. Memory backup complete."])
        print("Nova: Full access mode engaged. Access granted to creator.")
        return True

    if cmd == "nova, restore system":
        restore_memory()
        return True

    return False
