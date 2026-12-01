#!/bin/bash
for i in {1..20}; do
    # Если число четное, пропускаем его
    if [ $((i % 2)) -eq 0 ]; then
        continue
    fi

    # На числе 15 останавливаем цикл
    if [ $i -eq 15 ]; then
        echo "Встретили 15, останавливаемся"
        break
    fi

    echo $i
done
