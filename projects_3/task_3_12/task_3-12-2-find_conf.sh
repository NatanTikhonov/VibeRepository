#!/bin/bash
# -i: не различать большие и маленькие буквы (.conf и .CONF)
# Слэш в конце /etc/ нужен на macOS: там /etc — это ссылка на /private/etc
ls -l /etc/ | grep -i "\.conf"
