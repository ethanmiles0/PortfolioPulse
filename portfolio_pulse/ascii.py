from .core import UserReport


def lang_bar(r: UserReport, width: int = 30) -> str:
  total = sum(r.top_languages.values()) or 1
  parts = []
  for lang, count in list(r.top_languages.items())[:5]:
    n = max(1, round(width * (count / total)))
    parts.append(f"{lang[:8]:<8} | " + "#" * n)
  return "\n".join(parts)

