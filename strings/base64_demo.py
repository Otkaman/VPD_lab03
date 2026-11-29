import base64

text = "大学"
utf8 = text.encode("utf-8")
encoded = base64.b64encode(utf8)
decoded_bytes = base64.b64decode(encoded)
decoded_text = decoded_bytes.decode("utf-8")

print("Text:", text)
print("UTF-8 bytes:", utf8.hex(" "))
print("Base64:", encoded.decode("ascii"))
print("Decoded bytes:", decoded_bytes.hex(" "))
print("Decoded text:", decoded_text)

# Длина: 4 * ceil(n / 3) и padding
print("\nPadding:")
for n in range(1, 7):
    chunk = bytes(range(65, 65 + n))
    b64 = base64.b64encode(chunk).decode("ascii")
    print(f"n={n}: {b64:<10} len={len(b64)}")

# Обычный и URL-safe
raw = bytes([251, 255, 239, 1, 2])
print("\nstandard:", base64.b64encode(raw).decode("ascii"))
print("urlsafe :", base64.urlsafe_b64encode(raw).decode("ascii"))
