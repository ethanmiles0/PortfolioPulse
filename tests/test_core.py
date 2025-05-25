from portfolio_pulse.core import analyze_user


def test_analyze_user_basic():
  repos = [
    {"name": "a", "stargazers_count": 2, "forks_count": 0, "language": "Py"},
    {"name": "b", "stargazers_count": 5, "forks_count": 1, "language": "TS"},
    {"name": "c", "stargazers_count": 1, "forks_count": 0, "language": "Py"},
  ]
  r = analyze_user(repos)
  assert r.repo_count == 3
  assert list(r.top_languages.keys())[0] in ("Py", "TS")
  assert r.top_repos[0].name == "b"

