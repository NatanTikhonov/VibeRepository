#!/bin/bash
# Считает A, T, G, C во всех .fasta файлах в текущей папке

# Заголовок печатаем готовой строкой: printf в bash на macOS считает
# русскую букву за 2 символа, и колонка «Файл» съезжает
echo "Файл            A       T       G       C"

for file in *.fasta; do
    # Пропускаем пустые файлы (размер 0 байт)
    if [ ! -s "$file" ]; then
        continue
    fi

    # Убираем строки-заголовки (начинаются с >) и склеиваем в одну строку
    SEQ=$(grep -v "^>" "$file" | tr -d '\n')

    A=$(echo "$SEQ" | grep -o "A" | wc -l)
    T=$(echo "$SEQ" | grep -o "T" | wc -l)
    G=$(echo "$SEQ" | grep -o "G" | wc -l)
    C=$(echo "$SEQ" | grep -o "C" | wc -l)

    # $((...)) убирает лишние пробелы, которые добавляет wc на macOS
    printf "%-15s %-7s %-7s %-7s %-7s\n" "$file" $((A)) $((T)) $((G)) $((C))
done
