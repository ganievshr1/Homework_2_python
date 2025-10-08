def process_file(input_file, output_file):
    # Создаем множество для хранения уникальных строк
    unique_lines = set()

    try:
        # Открываем файл для чтения
        with open(
            "C:/Разработка IT продукта/python для програмирования/Чтение файлов 4 тема/Исходные файлы для ДЗ2/input.txt",
            "r",
            encoding="utf-8",
        ) as file:
            # Читаем все строки из файла
            for line in file:
                # Добавляем строку в множество (автоматически убирает дубликаты)
                unique_lines.add(line.strip())  #

        # Открываем файл для записи уникальных строк
        with open(output_file, "w", encoding="utf-8") as file:
            # Записываем уникальные строки в новый файл
            for line in unique_lines:
                file.write(line + "\n")  # Добавляем перенос строки

    except FileNotFoundError:
        print(f"Ошибка: файл {input_file} не найден")
    except Exception as e:
        print(f"Произошла ошибка: {str(e)}")


# Запуск программы
if __name__ == "__main__":
    process_file(
        "C:/Разработка IT продукта/python для програмирования/Чтение файлов 4 тема/Исходные файлы для ДЗ2/input.txt",
        "unique_output.txt",
    )
