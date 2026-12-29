"""Compare recorded listing sequences and simulate removing links to exact targets."""

import argparse
import json
from collections import Counter
from pathlib import Path


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def require(condition, message):
    if not condition:
        raise ValueError(message)


def label(value):
    return isinstance(value, str) and bool(value.strip())


def strings(values):
    return isinstance(values, list) and all(label(v) for v in values)


def validate(data):
    require(isinstance(data, dict) and data.keys() <= {"series", "cuts"}, "expected series and optional cuts")
    series, cuts = data.get("series"), data.get("cuts", {})
    require(isinstance(series, dict) and series, "series must be a nonempty object")
    require(isinstance(cuts, dict), "cuts must map names to target lists")
    for name, targets in cuts.items():
        require(label(name) and strings(targets) and targets, "each cut requires a name and a list of targets")
    for name, item in series.items():
        require(label(name) and isinstance(item, dict), "expected a named series")
        require(item.keys() <= {"start", "pages", "expected"}, "unknown series field")
        require(label(item.get("start")), "each start must be a URL string")
        require("expected" not in item or strings(item["expected"]), "expected must be a list of ID strings")
        pages = item.get("pages")
        require(isinstance(pages, dict), "pages must map URLs to observations")
        for url, page in pages.items():
            require(label(url) and isinstance(page, dict), "invalid page entry")
            require(page.keys() <= {"ids", "next"}, "unknown page field")
            require(strings(page.get("ids")), "supply ordered ID strings, omit unobserved pages")
            require(page.get("next") is None or label(page["next"]), "next must be a URL string or null")
    return series, cuts


def trace(series, removed):
    current = series["start"]
    seen = set()
    counts = Counter()
    steps = []
    previous = set()
    while True:
        if current in removed:
            stop = "cut"
            break
        if current in seen:
            stop = "cycle"
            break
        if current not in series["pages"]:
            stop = "unobserved"
            break
        seen.add(current)
        page = series["pages"][current]
        ids = page["ids"]
        local = Counter(ids)
        members = local.keys()
        steps.append({"url": current, "count": len(ids), "new": len(members - counts.keys()),
                      "repeated_within": {k: n for k, n in local.items() if n > 1},
                      "overlap_earlier": sorted(members & counts.keys()),
                      "overlap_previous": sorted(members & previous)})
        counts.update(local)
        previous = members
        if "next" not in page:
            stop = "unknown_next"
            break
        if page["next"] is None:
            stop = "end"
            break
        current = page["next"]
    expected = set(series["expected"]) if "expected" in series else None
    return {
        "stop": stop, "at": current, "steps": steps, "distinct_items": len(counts),
        "repeated_ids": sorted(k for k, count in counts.items() if count > 1),
        "unseen_expected": sorted(expected - counts.keys()) if expected is not None else None,
        "outside_expected": sorted(counts.keys() - expected) if expected is not None else None,
    }, set(counts)


def compare(data):
    series, cuts = validate(data)
    original = {}
    for name, item in series.items():
        original[name] = trace(item, set())
    all_ids = set().union(*(ids for _, ids in original.values()))
    observed_targets = {step["url"] for row, _ in original.values() for step in row["steps"]}
    observed_targets.update(row["at"] for row, _ in original.values() if row["stop"] == "unobserved")

    def simulate(targets):
        changes = {}
        remaining = set()
        for name, item in series.items():
            row, after = trace(item, targets)
            remaining.update(after)
            changes[name] = {"lost_ids": sorted(original[name][1] - after),
                             "stop": row["stop"], "at": row["at"]}
        return {"lost_ids": sorted(all_ids - remaining), "series": changes,
                "unmatched_targets": sorted(targets - observed_targets)}

    return {
        "scope": "Observed continuation paths only. Check stop reasons and other entrances.",
        "baseline": {"distinct_items": len(all_ids),
                     "series_item_pairs": sum(len(ids) for _, ids in original.values()),
                     "series": {name: row for name, (row, _) in original.items()}},
        "cuts": {name: simulate(set(targets)) for name, targets in cuts.items()},
        "combined": simulate(set().union(*cuts.values())) if len(cuts) > 1 else None,
    }


def counts(report):
    """Use input order for series and cuts. All labels, URLs and IDs stay private."""
    def series(row):
        steps = [dict(count=s["count"], new=s["new"], repeated_within=len(s["repeated_within"]),
                      overlap_earlier=len(s["overlap_earlier"]), overlap_previous=len(s["overlap_previous"]))
                 for s in row["steps"]]
        result = dict(stop=row["stop"], distinct_items=row["distinct_items"],
                      repeated=len(row["repeated_ids"]), steps=steps)
        for key in ("unseen_expected", "outside_expected"):
            result[key] = None if row[key] is None else len(row[key])
        return result

    def cut(row):
        return dict(lost=len(row["lost_ids"]), unmatched_targets=len(row["unmatched_targets"]),
                    series=[dict(lost=len(s["lost_ids"]), stop=s["stop"]) for s in row["series"].values()])

    baseline = report["baseline"]
    return dict(scope=report["scope"],
                baseline=dict(distinct_items=baseline["distinct_items"],
                              series_item_pairs=baseline["series_item_pairs"],
                              series=[series(s) for s in baseline["series"].values()]),
                cuts=[cut(row) for row in report["cuts"].values()],
                combined=cut(report["combined"]) if report["combined"] else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("input", type=Path, help="local UTF-8 JSON, see references/faceted-navigation-cases.md")
    parser.add_argument("--details", action="store_true", help="include private URLs, labels and item IDs")
    args = parser.parse_args()
    try:
        record = json.loads(args.input.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object)
        report = compare(record)
        print(json.dumps(report if args.details else counts(report), ensure_ascii=True, indent=2))
    except (UnicodeError, OSError, RecursionError):
        parser.error("Invalid input: cannot read the local UTF-8 JSON file")
    except ValueError as error:
        parser.error(f"Invalid input: {error}")
