#!/usr/bin/env python3
"""
SubredditTopMonthlyRotator

A script to cycle through a list of subreddits and open the "Top this month" page
for one subreddit per day. Stores subreddit list and last opened index in a JSON file.

Usage:
    python rotator.py --add subreddit1 subreddit2 ...  # Add subreddits
    python rotator.py --now                              # Open today's subreddit immediately
    python rotator.py --list                             # List saved subreddits
    python rotator.py --clear                            # Clear the subreddit list
"""

import json
import os
import sys
import webbrowser
from datetime import datetime
import argparse
import schedule
import time

CONFIG_FILE = os.path.expanduser("~/.subreddit_rotator_config.json")


def load_config():
    """Load the config file or initialize a new one."""
    if not os.path.exists(CONFIG_FILE):
        return {"subreddits": [], "last_opened_index": -1, "last_opened_date": None}
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)


def save_config(config):
    """Save the config file."""
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)


def add_subreddits(subreddits):
    """Add subreddits to the list."""
    config = load_config()
    for sub in subreddits:
        if sub not in config["subreddits"]:
            config["subreddits"].append(sub)
    save_config(config)
    print(f"Added subreddits: {', '.join(subreddits)}")


def list_subreddits():
    """List all saved subreddits."""
    config = load_config()
    if not config["subreddits"]:
        print("No subreddits saved.")
        return
    print("Saved subreddits:")
    for i, sub in enumerate(config["subreddits"]):
        print(f"{i + 1}. {sub}")


def clear_subreddits():
    """Clear the subreddit list."""
    config = load_config()
    config["subreddits"] = []
    config["last_opened_index"] = -1
    config["last_opened_date"] = None
    save_config(config)
    print("Subreddit list cleared.")


def open_subreddit():
    """Open the next subreddit in the rotation."""
    config = load_config()
    if not config["subreddits"]:
        print("No subreddits saved. Use --add to add some.")
        return

    today = datetime.now().date()
    if config["last_opened_date"] == str(today):
        print("Already opened a subreddit today.")
        return

    next_index = (config["last_opened_index"] + 1) % len(config["subreddits"])
    subreddit = config["subreddits"][next_index]
    url = f"https://www.reddit.com/r/{subreddit}/top/?t=month"
    webbrowser.open(url)
    
    config["last_opened_index"] = next_index
    config["last_opened_date"] = str(today)
    save_config(config)
    print(f"Opened: {url}")


def schedule_daily():
    """Schedule the script to run daily at 9 AM."""
    schedule.every().day.at("09:00").do(open_subreddit)
    print("Scheduled to run daily at 9 AM.")
    while True:
        schedule.run_pending()
        time.sleep(60)


def main():
    parser = argparse.ArgumentParser(description="Subreddit Top Monthly Rotator")
    parser.add_argument("--add", nargs="+", help="Add subreddits to the list")
    parser.add_argument("--now", action="store_true", help="Open today's subreddit immediately")
    parser.add_argument("--list", action="store_true", help="List saved subreddits")
    parser.add_argument("--clear", action="store_true", help="Clear the subreddit list")
    parser.add_argument("--daemon", action="store_true", help="Run as a daemon (daily at 9 AM)")
    args = parser.parse_args()

    if args.add:
        add_subreddits(args.add)
    elif args.now:
        open_subreddit()
    elif args.list:
        list_subreddits()
    elif args.clear:
        clear_subreddits()
    elif args.daemon:
        schedule_daily()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()