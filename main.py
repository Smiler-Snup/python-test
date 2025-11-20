import time
from datetime import datetime

import csv

MONTHS = {
    'января': 1, 
    'февраля': 2, 
    'марта': 3, 
    'апреля': 4,
    'мая': 5, 
    'июня': 6, 
    'июля': 7, 
    'августа': 8,
    'сентября': 9, 
    'октября': 10, 
    'ноября': 11, 
    'декабря': 12
}

REVERSE_MONTHS = {
    1: 'января', 
    2: 'февраля', 
    3: 'марта', 
    4: 'апреля',
    5: 'мая', 
    6: 'июня', 
    7: 'июля', 
    8: 'августа',
    9: 'сентября', 
    10: 'октября', 
    11: 'ноября', 
    12: 'декабря'
}

def parse_date(date_str:str) -> datetime:
    
    cleaned = date_str.replace(' г.', '').replace(' мсек', '').replace('  ', ' ')
    
    parts = cleaned.split()
    
    day = int(parts[0])
    month_str = parts[1]
    year = int(parts[2])
    time_str = parts[3]
    
    month = MONTHS[month_str]
    
    time_parts = time_str.split(':')
    hour = int(time_parts[0])
    minute = int(time_parts[1])
    
    seconds_parts = time_parts[2].split('.')
    second = int(seconds_parts[0])
    microsecond = int(seconds_parts[1]) * 1000
    
    return datetime(year, month, day, hour, minute, second, microsecond)

def select(start:datetime,end:datetime, difference:float):

    if start > end:
        return []

    if difference <= 0:
        return []

    selected = []

    filtered = [row for row in data if start <= row[1] <= end]

    sorted_data = sorted(filtered, key=lambda x: x[1])

    for i in range(1,len(sorted_data)):

        row_before = sorted_data[i-1]
        row_current = sorted_data[i]

        for j in range(2,len(row_current)):

            value = abs(row_current[j] - row_before[j])

            if value > difference:
                selected.append(row_current)
                break

    return selected

def save_to_csv(data, filename:str):

    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file, delimiter=';')
        
        writer.writerow(headers)
        
        for row in data:
            datetime = row[1]
            day = datetime.day
            month_num = datetime.month
            year = datetime.year
            hour = datetime.hour
            minute = datetime.minute
            second = datetime.second
            millisecond = datetime.microsecond // 1000
            
            month_russian = REVERSE_MONTHS[month_num]
            
            formatted_date = f"{day} {month_russian} {year} г. {hour}:{minute:02d}:{second:02d}.{millisecond:03d} мсек"
            formatted_row = [row[0], formatted_date] + row[2:]
            writer.writerow(formatted_row)

filename = '786442_Ribbon1 Сводная.csv'

with open(filename) as file:

    headers = next(file).rstrip().split(';')

    data = []

    for line in file:

        row = line.rstrip().split(';')

        parse_row = []

        id = int(row[0])
        date = parse_date(row[1])

        parse_row.append(id)
        parse_row.append(date)

        for i in range(2,len(row)):
            
            value = float(row[i].replace(',','.'))

            parse_row.append(value)

        data.append(parse_row)

start = parse_date("18 августа 2022 г. 7:58:28.012 мсек")
end = parse_date("18 августа 2022 г. 7:58:35.032 мсек")

diff = 105

start_time = time.time()
result = select(start,end,diff)
end_time = time.time()

print(f"Время выполнения: {end_time - start_time:.6f} секунд")
print(f"Найдено записей: {len(result)}")

save_to_csv(result,'result.csv')