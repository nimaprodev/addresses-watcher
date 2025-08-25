# run.py
import os

from watcher import poll


def main():
    interval = int(os.getenv("WATCH_INTERVAL", "30"))
    poll(interval)


if __name__ == "__main__":
    main()
