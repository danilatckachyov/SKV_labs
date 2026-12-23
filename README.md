# Системы контроля версий

Ткачев Данила Дмитриевич, ПИН-б-о-24(2)

## Отчёты

1. [Отчёт № 01. Git и SSH](Отчёты/Отчёт_01.md)
2. [Отчёт № 02. Ветвление и конфликты](Отчёты/Отчёт_02.md)
3. [Отчёт № 03. Совместная разработка](Отчёты/Отчёт_03.md)
4. [Отчёт № 04. История коммитов](Отчёты/Отчёт_04.md)
5. [Отчёт № 05. Хуки и GitHub Actions](Отчёты/Отчёт_05.md)
6. [Отчёт № 06. Сборка и тесты](Отчёты/Отчёт_06.md)
7. [Отчёт № 07. Окружения и откат](Отчёты/Отчёт_07.md)
8. [Отчёт № 08. Подмодули, LFS и контейнер](Отчёты/Отчёт_08.md)
9. [Отчёт № 09. Стратегии ветвления](Отчёты/Отчёт_09.md)
10. [Отчёт № 10. Защита NumFile](Отчёты/Отчёт_10.md)

## Запуск NumFile

Python 3.10 или новее читает числа из файла UTF-8 либо из стандартного ввода.
Разделители — пробельные символы. Десятичный разделитель — точка.

~~~bash
python numfile.py numbers.txt
printf '2 5' | python numfile.py -
SHOW_BOUNDS=1 python numfile.py numbers.txt
python -m unittest -v
python integration.py numfile.py
~~~

Для чисел 10, −2 и 4 сумма равна 12, среднее равно 4.
При неверных данных процесс возвращает код 2. Для подключения проверок
в Git Bash выполните `bash install-hooks.sh`.

- [Рабочая версия](https://danilatckachyov.github.io/SKV_labs/production/)
- [Тестовая версия](https://danilatckachyov.github.io/SKV_labs/staging/)
- [Слайды для защиты](docs/defense.md)
- [Выбор стратегии](STRATEGIES.md)
- [Изменения](CHANGELOG.md)
- [Правила участия](CONTRIBUTING.md)
- [Условия использования](LICENSE)

![CI](https://github.com/danilatckachyov/SKV_labs/actions/workflows/ci.yml/badge.svg)
