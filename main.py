# Entry for the make.fun bounty "Wi-Fi Password Punchline Sprint": a one-line joke
# about a router that answers a password question with relationship advice.

import os
from pathlib import Path

JOKE = "I asked the router for the Wi-Fi password. It said: try turning your relationship off and on again."

def main():
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(JOKE, encoding="utf-8")
    os.chmod(out_path, 0o644)

if __name__ == "__main__":
    main()
