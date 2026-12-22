<p align="center"><img src="plugins/mega-pack-studio/assets/mark.svg" width="88" alt="Mega Pack Studio"></p>

# Mega Pack Studio 3.0 Full

[Русский](plugins/mega-pack-studio/skills/goal-router/guides/ru.md) · [English](plugins/mega-pack-studio/skills/goal-router/guides/en.md) · [Español](plugins/mega-pack-studio/skills/goal-router/guides/es.md) · [简体中文](plugins/mega-pack-studio/skills/goal-router/guides/zh-CN.md)

В одном плагине 89 навыков. Маршрутизатор goal-router определяет цель и выбирает из 88 встроенных навыков. В пакет входят полная медиатека Stickman, пять настроек MCP и пять хуков. Можно добавить свои плагины и задать исключения обычными словами.

[**Скачать для импорта — 88,5 МБ**](https://raw.githubusercontent.com/RipIDX/multiply-plugin-codex/main/dist/mega-pack-studio-3.0.0-compact.zip) · [Full с медиатекой для локального использования](https://github.com/RipIDX/multiply-plugin-codex/archive/refs/tags/mega-pack-studio-3.0.0.zip) · [Пример своего плагина](examples/csv-export) · [Справочники](plugins/mega-pack-studio/skills/goal-router/references)

| Запрос | Что выбирает модель |
| --- | --- |
| Сделай лендинг для курса Blender | Веб-дизайн без запуска Blender |
| Вставь готовый chair.glb на сайт | Загрузка готового файла на страницу |
| Создай модель стула и покажи её на сайте | Моделирование, затем веб-дизайн |
| Перепиши подпись к видео о Figma | Редактирование текста |
| Сохрани таблицу как CSV | Подключённый пользователем csv-export, если он доступен |

## Что входит в версию 3.0

Для загрузчика с лимитом 512 МБ выбирайте Compact. После распаковки он занимает 121,4 МБ. В нём сохранены все 89 навыков, скрипты, пять настроек MCP и пять хуков. Из шести коллекций Stickman исключены тяжёлые аудио, видео и растровые изображения. Полная медиатека остаётся в Full и при установке из GitHub через CLI. Кнопка Code → Download ZIP скачивает весь репозиторий с несколькими манифестами.

- [Встроенные навыки](plugins/mega-pack-studio/skills/) включают Hyperframes, Superpowers, Ponytail, Humanizer, Impeccable, Design DNA, Hallmark, Anatomy, Graphify, MarkItDown, Stickman, Security Audit, четыре выбранных навыка Agentic Awesome Skills и навыки пяти интеграций.
- Все подключения объявлены в одном [файле MCP](plugins/mega-pack-studio/.mcp.json). Восстановлены наборы b-audio-library, b10, b6, b8, b5 и b4. Everything Claude Code отложен.
- [Хуки](plugins/mega-pack-studio/hooks.json) требуют доверия в Codex. Перед разрешением проверьте команды. Ponytail по умолчанию выключен для обычных сессий. Для ручного включения используйте `$mega-pack-studio:ponytail lite`. Хуки Impeccable проверяют правки интерфейсов.
- [Источники и версии](plugins/mega-pack-studio/sources.json) и [условия использования сторонних материалов](plugins/mega-pack-studio/licenses/). Для объединения пакетов адаптированы внутренние ссылки и запуск CLI Hyperframes.

## Установка

```sh
codex plugin marketplace add RipIDX/multiply-plugin-codex
codex plugin add mega-pack-studio@mega-pack
```

Начните новую сессию Codex. Если вы работаете с телефона, отправьте ссылку на репозиторий в чат с доступом к проекту и попросите установить плагин в его окружении. Для установки через команды нужен Codex CLI. В клиенте без доступа к окружению загрузка ZIP в чат сама по себе плагин не устанавливает.

### Подключения

После установки выполните `codex mcp list`. Включены Context7, Remotion, Figma, OpenBrowser и DCC-MCP для Blender. Если у вас остались отдельные подключения от версии 2.x, отключите дубликаты. Вход в сервисы выполняется отдельно. Для OpenBrowser нужен uvx, для DCC-MCP нужен работающий шлюз на http://127.0.0.1:9765/mcp. Сам Blender и приложения сторонних сервисов не поставляются. Выбор действий зависит от цели, а инициализацией серверов управляет клиент.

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
python3 build.py
python3 build.py --mode compact
python3 -m unittest discover -s tests -v
```

Исходники плагина лежат в `plugins/mega-pack-studio/`. После сборки архив в `dist/` включает один манифест, навыки, скрипт импорта и инструкции на четырёх языках. Файлы ваших плагинов в него не входят.

[Лицензия GPLv3](LICENSE)

Если ваш клиент запрещает хуки или MCP, команда `python3 build.py --mode skills` собирает архив без них. Оба варианта для импорта проверяются по размеру до и после распаковки.
