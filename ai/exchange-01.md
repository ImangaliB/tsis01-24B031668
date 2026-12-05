---
id: 1
date: 2026-12-05
tool: Claude Code (Claude desktop app, Code tab)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: planning
---
## Prompt summary

I attached the assignment slides ("Lesson 14 - Software Engineering - TSIS 01.pdf"), the
"TSIS #01 Submission Guide" PDF and the course template ZIP, and asked the agent to read them,
plan the whole assignment and do it correctly. The agent read all three files and, before writing
any code, asked me for the true personal facts it must not invent and listed the steps only I can
do (accounts, real manual test, checkpoints).

## Exact prompt

```
@"/Users/imangali_bazarbay/Downloads/Lesson 14 - Software Engineering - TSIS 01.pdf" @"/Users/imangali_bazarbay/Downloads/TSIS #01 Submission Guide 1.pdf" @"/Users/imangali_bazarbay/Downloads/tsis01-template 1.zip"
First, complete the assignment as described in "Lesson 14 - Software Engineering - TSIS 01.pdf," then format it according to the "TSIS #01 Submission Guide.pdf" for submission and grading.

Read the instructions in the file "TSIS #01 Submission Guide.pdf 1" carefully.//Рекомендации по ИИ
Full AI use allowed

You may use AI tools, but you are still responsible for the accuracy and originality of your submission.//сделай все то что просить в заданий и глубоко изучи корректно все сделай чтобы у меня не было проблем
```

## Complete response

(The agent first read both PDFs and listed the template files with tools, then answered in Russian.)

```
Я изучил оба PDF и шаблон. Задание большое: сайт на 3 языках + полная документация (требования, UML, тесты, AI-обмены, отчёт PDF, презентация PPTX) + деплой на InfinityFree + GitHub-репозиторий с тегом v1.0. Дедлайн завтра, 6 декабря 23:59.

Всё техническое я сделаю сам. Но правила курса требуют правдивую информацию и реальные тесты/чекпоинты (за выдуманное — провал). Поэтому мне нужны от вас данные, которые я не могу придумать.

1. Для сайта и submission.json (пишите на любом языке, переведу на kk/ru/en):
- Student ID, ФИО (как в форме), группа: `Tue, 13 - 16` / `Tue, 16 - 19` / `Thu, 14 - 17`
- Специальность в КБТУ, курс, год поступления
- Школа, которую вы окончили (название, город, год)
- Предметы, которые вы уже прошли в КБТУ (5–10 штук)
- Хобби и интересы
- Достижения (олимпиады, сертификаты, конкурсы; если нет, так и напишите)
- Внеучебная деятельность (клубы, волонтёрство, спорт)
- Проекты (с GitHub-ссылками, если они публичные)
- Планы на будущее (учёба/карьера)
- Контакт для сайта: какой email или ссылку можно публиковать (GitHub, LinkedIn, Telegram). Телефон и адрес не публикуем.
- Фото: хотите своё фото на сайте? Если да, укажите путь к файлу.

2. Что сможете сделать только вы (я дам пошаговые инструкции):
- Создать публичный GitHub-репозиторий `tsis01-<StudentID>` и дать мне URL (`gh` не установлен, пушить буду через git, нужна ваша авторизация)
- Зарегистрироваться на InfinityFree и создать субдомен (пароли я не ввожу)
- Провести ручной тест с одним живым человеком (друг или одногруппник, 10 минут) и сказать мне, что он нашёл
- Чекпоинты с преподавателем: были ли они? Если не было, в документах честно напишем «не проводился»
- Отправить MS Form

3. Vibe-coding платформа: я предлагаю указать Claude Code (Anthropic, модель Claude Opus 5.5). Наш диалог и есть реальные AI-обмены, их я задокументирую. Подходит, или вы использовали Bolt.new / Lovable и т.п.?

Как только пришлёте данные из пункта 1, я соберу сайт и все документы в `Desktop/soft/tsis01-<StudentID>`.
```

## Output used

- The split between what the AI can do and what only I can do (accounts, real manual test with
  another person, teacher checkpoints, submitting the form).
- The list of personal facts to collect; I answered it in the next message (student ID, group,
  major, school, 10 subjects, hobbies, "no" for achievements and extracurriculars, the Student
  Marketplace project, plans, GitHub as contact, no photo).
- Choice of Claude Code as the vibe-coding tool, recorded in `submission.json`.

## Problems found

- The response did not warn that the repository name must match `tsis01-<StudentID>` exactly;
  when I sent my repository URL next (`tsis01--24B031668-`, with extra dashes), the agent flagged
  it and I renamed the repository.
- The agent asked for "Student ID, ФИО, группа" but the guide's group format (`Thu, 14 - 17`)
  differs from how I wrote it ("Thursday 14.00-17.00"); the agent converted it later.

## Changes made

- No code yet. Personal facts were collected and classified in `docs/02_content_privacy.md`;
  requirements written in `docs/01_requirements.md` before any code was generated.

## Verification sources

- Assignment slides pages 17–35 (eight tasks, required content) and Submission Guide pages 1–4
  (repository structure, file formats, website markers), re-read by me.
- My own facts (I am the source of truth for my education and plans).
