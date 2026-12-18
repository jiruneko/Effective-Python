from urllib.parse import parse_qs

my_values = parse_qs("red=5&blue=0&green=", keep_blank_values=True)
print(repr(my_values))

red = my_values.get("red", [""])[0] or 0
green = my_values.get("green", [""])[0] or 0
opacity = my_values.get("opacity", [""])[0] or 0
print(f"Red: {red!r}")
print(f"Green: {green!r}")
print(f"Opacity: {opacity!r}")

red_str = my_values.get("red", [""])

green_str = my_values.get("green", [""])

def get_first_int(values, key, default=0):
    found = values.get(key, [""])
    if found[0]:
        return int(found)
    return default

green = get_first_int(my_values, "green")
print(green)