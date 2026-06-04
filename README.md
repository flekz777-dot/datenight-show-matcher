# 🎬 DateNight Show Matcher

CLI-додаток на Python + Claude API. Сканує (mock) Instagram профіль дівчини,
аналізує її інтереси та підбирає серіал для побачення — доступний на Netflix або HBO.

## Архітектура

```
main.py                        ← CLI точка входу
orchestrator.py                ← Агент-координатор (Sonnet)
agents/
  insta_reader.py              ← Agent #1: Mock Instagram профілі
  sub_agents.py                ← Agent #2 Profiler (Sonnet)
                                  Agent #3 Show Matcher (Sonnet)
                                  Agent #4 Streaming Checker (Haiku + MCP tool)
mcp/
  streaming_server.py          ← MCP-style tool: перевірка Netflix/HBO
data/
  catalog.json                 ← База серіалів з платформами
```

## Потік даних

```
@username
   ↓
[Agent #1] insta_reader    → raw profile text (mock)
   ↓
[Agent #2] profiler        → { primary_interests, aesthetic_vibe, recommended_genres }
   ↓
[Agent #3] show_matcher    → [ "Show1", "Show2", "Show3", "Show4", "Show5" ]
   ↓
[Agent #4] streaming_checker (Haiku + MCP tool) → [ { show, platforms } ] — тільки Netflix/HBO
   ↓
[Orchestrator] → красивий вивід в консоль
```

## Встановлення

```bash
pip install anthropic python-dotenv
```

Створи `.env` файл:
```
ANTHROPIC_API_KEY=sk-ant-...
```

## Запуск

```bash
python main.py @art_girl
python main.py @tech_babe
python main.py @fitness_queen
python main.py @будь-який-нік   # використає дефолтний профіль
```

## Приклад виводу

```
🔍 Scanning profile @art_girl...
✅ Profile loaded
🧠 Analyzing interests...
✅ Profile analyzed: moody, artistic, cinephile aesthetic
🎬 Finding matching shows...
✅ Candidates: Succession, Dark, Barry, Sharp Objects, Station Eleven
📡 Checking Netflix & HBO availability...
✅ Found 4 shows on your subscriptions

🎬 DateNight Show Matcher — Results for @art_girl
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

👤 Profile Vibe: moody, artistic, cinephile aesthetic
🎯 Her Interests: arthouse film, contemporary art, literature

📺 TOP PICKS FOR TONIGHT:

1. Dark — Netflix
   💬 Why it's perfect: ...

2. Sharp Objects — HBO
   💬 Why it's perfect: ...

3. Station Eleven — HBO
   💬 Why it's perfect: ...

✨ Pro tip: ...
```

## Моделі

| Агент | Модель | Причина |
|-------|--------|---------|
| Profiler | claude-3-5-sonnet-20241022 | Глибокий психографічний аналіз |
| Show Matcher | claude-3-5-sonnet-20241022 | Творчий підбір з аргументацією |
| Streaming Checker | claude-3-5-haiku-20241022 | Простий інструментальний виклик |
| Orchestrator | claude-3-5-sonnet-20241022 | Фінальний форматований вивід |
