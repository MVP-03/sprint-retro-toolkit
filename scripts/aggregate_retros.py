import os
import re
import argparse
from collections import Counter

# TODO: finish this — currently just extracts Stop sections, doesn't cluster themes yet


def extract_section(text: str, section: str) -> list[str]:
    pattern = rf"## {re.escape(section)}.*?\n(.*?)(?=\n##|\Z)"
    match = re.search(pattern, text, re.DOTALL)
    if not match:
        return []
    lines = match.group(1).strip().splitlines()
    return [l.lstrip("- ").strip() for l in lines if l.strip() and l.strip() != "-"]


def aggregate(retro_dir: str):
    all_stops = []

    for filename in os.listdir(retro_dir):
        if not filename.endswith(".md"):
            continue
        with open(os.path.join(retro_dir, filename), encoding="utf-8") as f:
            text = f.read()
        stops = extract_section(text, "What should we stop doing?")
        all_stops.extend(stops)

    print(f"\nFound {len(all_stops)} 'stop' items across {len(os.listdir(retro_dir))} retros\n")
    for item in all_stops:
        print(f"  - {item}")

    # TODO: group by semantic similarity — needs embeddings or at least keyword clustering


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", default="retros", help="Directory of retro .md files")
    args = parser.parse_args()
    aggregate(args.dir)
