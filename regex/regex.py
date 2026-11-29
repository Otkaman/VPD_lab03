import re

powers = [str(2 ** n) for n in range(65)]

with open("VPD_Lab3.txt", "r", encoding="utf-8") as file:
    text = file.read().strip()

print("Размер исходного файла (символов):", len(text))

# 3.3 подсчёт неперекрывающихся вхождений
total = 0
for value in powers:
    count = len(re.findall(re.escape(value), text))
    total += count
    print(value, count)
print("Всего совпадений:", total)

# 3.4 удаление от 2^64 к 2^0
result = text
for value in reversed(powers):
    result = re.sub(re.escape(value), "", result)

with open("VPD_Lab3_final.txt", "w", encoding="utf-8") as file:
    file.write(result)
print("Размер итогового файла:", len(result))

# 3.5 перекрывающиеся совпадения
pattern = re.escape("1024")
normal = re.findall(pattern, text)
overlapping = re.findall(rf"(?=({pattern}))", text)
print("1024: обычный / перекрывающийся поиск:", len(normal), len(overlapping))
