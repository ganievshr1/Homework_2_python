with open(
    "C:/Разработка IT продукта/python для програмирования/Чтение файлов 4 тема/Исходные файлы для ДЗ2/source.txt",
    "r",
    encoding="utf - 8",
) as files:
    z = [line for line in files.readlines()]
    with open(
        "C:/Разработка IT продукта/python для програмирования/Чтение файлов 4 тема/Исходные файлы для ДЗ2/destination.txt",
        "w",
        encoding="utf - 8",
    ) as files1:
        for i in z:
            files1.write(i)
