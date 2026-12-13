# EdTech — Вариант A. Каталог

Ты отвечаешь за сервис **«Каталог»**. Твоя задача — реализовать метод `GET /courses/{courseCode}/intake`.

## Требования к методу

- **A-1.** Параметр `courseCode` — обязательный string в пути.
- **A-2.** При запросе известного курса с открытым набором → HTTP 200, строковые `courseId` и `cohortId`.
- **A-3.** При запросе неизвестного курса → HTTP 404, `code = COURSE_NOT_FOUND`.
- **A-4.** При запросе известного курса без открытого набора → HTTP 409, `code = INTAKE_CLOSED`.
- **A-5.** Заголовок `X-Trace-Id` — обязательный string.

## Запуск

```bash
docker compose up --build -d
curl http://localhost:8081/healthz
curl http://localhost:8081/courses/SYS-API/intake
```

## Интеграция с соседом (команда B)

Твой клиент вызывает сервис B (`POST /eligibility-checks`). По умолчанию вызывается локальный stub. Чтобы вызвать **реальный сервис B** другого студента:

### 1. Пробрось свой сервис наружу (чтобы B мог вызвать тебя — если нужно)

```bash
ngrok http 8081
```
Скопируй URL из вывода ngrok (вида `https://abc123.ngrok-free.app`) и отправь команде D (они вызывают тебя).

### 2. Получи URL сервиса B

Команда B пробросит свой сервис и пришлёт URL. Например: `https://def456.ngrok-free.app`

### 3. Вызови реальный сервис B

```bash
# Данные своего сервиса (ответ от A) передаём через stdin
echo '{"courseId":"course-sys-api","cohortId":"cohort-2025-q1","learnerId":"learner-001","traceId":"trace-001"}' | \
  NEIGHBOR_URL=https://def456.ngrok-free.app python clients/team-a/client.py
```

## Трассировка

После вызова клиента сохрани трассу:

```bash
echo '{"courseId":"course-sys-api","cohortId":"cohort-2025-q1","learnerId":"learner-001","traceId":"trace-edtech-001"}' | \
  NEIGHBOR_URL=https://def456.ngrok-free.app python clients/team-a/client.py > artifacts/runs/trace.json
```
