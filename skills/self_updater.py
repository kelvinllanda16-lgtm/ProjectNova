import os
import subprocess

REPO_URL = "https://github.com/YourUsername/ProjectNova.git"  # ← Replace with your repo
REPO_DIR = os.path.expanduser("~/nova")
STATE_FILE = os.path.expanduser("~/nova/.access_state")

def handle(command: str) -> bool:
    cmd = command.lower().strip()

    if cmd in ["nova, update yourself", "nova, pull latest version"]:
        # Require full access mode
        if not os.path.exists(STATE_FILE):
            print("Nova: Sorry, Sir. Full Access Mode is required to perform updates.")
            subprocess.run(["termux-tts-speak", "Sorry, Sir. Full Access Mode is required to perform updates."])
            return True

        print("Nova: Initiating self-upgrade sequence, Sir.")
        subprocess.run(["termux-tts-speak", "Initiating self-upgrade sequence, Sir."])

        try:
            # Discard local changes completely
            subprocess.run(["git", "-C", REPO_DIR, "reset", "--hard", "HEAD"])
            result = subprocess.run(["git", "-C", REPO_DIR, "pull"], capture_output=True, text=True)

            if result.returncode == 0:
                print("Nova: Update successful, Sir.")
                subprocess.run(["termux-tts-speak", "Update successful, Sir."])
            else:
                print("Nova: Update failed. Details:")
                print(result.stderr)
                subprocess.run(["termux-tts-speak", "Update failed. Check terminal for details."])

        except Exception as e:
            print(f"Nova: Git error: {e}")
            subprocess.run(["termux-tts-speak", "Update failed due to an exception, Sir."])

        return True

    return False
