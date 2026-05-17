# SubredditTopMonthlyRotator

A Python script to cycle through a list of subreddits and open the "Top this month" page for one subreddit per day. Perfect for discovering high-quality content from subreddits you care about but don’t visit daily.

## Features
- Add up to 31 subreddits via CLI.
- Opens one subreddit per day (rotates automatically).
- Persistent storage (JSON file) to track progress.
- Manual override (`--now`) to open today's subreddit immediately.
- Run as a daemon (`--daemon`) to schedule daily execution.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Femirins/SubredditTopMonthlyRotator.git
   cd SubredditTopMonthlyRotator
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/macOS
   pip install -r requirements.txt
   ```

## Usage
```bash
# Add subreddits
python rotator.py --add python learnprogramming dataisbeautiful

# List saved subreddits
python rotator.py --list

# Open today's subreddit immediately
python rotator.py --now

# Clear the subreddit list
python rotator.py --clear

# Run as a daemon (daily at 9 AM)
python rotator.py --daemon
```

## Configuration
- The script stores data in `~/.subreddit_rotator_config.json`.
- Example config:
  ```json
  {
    "subreddits": ["python", "learnprogramming", "dataisbeautiful"],
    "last_opened_index": 0,
    "last_opened_date": "2026-05-17"
  }
  ```

## License
MIT License. See [LICENSE](LICENSE) for details.