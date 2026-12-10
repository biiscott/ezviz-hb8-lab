"""Summarize manually recorded camera startup measurements; no network access."""
import argparse
import csv
import math
import statistics
from collections import defaultdict
from pathlib import Path


def summarize(stream):
    reader = csv.DictReader(stream)
    if reader.fieldnames != ['app', 'scenario', 'success', 'seconds']:
        raise ValueError('Expected columns: app,scenario,success,seconds')
    groups = defaultdict(list)
    for line, row in enumerate(reader, 2):
        if None in row or any(value is None for value in row.values()):
            raise ValueError(f'Line {line}: malformed row')
        app, scenario, success, seconds = (row[k].strip() for k in reader.fieldnames)
        if app not in {'ezviz', 'home_assistant'} or not scenario or success not in {'true', 'false'}:
            raise ValueError(f'Line {line}: invalid app, scenario or success')
        value = None
        if success == 'true':
            try:
                value = float(seconds)
            except ValueError:
                raise ValueError(f'Line {line}: successful trials need a duration') from None
            if not math.isfinite(value) or value < 0:
                raise ValueError(f'Line {line}: duration must be finite and nonnegative')
        elif seconds:
            raise ValueError(f'Line {line}: failed trials must have an empty duration')
        groups[(app, scenario)].append(value)
    if not groups:
        raise ValueError('No measurements found')
    result = []
    for (app, scenario), trials in sorted(groups.items()):
        durations = sorted(v for v in trials if v is not None)
        result.append(dict(
            app=app, scenario=scenario, trials=len(trials), successes=len(durations),
            success_rate=len(durations) / len(trials),
            median_seconds=statistics.median(durations) if durations else None,
            p95_seconds=durations[math.ceil(0.95 * len(durations)) - 1] if durations else None,
        ))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path)
    args = parser.parse_args()
    try:
        with args.csv.open(encoding='utf-8-sig', newline='') as stream:
            results = summarize(stream)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f'Invalid measurements: {error}\n')
    import json
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
