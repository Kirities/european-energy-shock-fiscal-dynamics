"""Compare archived observations with fresh Eurostat JSON-stat responses."""
import argparse
import json
from pathlib import Path
import re
from urllib.request import urlopen

DATA = Path(__file__).resolve().parent / "data"
COUNTS = {"gdp": 12, "government": 36, "fiscal-flows": 24, "hicp": 144}


def compare(name, snapshot):
    archived = json.loads((DATA / (name + ".json")).read_bytes())
    for key in ("id", "size"):
        if snapshot[key] != archived[key]:
            raise ValueError(f"{name}: changed {key}")
    for axis in archived["id"]:
        def index(source):
            return source["dimension"][axis]["category"]["index"]
        if index(archived) != index(snapshot):
            raise ValueError(f"{name}: changed {axis} coordinates")
    if len(snapshot["value"]) != COUNTS[name]:
        raise ValueError(f"{name}: incomplete series")
    for key in ("value", "status"):
        if snapshot.get(key) != archived.get(key):
            raise ValueError(f"{name}: {key} differs, review the release vintage before updating")
    print(name, snapshot["updated"], COUNTS[name], "matched")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, help="Read four fresh JSON files instead of calling Eurostat")
    args = parser.parse_args()
    lines = (DATA / "sources.md").read_text(encoding="utf8").splitlines()
    for name in COUNTS:
        if args.directory:
            raw = (args.directory / (name + ".json")).read_bytes()
        else:
            row = next(s for s in lines if s.startswith("| [" + name + ".json]"))
            url = re.search(r"https://ec\.europa\.eu/eurostat/api/[^) ]+", row).group()
            with urlopen(url, timeout=60) as response:
                raw = response.read()
        compare(name, json.loads(raw))
