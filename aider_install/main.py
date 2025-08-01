import subprocess
import sys
import uv
import os

def install_aider():
    try:
        uv_bin = uv.find_uv_bin()

        # Read the local aider path from an environment variable, or default to the remote version
        aider_source = os.getenv("AIDER_LOCAL_PATH", "aider-chat@latest")

        subprocess.check_call([
            uv_bin, "tool", "install", "--force", "--python", "python3.12", "--with", "pip", aider_source
        ])
        subprocess.check_call([uv_bin, "tool", "update-shell"])
    except subprocess.CalledProcessError as e:
        print(f"Failed to install aider: {e}")
        sys.exit(1)


def main():
    install_aider()


if __name__ == "__main__":
    main()
