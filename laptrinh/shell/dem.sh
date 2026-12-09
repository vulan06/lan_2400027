#!/bin/bash
read -p "Nhap tu can tim: " tu
file="$HOME/lan_2400027/Linux/baiso1/tonghop.csv"
dem=$(grep -ow "$tu" "$file" | wc -l)

if [ "$dem" -eq 0 ]; then
    echo "file tonghop.csv khong chua tu do"
else
    echo "Tu '$tu' xuat hien $dem lan"
fi
