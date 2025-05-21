from dataclasses import dataclass
from typing import Dict, List


@dataclass
class RepoSummary:
  name: str
  stars: int
  forks: int
  language: str | None


@dataclass
class UserReport:
  username: str
  repo_count: int
  top_languages: Dict[str, int]
  top_repos: List[RepoSummary]


def analyze_user(repos: List[Dict]) -> UserReport:
  lang_counts: Dict[str, int] = {}
  top: List[RepoSummary] = []

  for r in repos:
    lang = r.get("language") or "Unknown"
    lang_counts[lang] = lang_counts.get(lang, 0) + 1
    top.append(
      RepoSummary(
        name=r.get("name", ""),
        stars=int(r.get("stargazers_count", 0)),
        forks=int(r.get("forks_count", 0)),
        language=r.get("language"),
      )
    )

  top.sort(key=lambda x: (x.stars, x.forks), reverse=True)
  return UserReport(
    username="",
    repo_count=len(repos),
    top_languages=dict(sorted(lang_counts.items(), key=lambda kv: kv[1], reverse=True)),
    top_repos=top[:5],
  )

