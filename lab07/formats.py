import json


def csv_to_records(text: str) -> list:
    if text.strip() == '':
        return []

    lines = [line for line in text.splitlines() if line.strip()]

    names = [name.strip() for name in lines[0].split(',')]

    records = []

    for line in lines[1:]:
        values = [value.strip() for value in line.split(',')]

        record = {}

        for i in range(len(names)):
            if i < len(values):
                record[names[i]] = values[i]
            else:
                record[names[i]] = ''

        records.append(record)

    return records


def parse_settings(lines: list) -> dict:
    settings = {}
    key = ''

    for line in lines:
        line = line.split('#', 1)[0].strip()

        if line == '':
            continue

        if line.startswith('-'):
            value = line[1:].strip()

            if key and isinstance(settings.get(key), list):
                settings[key].append(parse_value(value))

        elif ':' in line:
            parts = line.split(':', 1)

            key = parts[0].strip()
            value = parts[1].strip()

            if value == '':
                settings[key] = []
            else:
                settings[key] = parse_value(value)

    return settings


def parse_value(value):
    value = value.strip()

    if value.lower() in ('true', 'yes'):
        return True

    if value.lower() in ('false', 'no'):
        return False

    if ',' in value:
        try:
            return float(value.replace(',', '.'))
        except ValueError:
            return value

    try:
        return int(value)
    except ValueError:
        pass

    try:
        return float(value)
    except ValueError:
        return value


def merge_by_key(rows: list, extra: dict, key: str = 'id') -> list:
    result = []

    for row in rows:
        new_row = row.copy()

        if key in row and row[key] in extra:
            for name, value in extra[row[key]].items():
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


print(parse_settings(["rate: 3,5 # c запятой"]))