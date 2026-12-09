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


