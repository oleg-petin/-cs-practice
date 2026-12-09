import sys

def parse_record(line: str) -> dict:
    city, temp, date = line.split(";")
    return {"city": city, "tempreture":float(temp), "dste": date}

def average_by_city(records: list[dict]) -> dict:
    total, count = records
    records = dict()
    for city in total:
        records[city] = total[city]/count[city]
    return records

def read_valid(lines: list[str]) -> list[dict]:
    total = {}
    count = {}
    

def warmest_city(total,count):
    best = ""
    for city in total:
        if best == "" or total[city] / count[city] > total[best] / count[best]:
            best = city
    return best 
    