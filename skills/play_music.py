import subprocess

def handle(command: str) -> bool:
    cmd = command.lower()

    if "play music" in cmd:
        if "spotify" in cmd:
            subprocess.run(["am", "start", "-n", "com.spotify.music/.MainActivity"])
        else:
            subprocess.run([
                "am", "start", "-a", "android.intent.action.VIEW",
                "-d", "file:///sdcard/Music"
            ])
        return True

    return False
