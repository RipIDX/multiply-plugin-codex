# Mega Pack Studio · Русский

[English](en.md) · [Español](es.md) · [简体中文](zh-CN.md)

## Установка и первый запрос

Выполните в окружении с Codex CLI и откройте новую сессию.

```sh
codex plugin marketplace add RipIDX/multiply-plugin-codex
codex plugin add mega-pack-studio@mega-pack
codex plugin list
```

Если вы с телефона, отправьте эти команды Codex в чате проекта и попросите выполнить их в рабочем окружении. Установка действует в этом профиле Codex. Нужны доступ к файлам проекта и терминалу. Попробуйте «Сделай лендинг о курсах Blender». Для страницы достаточно веб-дизайна. Если попросить создать модель и разместить её на странице, модель потребуется первой.

## Свои плагины

Напишите «Подключи установленный csv-export для экспорта таблиц в CSV, кроме чтения и анализа». Для нового плагина приложите ZIP и напишите «Добавь и установи этот плагин для экспорта таблиц». В ZIP или папке должен быть один плагин с файлом `.codex-plugin/plugin.json`. Проверьте происхождение, команды, хуки и подключения перед установкой. Устанавливайте только доверенные пакеты.

Из корня клонированного репозитория можно проверить пример вручную. Нужен Python 3.9+.

```sh
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py add examples/csv-export --when "Сохранить таблицу в CSV" --exclude "Прочитать CSV"
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py install csv-export
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py list
```

Команда `add` копирует плагин в локальный каталог и записывает правило. Вместо папки можно указать путь к ZIP. Команда `install` устанавливает его в профиль Codex. Начните новую сессию. Для уже установленного плагина пропустите обе команды и используйте `link`. Повторный `link` заменяет правило.

```sh
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py link csv-export --when "Экспорт CSV" --exclude "Только анализ"
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py unlink csv-export
```

Последняя команда удаляет только правило. Оно влияет на выбор Mega Pack Studio. Самостоятельно установленный плагин может запускаться и по собственным правилам Codex. Команды работают в текущем проекте. Сохраняйте папку `.mega-pack/` на месте и исключите её из Git в других проектах. Без файлового доступа правило действует только в разговоре. При ошибке проверьте `codex plugin list`, текущий каталог и доступ к сервису.
