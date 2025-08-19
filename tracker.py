import json
from datetime import date
from pathlib import Path
import argparse

DB = Path(__file__).with_name("habits.json")

def load():
    if not DB.exists():
        return {"habits": []}
    return json.loads(DB.read_text())

def save(data):
    DB.write_text(json.dumps(data, indent=2))

def add(name):
    data = load()
    if any(h["name"] == name for h in data["habits"]):
        print(f"Habit '{name}' already exists.")
        return
    data["habits"].append({"name": name, "log": []})
    save(data)
    print(f"Added habit: {name}")

def done(name):
    data = load()
    for h in data["habits"]:
        if h["name"] == name:
            today = str(date.today())
            if h["log"] and h["log"][-1] == today:
                print("Already logged today.")
            else:
                h["log"].append(today)
                save(data)
                print(f"Logged '{name}' for {today}")
            return
    print(f"Habit '{name}' not found.")

def list_habits():
    data = load()
    if not data["habits"]:
        print("No habits yet. Use 'add' to create one.")
        return
    for h in data["habits"]:
        streak = 0
        # compute simple current streak
        prev = None
        for d in reversed(h["log"]):
            if prev is None:
                streak = 1
            else:
                # naive daily adjacency check
                from datetime import datetime, timedelta
                if datetime.fromisoformat(prev) - datetime.fromisoformat(d) == timedelta(days=1):
                    streak += 1
                else:
                    break
            prev = d
        print(f"- {h['name']}: {len(h['log'])} total, current streak {streak}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog="habit")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add")
    p_add.add_argument("name")

    p_done = sub.add_parser("done")
    p_done.add_argument("name")

    sub.add_parser("list")

    args = parser.parse_args()
    if args.cmd == "add":
        add(args.name)
    elif args.cmd == "done":
        done(args.name)
    elif args.cmd == "list":
        list_habits()
