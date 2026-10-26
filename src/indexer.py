"""
GitGrass Indexer
Scans all generated records under records/ and updates README.md with live metrics and table.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, List, Tuple


def parse_record_metadata(file_path: Path) -> Dict[str, str]:
    """Extracts frontmatter metadata or title/date from record markdown."""
    content = file_path.read_text(encoding="utf-8")
    meta = {
        "title": file_path.stem,
        "date": "Unknown",
        "domain": "General Tech",
        "path": str(file_path.as_posix()),
    }

    # Extract YAML frontmatter
    fm_match = re.match(r"^---\n([\s\S]*?)\n---", content)
    if fm_match:
        fm_text = fm_match.group(1)
        for line in fm_text.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                k = k.strip().lower()
                v = v.strip().strip('"').strip("'")
                if k in meta:
                    meta[k] = v

    # Fallback to date from filename (YYYY-MM-DD-...)
    date_match = re.match(r"^(\d{4}-\d{2}-\d{2})", file_path.name)
    if date_match and meta["date"] == "Unknown":
        meta["date"] = date_match.group(1)

    return meta


def collect_all_records(records_dir: Path = Path("records")) -> List[Dict[str, str]]:
    """Finds all .md records sorted by date descending."""
    if not records_dir.exists():
        return []

    records = []
    for p in records_dir.rglob("*.md"):
        if p.name == "README.md":
            continue
        meta = parse_record_metadata(p)
        records.append(meta)

    # Sort descending by date, then title
    records.sort(key=lambda r: (r["date"], r["title"]), reverse=True)
    return records


def generate_archive_markdown(records: List[Dict[str, str]]) -> str:
    """Generates the markdown table and statistics summary for README."""
    total_records = len(records)

    # Domain distribution
    domain_counts: Dict[str, int] = {}
    for r in records:
        d = r.get("domain", "General Tech")
        domain_counts[d] = domain_counts.get(d, 0) + 1

    domain_summary = " · ".join(
        f"`{domain}: {count}`"
        for domain, count in sorted(domain_counts.items(), key=lambda x: -x[1])
    ) or "`No records yet`"

    lines = [
        "<!-- DAILY_ARCHIVE_START -->",
        f"**Total Records**: `{total_records}` | **Domains**: {domain_summary}",
        "",
        "| Date | Domain | Title | File |",
        "| :--- | :--- | :--- | :--- |",
    ]

    if not records:
        lines.append("| - | - | *No daily records committed yet.* | - |")
    else:
        for r in records[:30]:  # Show latest 30 in table
            date = r["date"]
            domain = r["domain"]
            title = r["title"]
            rel_path = r["path"]
            lines.append(f"| `{date}` | **{domain}** | {title} | [View Document]({rel_path}) |")

        if total_records > 30:
            lines.append(f"| ... | *and {total_records - 30} more older records in `/records/`* | | |")

    lines.append("<!-- DAILY_ARCHIVE_END -->")
    return "\n".join(lines)


def update_readme(readme_path: Path = Path("README.md")) -> bool:
    """Injects archive section into README.md."""
    if not readme_path.exists():
        return False

    content = readme_path.read_text(encoding="utf-8")
    records = collect_all_records()
    archive_md = generate_archive_markdown(records)

    pattern = r"<!-- DAILY_ARCHIVE_START -->[\s\S]*?<!-- DAILY_ARCHIVE_END -->"
    if re.search(pattern, content):
        new_content = re.sub(pattern, archive_md, content)
    else:
        new_content = content + "\n\n## 📚 Daily Knowledge Archive\n\n" + archive_md + "\n"

    readme_path.write_text(new_content, encoding="utf-8")
    return True


if __name__ == "__main__":
    records = collect_all_records()
    print(f"Indexed {len(records)} records.")
    update_readme()
    print("README updated successfully.")
