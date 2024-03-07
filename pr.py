import re
def extract_numbers_and_unit(s):
    match = re.match(r'(\d+\.\d+|\d+)([A-Za-z]+)', s)
    if match:
        number = match.group(1)
        unit = match.group(2)
        return number, unit
    else:
        return None, None

price, unit = extract_numbers_and_unit("120.90USD")
print(price, type(price), unit, type(unit))







print("")