# Нейминг (п. 6.2–6.3)

| Было | Стало | Почему |
|---|---|---|
| `LK_employee` | `employee_account` | единый язык (английский), без аббревиатуры «ЛК» |
| `user_kabinet` | `user_account` | убран транслит |
| `Student_name` | `student_name` | snake_case без заглавной в начале |
| `lichnyKabinetEmployee` | `employeeAccount` | camelCase, английский |
| `/api/LK_employee/get-Dannye?user_Nomer=304` | `/api/employee-account/data?user-number=304` | kebab-case, один язык; глагол `get` избыточен — его задаёт HTTP-метод GET |

## Финальное задание

Было: `https://server.example/LK_employee/get-Dannye?user_Nomer=304`

Стало: `https://server.example/employee-account/data?user-number=304`

Выбранная система: английский язык, kebab-case для пути и параметров запроса, без транслита и непонятных сокращений.
