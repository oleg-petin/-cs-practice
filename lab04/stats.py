def parse_record(line: str) -> dict:
    fields = [f.strip() for f in line.split(';')]
    if len(fields) != 3:
        raise ValueError('неверное количество полей')

    name, raw_temp, day = fields
    if not name or not day:
        raise ValueError('город или дата не указаны')

    try:
        value = float(raw_temp)
    except ValueError:
        raise ValueError('температура должна быть числом')

    return {'city': name, 'temperature': value, 'date': day}

def read_valid(lines: list[str]) -> list[dict]:
    result = []
    for text in lines:
        text = text.strip()
        if not text:
            continue
        try:
            result.append(parse_record(text))
        except ValueError:
            continue
    return result

def average_by_city(records: list[dict]) -> dict:
    data = {}
    for rec in records:
        data.setdefault(rec['city'], []).append(rec['temperature'])

    return {
        name: round(sum(values) / len(values), 1)
        for name, values in data.items()
    }

def warmest_city(records: list[dict]) -> str:
    means = average_by_city(records)
    # при равенстве средних выбирается город первый по алфавиту
    return sorted(means, key=lambda name: (-means[name], name))[0]
