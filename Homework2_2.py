with open(
    "C:/Разработка IT продукта/python для програмирования/Чтение файлов 4 тема/Исходные файлы для ДЗ2/prices.txt",
    "r",
    encoding="utf - 8",
) as files:
    z = [line.strip().split("\t") for line in files.readlines()]
    a = 0
    for i in z:
        a += int(i[2]) * int(i[1])

    print(a)
