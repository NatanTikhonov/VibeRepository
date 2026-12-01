#!/bin/bash
# -F, : поля разделены запятой
echo "Товары:"
awk -F, '{print $2}' data.csv

echo "Дороже 20:"
awk -F, '$3 > 20 {print $2, $3}' data.csv

echo "Общая стоимость:"
awk -F, '{sum += $3} END {print sum}' data.csv
