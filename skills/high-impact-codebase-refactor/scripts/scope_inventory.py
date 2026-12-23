"""Print a read-only inventory of tracked and untracked non-ignored paths."""
import argparse
import json
import os
import subprocess
from collections import Counter
from pathlib import Path


def git(root, *args):
    return subprocess.check_output(["git", "-C", root, *args])


def inventory(location):
    root = Path(os.fsdecode(git(location, "rev-parse", "--show-toplevel").removesuffix(b"\n")))
    def files(*flags):
        raw = git(root, "ls-files", "-z", *flags)
        return {os.fsdecode(path) for path in raw.split(b"\0") if path}
    tracked = files("--cached")
    untracked = files("--others", "--exclude-standard")
    deleted = files("--deleted")
    for path in sorted(tracked | untracked):
        status = "deleted" if path in deleted else "tracked" if path in tracked else "untracked"
        yield {"path": path, "status": status, "area": path.split("/", 1)[0] if "/" in path else "(root)"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", default=".")
    parser.add_argument("--paths", action="store_true", help="Include individual path records")
    args = parser.parse_args()
    rows = list(inventory(args.directory))
    result = {"total": len(rows), "areas": dict(Counter(row["area"] for row in rows)),
              "status": dict(Counter(row["status"] for row in rows))}
    if args.paths:
        result["paths"] = rows
    print(json.dumps(result, indent=2, sort_keys=True))
