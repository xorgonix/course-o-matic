# main.py
import sys
from enrich_content import enrich
from utils import log_info, log_error

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <command>")
        print("Commands:")
        print("  enrich    Enrich the course content")
        sys.exit(1)

    cmd = sys.argv[1]
    try:
        if cmd == "enrich":
            enrich()
        else:
            print(f"Unknown command: {cmd}")
    except Exception as e:
        log_error(f"Error running command '{cmd}': {e}")

if __name__ == "__main__":
    main()