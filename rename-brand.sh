#!/usr/bin/env bash
# يغيّر اسم البراند في كل الملفات. الاستخدام: ./rename-brand.sh "الاسم الجديد"
set -euo pipefail
NEW="${1:?usage: ./rename-brand.sh \"الاسم الجديد\"}"
sed -i "s/نقاء/${NEW}/g" index.html
echo "تم تغيير الاسم إلى: ${NEW}"
