# VPD_Lab03 — Строки, кодировки, Base64, регулярные выражения и URI

ОС: Linux
Кодировка файлов: UTF-8 (без BOM)

## strings/ (часть I)
```
cd strings
gcc -o ascii ascii.c && ./ascii                       # 2.1
gcc -o utf8 utf8.c && ./utf8                          # 2.2
gcc -o types types.c && ./types                       # 2.3
gcc -o wide wide.c && ./wide                          # 2.4 (wchar_t)
gcc -o stdint_demo stdint_demo.c && ./stdint_demo     # 2.5
python3 utf32.py                                      # 2.6 UTF-8 / UTF-32 / BOM
python3 encoding.py                                   # 2.7 байт 0xB8
python3 base64_demo.py                                # 2.8 Base64, padding, URL-safe
python3 homoglyphs.py                                 # 2.9
gcc -o identifiers identifiers.c && ./identifiers; python3 identifiers.py; node identifiers.js   # 2.10
# 2.11: открыть entities.html в браузере
```
Windows: перед запуском `chcp 65001` для корректного вывода UTF-8.

## regex/ (часть II)
```
cd regex
gcc -o generator generator.c
./generator > VPD_Lab3.txt        # Windows: .\generator.exe > VPD_Lab3.txt
python3 regex.py
```
Перед запуском впишите в `generator.c` свои имя/фамилию/отчество латиницей и пересоздайте `VPD_Lab3.txt`.

## web/ (части III–IV)
Открыть `index.html` в браузере. Разбор URI: `node uri_demo.js`.

## NAMING.md — часть V (нейминг)
