# Инструменты DevOps · Практики 9–12

Единый репозиторий по контрольной работе № 3. Практика № 9 проверяет
исходники и публикует [операционный справочник](https://hasler777.github.io/Devopskr3/).
Практики № 10–12 дополняют проект контейнерным CI, серверными ролями
Ansible и автоматическим деплоем.

## Документация

```sh
python -m pip install -r requirements-dev.txt
mkdocs serve
mkdocs build --strict
```

Исходники находятся в `docs/`. GitHub Pages публикует артефакт из
`site/`, который создаёт MkDocs при сборке.

## Сервис и образ

```sh
python -m pip install -r requirements-app-dev.txt
python -m pytest -q
docker build -t devopskr3:local .
docker run --rm -p 127.0.0.1:5000:5000 devopskr3:local
```

`GET /health` возвращает `{"status":"ok"}`. Корневой маршрут возвращает
имя, версию и состояние службы.

CI выполняет lint → test → image. Публикация в
[GHCR](https://github.com/Hasler777/Devopskr3/pkgs/container/devopskr3)
выполняется из `main` с полным SHA и тегом `latest`. Образ конвейера
собирается для Linux ARM64, архитектуры учебной ВМ.

## Автоматический деплой

На учебной ВМ установлен изолированный runner GitHub Actions с меткой
`devops-vm`. Запускайте его с добавленным в PATH виртуальным окружением
Ansible и установленными коллекциями из `ansible/requirements.yml`.
Пользователь runner хранит выделенный ключ и проверенный ключ хоста
в своём каталоге `.ssh`.

Задание `deploy` начинается только после успешной публикации образа из
`main`. Очередь пропускает по одному деплою. Устаревший запуск сверяет
SHA с вершиной `main` и пропускает изменение ВМ. При актуальном SHA
Ansible получает `app_tag` через `-e`, затем workflow проверяет
`/health` и выводит текущую версию через Nginx.

Откат выполняется командой `git revert` в отдельной ветке. Слияние PR
запускает новый деплой с новым SHA и прежним содержимым приложения.
