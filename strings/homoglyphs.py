cyr = "М3О-304БВ-26"   # М и О кириллические
lat = "M3O-304БВ-26"   # M и O латинские

for name, s in (("cyr", cyr), ("lat", lat)):
    print(name, s)
    for ch in s[:3]:
        print(f"  {ch!r} U+{ord(ch):04X} {ord(ch)}")

print("Строки равны:", cyr == lat)
