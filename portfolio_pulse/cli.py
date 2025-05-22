import json
import sys
from .core import analyze_user


def main():
  raw = sys.stdin.read()
  data = json.loads(raw) if raw.strip() else []
  report = analyze_user(data)
  out = {
    "repo_count": report.repo_count,
    "top_languages": report.top_languages,
    "top_repos": [r.__dict__ for r in report.top_repos],
  }
  print(json.dumps(out, indent=2))


if __name__ == "__main__":
  main()

