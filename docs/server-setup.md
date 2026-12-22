# Сервер на Ubuntu

Практики 11–12 используют отдельную Ubuntu Server 24.04 ARM64. Управляющий
узел Ansible подключается по SSH. Снаружи приложение принимает HTTP через
Nginx, а Docker публикует порт 5000 только на loopback.

## 10. Ansible

Проект размещён в `ansible/`. Образ сервиса —
`ghcr.io/hasler777/devopskr3`. Базовый тег для ручного запуска —
`ec37328e2b5aa34e6cf61290442c985860ddd375`. В CI параметр `-e app_tag`
передаёт SHA текущей поставки. Nginx проксирует запросы на
`127.0.0.1:5000`. Конечная точка проверки — `/health`.


Плейбук `site.yml` выполняет роли `base`, `ssh`, `nginx` и `app` по очереди.
`base` добавляет официальный APT-репозиторий Docker. `ssh` создаёт
пользователя devops и устанавливает открытый ключ до отключения паролей.
UFW пропускает порты SSH и HTTP. `nginx` проверяет конфигурацию перед
перезагрузкой. `app` сначала загружает образ по SHA, затем изменяет
контейнер и ждёт ответа `/health`.

Установите зависимости на управляющем узле:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install ansible-core==2.19.11
.venv/bin/ansible-galaxy collection install -r ansible/requirements.yml
. .venv/bin/activate
```

Переменная `DEVOPS_VM_KEY` указывает на локальный ключ devops. Рядом должен
быть его открытый ключ с расширением `.pub`. Публичный ключ хоста заранее
сверяется с ключом, полученным через консоль доверенной ВМ, и сохраняется
в `known_hosts`.

Для подготовленной ВМ запустите команды из каталога `ansible/`. По
умолчанию runner находится внутри ВМ, поэтому inventory использует
`127.0.0.1:22`. Для установки с хоста переопределите `ansible_host` и
`ansible_port` в каждом вызове Ansible, если гипервизор пробросил другой порт.

```sh
ansible-playbook -i inventory/bootstrap.ini site.yml \
  -e "ansible_ssh_private_key_file=/path/to/bootstrap-key"
ansible vm -m ansible.builtin.ping
ansible-playbook site.yml
ansible-playbook verify.yml
```

В bootstrap для этого стенда применяется пользователь lima с настроенным
sudo. Путь к ключу bootstrap переопределяет только SSH-подключение.
Открытый ключ devops по-прежнему берётся из `DEVOPS_VM_KEY`.
В штатном запуске неизменный SHA не приводит к пересозданию контейнера.
`verify.yml` проверяет SSH, UFW, образ, привязку порта, ответы приложения напрямую и через Nginx
без изменения конфигурации.
