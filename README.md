# Лабораторная работа № 3. Строки, кодировки, Base64, регулярные выражения и URI

- **ФИО:** Уцын Артём Владимирович 
- **Группа:** М3О-110БВк-26

## Окружение

| Что | Версия |
|---|---|
| ОС | <Linux> |
| Компилятор C | <gcc --version / clang --version> |
| Python | <python3 --version> |
| Node.js | <node --version> |
| Браузер | <название и версия> |
| Редактор | VS Code |
| Кодировка файлов | UTF-8 (без BOM), переводы строк LF |

## Структура проекта

```
VPD_Lab03/
├── strings/
│   ├── ascii.c
│   ├── utf8.c
│   ├── types.c
│   ├── stdint_demo.c
│   ├── wide.c
│   ├── utf32.py
│   ├── encoding.py
│   ├── base64_demo.py
│   ├── homoglyphs.py
│   ├── identifiers.c
│   ├── identifiers.py
│   ├── identifiers.js
│   └── entities.html
├── regex/
│   ├── generator.c
│   ├── VPD_Lab3.txt
│   ├── regex.py
│   └── VPD_Lab3_final.txt
├── web/
│   ├── index.html
│   ├── validation.js
│   └── uri_demo.js
├── NAMING.md
└── README.md
```

## Часть I. Байты, символы и кодировки (`strings/`)

Сборка C-программ (из папки `strings/`):

```bash
gcc -Wall -Wextra -std=c11 ascii.c -o ascii
gcc -Wall -Wextra -std=c11 utf8.c -o utf8
gcc -Wall -Wextra -std=c11 types.c -o types
gcc -Wall -Wextra -std=c11 stdint_demo.c -o stdint_demo
gcc -Wall -Wextra -std=c11 wide.c -o wide
gcc -Wall -Wextra -std=c11 identifiers.c -o identifiers
```

На Windows запуск: `.\ascii.exe` и т. д.

| Файл | Что делает | Запуск |
|---|---|---|
| `ascii.c` | Строка `Hello`: `sizeof`, `strlen`, символ, код в dec и hex. Показывает место `'\0'` | `./ascii` |
| `utf8.c` | Строки `Hello`, `Привет`, `ёж`, `大学` и пятая: `strlen`, `sizeof`, байты UTF-8 в hex. Вывод: `strlen` считает байты, а не символы | `./utf8` |
| `types.c` | Массивы `char`, `short`, `int`, `unsigned long long` с одинаковыми ASCII-кодами: одинаковый вывод, разные `sizeof` | `./types` |
| `stdint_demo.c` | `CHAR_BIT`, размеры обычных типов, `uint8_t`...`uint64_t`, `uint_least32_t`, `uint_fast32_t` | `./stdint_demo` |
| `wide.c` | `wchar_t`: `sizeof(wchar_t)`, `sizeof` массива, `wcslen`. Результат зависит от платформы | `./wide` |
| `utf32.py` | Сравнение UTF-8, UTF-32 LE и UTF-32 BE для пяти строк, `utf-32` с BOM | `python3 utf32.py` |
| `encoding.py` | Эксперимент с байтом `0xB8`: cp1251 против UTF-8, байты буквы «ё» в трёх кодировках | `python3 encoding.py` |
| `base64_demo.py` | Цикл `大学` → UTF-8 → Base64 → байты → текст, padding, URL-safe Base64 | `python3 base64_demo.py` |
| `homoglyphs.py` | Кириллические М/О и латинские M/O в `М3О-304БВ-26`: коды символов и сравнение строк | `python3 homoglyphs.py` |
| `identifiers.c`, `identifiers.py`, `identifiers.js` | Идентификаторы с кириллицей и иероглифами в C, Python и JavaScript | `./identifiers`, `python3 identifiers.py`, `node identifiers.js` |
| `entities.html` | Символ «ё» как обычный символ, `&#1105;` и `&#x451;` | открыть в браузере |

## Часть II. Регулярные выражения (`regex/`)

| Файл | Что делает |
|---|---|
| `generator.c` | Формирует контрольную последовательность из ASCII-кодов имени и фамилии, генерирует не менее 100 000 случайных цифр, вставляет последовательность 3 раза (начало, середина, конец), выводит всё одной строкой |
| `VPD_Lab3.txt` | Результат работы генератора |
| `regex.py` | Считает через `re.findall()` неперекрывающиеся вхождения 2^0...2^64, затем удаляет их через `re.sub()` от 2^64 к 2^0 |
| `VPD_Lab3_final.txt` | Результат после удаления степеней двойки |

```bash
cd regex
gcc -Wall -Wextra -std=c11 generator.c -o generator
./generator > VPD_Lab3.txt          # Windows: .\generator.exe > VPD_Lab3.txt
ls -l VPD_Lab3.txt                  # размер файла
python3 regex.py
ls -l VPD_Lab3_final.txt
```

Порядок удаления от больших степеней к меньшим важен: короткие записи (2, 4, 8, 16...) входят внутрь длинных, и если удалить их первыми, длинные числа разрушатся и не найдутся.

## Часть III. Валидация в HTML/JS (`web/`)

- `index.html`: форма с полями ФИО, номер группы, телефон, e-mail, дата, URI.
- `validation.js`: regex-проверки.
  - группа: `^М3О-\d{3}БВ-\d{2}$` (латинские M/O не проходят)
  - телефон: один учебный формат `+7 (999) 123-45-67`
  - e-mail: упрощённое правило, не полная реализация RFC
  - дата: форма `YYYY-MM-DD` плюс семантическая проверка (например, `2026-02-31` проходит regex, но не существует)

Запуск: открыть `web/index.html` в браузере.

## Часть IV. URI (`web/uri_demo.js`)

Разбор тестового URI на схему, хост, порт, путь, запрос и фрагмент: сначала учебной регуляркой, затем штатным `URL`. Также `encodeURIComponent()` и `decodeURIComponent()` для `М3О-304БВ-26`.

```bash
node web/uri_demo.js
```

Percent-encoding, HTML-сущности и Base64 это три разных механизма для трёх разных контекстов.

## Часть V. Нейминг (`NAMING.md`)

Исправленные примеры именования и обоснование выбранной системы: английский язык, без транслита и русских аббревиатур, kebab-case в путях и параметрах URI. Итоговый URI:

```
https://server.example/personal-account/employee?user-id=304
```

## Краткий итог

- **Байт**: единица хранения (обычно 8 бит, формально `CHAR_BIT`).
- **Code point**: номер символа в Unicode (например, U+0451).
- **Code unit**: минимальная единица кодировки (8 бит в UTF-8, 16 в UTF-16, 32 в UTF-32).
- **Символьная кодировка**: правило превращения code point в байты.
- **Base64**: представление произвольных байтов ASCII-текстом, не кодировка Unicode.
- **Percent-encoding**: экранирование байтов в URI (`%D0%9C`).
