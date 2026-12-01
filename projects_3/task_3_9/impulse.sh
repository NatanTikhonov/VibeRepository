#!/bin/bash
# Запуск: ./impulse.sh ИМЯ_ГЕНА УРОВЕНЬ
# Например: ./impulse.sh TP53 150

if [ $# -lt 2 ]; then
    echo "Ошибка: недостаточно входящих данных."
    echo "Использование: ./impulse.sh ИМЯ_ГЕНА УРОВЕНЬ"
    exit 1
fi

GENE=$1
LEVEL=$2

echo "Экспрессия гена $GENE составляет $LEVEL единиц"
