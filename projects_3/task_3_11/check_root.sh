#!/bin/bash

check_root() {
    # У суперпользователя (root) ID равен 0
    if [ "$EUID" -ne 0 ]; then
        echo "Внимание: скрипт нужно запускать от имени суперпользователя (sudo)."
        exit 1
    fi
}

check_root
echo "Проверка пройдена: скрипт запущен от root."
