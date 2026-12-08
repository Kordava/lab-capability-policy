"""Lab Capability Policy."""
import argparse
import json
import sys
from pathlib import Path



def run(profile):
    """Report the intersection and explain every unavailable capability."""
    role = set(profile["role"])
    equipment = set(profile["equipment"])
    if not all(isinstance(item, str) and item for item in role | equipment):
        raise ValueError("capability names must be nonempty strings")
    return {"allowed": sorted(role & equipment),
            "excluded": {name: "equipment" if name in role else "role"
                         for name in sorted(role ^ equipment)}}


def main():
    """Read one JSON scenario and print its result."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = run(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0
