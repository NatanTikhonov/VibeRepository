#!/bin/bash
# Разделитель | вместо /, поэтому слэши в путях не нужно экранировать.
# -i.bak: менять файл на месте, старая версия сохранится в settings.php.bak
sed -i.bak 's|/var/lib/mysql/data|/mnt/ssd/mysql|' settings.php
