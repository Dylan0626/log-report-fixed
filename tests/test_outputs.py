"""One test per success criterion in instruction.md.

Expected values are recomputed from the access log itself, so a hand-written
or garbage report.json won't pass.
"""

import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")

REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def expected_stats():
    paths, ips, total = Counter(), set(), 0
    for line in LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = REQUEST_RE.search(line)
        if m:
            paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def load_report():
    return json.loads(REPORT.read_text())


def is_int(value):
    # bools are ints in Python, don't let true/false sneak through
    return isinstance(value, int) and not isinstance(value, bool)


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and holds one valid JSON object."""
    assert REPORT.is_file(), "no report.json"
    assert isinstance(json.loads(REPORT.read_text()), dict), "not a JSON object"


def test_report_has_exactly_required_keys():
    """Criterion 2: exactly the keys total_requests, unique_ips, top_path."""
    keys = set(load_report().keys())
    assert keys == {"total_requests", "unique_ips", "top_path"}, f"wrong keys: {sorted(keys)}"


def test_total_requests_value():
    """Criterion 3: total_requests == number of non-empty log lines."""
    data = load_report()
    assert is_int(data.get("total_requests")), "total_requests should be an integer"
    assert data["total_requests"] == expected_stats()["total_requests"]


def test_unique_ips_value():
    """Criterion 4: unique_ips == number of distinct client IPs."""
    data = load_report()
    assert is_int(data.get("unique_ips")), "unique_ips should be an integer"
    assert data["unique_ips"] == expected_stats()["unique_ips"]


def test_top_path_value():
    """Criterion 5: top_path == the most requested path."""
    data = load_report()
    assert isinstance(data.get("top_path"), str), "top_path should be a string"
    assert data["top_path"] == expected_stats()["top_path"]
