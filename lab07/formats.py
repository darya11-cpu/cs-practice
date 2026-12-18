import json
import math


def csv_to_records(text: str) -> list:
    if not text.strip():
        return []

    lines = [line for line in text.splitlines() if line.strip()]
    names = [name.strip() for name in lines[0].split(',')]
    records = []

    for line in lines[1:]:
        values = [value.strip() for value in line.split(',')]
        record = {}

        for i, name in enumerate(names):
            record[name] = values[i] if i < len(values) else ''

        records.append(record)

    return records


def parse_value(value):
    value = value.strip()
    low = value.lower()

    if low in ('true', 'yes'):
        return True

    if low in ('false', 'no'):
        return False

    if '_' not in value:
        try:
            return int(value)
        except ValueError:
            pass

        try:
            num = float(value)
            if math.isfinite(num):
                return num
        except ValueError:
            pass

    return value


def parse_settings(lines: list) -> dict:
    settings = {}
    key = None

    for line in lines:
        line = line.split('#', 1)[0].strip()

        if not line:
            continue

        if line.startswith('- ') or line == '-':
            if key is not None and isinstance(settings.get(key), list):
                settings[key].append(parse_value(line[1:].strip()))

        elif ':' in line:
            name, value = line.split(':', 1)

            key = name.strip()
            value = value.strip()

            if value == '':
                settings[key] = []
            else:
                settings[key] = parse_value(value)

    return settings