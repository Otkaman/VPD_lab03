data = bytes([0xB8])
print(data.decode("cp1251"))
try:
    print(data.decode("utf-8"))
except UnicodeDecodeError as error:
    print("UTF-8 error:", error)

print("cp1251  :", "ё".encode("cp1251").hex(" "))
print("utf-8   :", "ё".encode("utf-8").hex(" "))
print("utf-32le:", "ё".encode("utf-32-le").hex(" "))
