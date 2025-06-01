from typing import Iterable
from .core import UserReport


def to_markdown(r: UserReport) -> str:
  lines: list[str] = []
  lines.append(f"# Portfolio Report")
  lines.append("")
  lines.append(f"Repos: {r.repo_count}")
  lines.append("")
  lines.append("## Top Languages")
  for k, v in r.top_languages.items():
    lines.append(f"- {k}: {v}")
  lines.append("")
  lines.append("## Top Repos")
  for t in r.top_repos:
    lines.append(f"- {t.name} ⭐ {t.stars} ⑂ {t.forks} ({t.language or 'Unknown'})")
  return "\n".join(lines)

