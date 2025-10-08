import re

with open(
    "C:/Разработка IT продукта/python для програмирования/Чтение файлов 4 тема/Исходные файлы для ДЗ2/text_file.txt",
    "r",
    encoding="utf - 8",
) as files:
    z = [line.strip() for line in files.readlines()]
    l = []
    for i in z:
        clean_text = re.sub(r"[^\w\s]", "", i)
        l.append(clean_text)

    z = [i.split() for i in l]
    p = 0
    for i in z:
        for j in i:
            if j != "-":
                p += 1
    print(p)
