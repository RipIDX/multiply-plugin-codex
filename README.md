<p align="center"><img src="plugins/mega-pack-studio/assets/mark.svg" width="88" alt="Mega Pack Studio"></p>

# Mega Pack Studio 2.2

[Русский](plugins/mega-pack-studio/skills/goal-router/guides/ru.md) · [English](plugins/mega-pack-studio/skills/goal-router/guides/en.md) · [Español](plugins/mega-pack-studio/skills/goal-router/guides/es.md) · [简体中文](plugins/mega-pack-studio/skills/goal-router/guides/zh-CN.md)

Один навык Codex подбирает подходящий способ работы по смыслу задачи. В комплекте 88 кратких сценариев для дизайна, видео, 3D, разработки и работы с текстом. Можно добавить свои плагины и задать исключения обычными словами.

[**Скачать ZIP плагина**](https://github.com/RipIDX/multiply-plugin-codex/raw/refs/heads/main/dist/mega-pack-studio-2.2.0.zip) · [Пример своего плагина](examples/csv-export) · [Справочники](plugins/mega-pack-studio/skills/goal-router/references)

| Запрос | Что выбирает модель |
| --- | --- |
| Сделай лендинг для курса Blender | Веб-дизайн без запуска Blender |
| Вставь готовый chair.glb на сайт | Загрузка готового файла на страницу |
| Создай модель стула и покажи её на сайте | Моделирование, затем веб-дизайн |
| Перепиши подпись к видео о Figma | Редактирование текста |
| Сохрани таблицу как CSV | Подключённый пользователем csv-export, если он доступен |

## Установка

```sh
codex plugin marketplace add RipIDX/multiply-plugin-codex
codex plugin add mega-pack-studio@mega-pack
```

Начните новую сессию Codex. Если вы работаете с телефона, отправьте ссылку на репозиторий в чат с доступом к проекту и попросите установить плагин в его окружении. Для установки через команды нужен Codex CLI. В клиенте без доступа к окружению загрузка ZIP в чат сама по себе плагин не устанавливает.

## Проверка совместимости

Напишите в чате «Проверь совместимость плагинов и навыков». Можно приложить ZIP плагина. [Файл проверки](plugins/mega-pack-studio/skills/goal-router/scripts/compatibility.py) входит в комплект. Запуск из корня репозитория через `plugins.py`:

```sh
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py check
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py check examples/csv-export
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py check examples/csv-export/skills/export-csv/SKILL.md
```

Команда сравнивает основной пакет, плагины из `.mega-pack/plugins/` текущего проекта и, если указан, новый файл или папку. Имена из `link` без локальных файлов и другие плагины профиля в проверку не входят.

- Ошибка останавливает импорт и установку. Примеры — отсутствующий файл, некорректный JSON, пустое описание навыка, повтор имени внутри одного плагина или совпадающие имена MCP-серверов.
- Предупреждение не блокирует установку. Проверьте одноимённые навыки разных плагинов и пересечение событий хуков.
- Если установлен PyYAML, он разбирает заголовки навыков. Без него доступны базовые проверки. Статический анализ не проверяет работу внешних сервисов, зависимости команд или безопасность кода.

## Как добавить свой плагин

После установки Mega Pack Studio отправьте в чат один из запросов.

> Используй установленный csv-export для сохранения таблиц в CSV. Не применяй его для чтения и анализа.

> Добавь и установи мой плагин из приложенного ZIP. Используй его для создания счетов. Пропускай запросы на проверку уже готового счёта.

> Покажи мои правила. Удали правило csv-export, сохрани сам плагин.

Правила хранятся в `.mega-pack/routes.json` в папке проекта. Импорт папок и ZIP требует Python 3.9+. Выбирайте доверенные плагины и проверяйте их перед установкой. [Подробная инструкция](plugins/mega-pack-studio/skills/goal-router/guides/ru.md).

Выбор делает модель текущей сессии. Пакет не предоставляет доступ к сторонним аккаунтам, Blender или MCP-серверам. Сервисы могут требовать отдельных подключений. Размещение на GitHub не означает публикацию в каталоге OpenAI.

## Проверка и сборка

```sh
python3 -m unittest discover -s tests -v
python3 build.py
```

Исходники плагина лежат в `plugins/mega-pack-studio/`. Архив в `dist/` включает манифест, значок, навык, скрипт импорта и инструкции на четырёх языках. Файлы ваших плагинов в него не входят.

[Лицензия GPLv3](LICENSE)
