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


def parse_value(value: str):
    value = value.strip()
    low = value.lower()

    if low in ('true', 'yes'):
        return True
    if low in ('false', 'no'):
        return False

    # Целое число (только необязательный знак и цифры)
    s = value[1:] if value.startswith(('+', '-')) else value
    if s.isdigit():
        return int(value)

    # Дробное число с точкой (без запятых, экспонент '1e5', 'inf', 'nan')
    if '.' in s and s.count('.') == 1:
        left, right = s.split('.')
        if (left.isdigit() or right.isdigit()) and (not left or left.isdigit()) and (not right or right.isdigit()):
            return float(value)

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



def merge_by_key(rows: list, extra: dict, key: str = 'id') -> list:
    result = []

    for row in rows:
        new_row = row.copy()

        identifier = row.get(key)

        if identifier in extra:
            for name, value in extra[identifier].items():
                if name not in new_row:
                    new_row[name] = value

        result.append(new_row)

    return result


def records_to_json(records: list) -> str:
    return json.dumps(
        records,
        ensure_ascii=False,
        indent=2,
        sort_keys=True
    )