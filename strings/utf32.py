samples = ["Hello", "Привет", "ёж", "大学", "😀"]

for text in samples:
    utf8 = text.encode("utf-8")
    utf32le = text.encode("utf-32-le")
    utf32be = text.encode("utf-32-be")
    print("TEXT:", text)
    print("UTF-8     :", utf8.hex(" "), "| bytes:", len(utf8))
    print("UTF-32 LE :", utf32le.hex(" "), "| bytes:", len(utf32le))
    print("UTF-32 BE :", utf32be.hex(" "), "| bytes:", len(utf32be))
    print()

# BOM - byte order mark(есть)
text = "大学"
print("utf-32    :", text.encode("utf-32").hex(" "))
print("utf-32-le :", text.encode("utf-32-le").hex(" "))
print("utf-32-be :", text.encode("utf-32-be").hex(" "))
