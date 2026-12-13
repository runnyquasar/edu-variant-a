# EdTech — Вариант A. Каталог

Ты отвечаешь за сервис **«Каталог»**. Твоя задача — реализовать метод `GET /courses/{courseCode}/intake`.

## Требования к методу

- **A-1.** Параметр `courseCode` — обязательный string в пути.
- **A-2.** При запросе известного курса с открытым набором → HTTP 200, строковые `courseId` и `cohortId`.
- **A-3.** При запросе неизвестного курса → HTTP 404, `code = COURSE_NOT_FOUND`.
- **A-4.** При запросе известного курса без открытого набора → HTTP 409, `code = INTAKE_CLOSED`.
- **A-5.** Заголовок `X-Trace-Id` — обязательный string.

## Входные данные

| Поле | Тип | Обяз. | Пример |
|------|-----|-------|--------|
| X-Trace-Id (header) | string | Да | trace-edtech-001 |
| courseCode (path) | string | Да | SYS-API |

## Ответы

| HTTP | Поле | Тип | Обяз. | Пример |
|------|------|-----|-------|--------|
| 200 | courseId | string | Да | course-17 |
| 200 | cohortId | string | Да | cohort-12 |
| 404/409 | code | string | Да | COURSE_NOT_FOUND / INTAKE_CLOSED |

## Твой клиент

Твой сервис получает запрос от клиента команды D. После получения ответа от A, клиент A вызывает B (eligibility).

## Запуск

```bash
docker compose up --build -d
curl http://localhost:8081/healthz
curl http://localhost:8081/courses/SYS-API/intake
```
