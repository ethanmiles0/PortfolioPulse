import json

def sample():
  return [
    {"name": "tiny-tool", "stargazers_count": 3, "forks_count": 0, "language": "Python"},
    {"name": "web-widget", "stargazers_count": 12, "forks_count": 2, "language": "TypeScript"},
    {"name": "notes", "stargazers_count": 0, "forks_count": 0, "language": None},
    {"name": "ai-sandbox", "stargazers_count": 5, "forks_count": 1, "language": "Python"},
  ]

if __name__ == "__main__":
  print(json.dumps(sample(), indent=2))

