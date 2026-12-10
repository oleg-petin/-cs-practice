import json


def csv_to_records(text):
    lines = text.strip().splitlines()
    if len(lines) == 0:
        return []

    column_names = []
    for name in lines[0].split(","):
        column_names.append(name.strip())

    rows = []
    for line in lines[1:]:
        if line.strip() == "":
            continue

        cells = []
        for cell in line.split(","):
            cells.append(cell.strip())

        row = {}
        for i in range(len(column_names)):
            if i < len(cells):
                row[column_names[i]] = cells[i]
            else:
                row[column_names[i]] = ""
        rows.append(row)
    return rows

def cast_value(value):
    text = value.strip()
    lower_text = text.lower()

    if text == "":
        return text

    if lower_text == "true" or lower_text == "yes":
        return True

    if lower_text == "false" or lower_text == "no":
        return False

    try:
        return int(text)
    except ValueError:
        pass

    try:
        return float(text)
    except ValueError:
        pass

    if text.count(",") == 1:
        left, right = text.split(",")
        if left.isdigit() and right.isdigit():
            return float(left + "." + right)

    return text
def parse_settings(lines):
    settings = {}
    current_list = None 
    for line in lines:
        line = line.split("#")[0].strip()
        if line == "":
            continue
        if line.startswith("- "):
            if current_list is not None:
                item = line[2:].strip()
                settings[current_list].append(cast_value(item))
            continue
        if ":" in line:
            name, _, text_after_colon = line.partition(":")
            name = name.strip()
            text_after_colon = text_after_colon.strip()

            if text_after_colon =="":
                settings[name] = []
                current_list = name
            else:
                settings[name] = cast_value(text_after_colon)
                current_list = None
    return settings

def merge_by_key(rows, extra, key):
    merged_rows = []

    for row in rows:
        value = row.get(key)

        new_row = {}
        if value in extra:
            new_row.update(extra[value])
        new_row.update(row)

        merged_rows.append(new_row)

    return merged_rows


def records_to_json(records):
    result = json.dumps(records, indent=2, sort_keys=True, ensure_ascii=False)
    return result
