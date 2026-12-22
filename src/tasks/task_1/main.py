#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# С использованием многопоточности для заданного значения x найти сумму ряда S
# с точностью члена ряда по абсолютному значению ε = 10⁻⁷ и произвести сравнение
# полученной суммы с контрольным значением функции y для двух бесконечных рядов.
# Номера вариантов необходимо уточнить у преподавателя.
#
# Вариант 5:
# S = Σ(n=0..∞) (-1)ⁿx²ⁿ / (2n)! = 1 - x²/2! + x⁴/4! - ...
# x = 0,3; y = cos(x).

from concurrent.futures import ThreadPoolExecutor

from tasks.task_1.series.module import CosineSeries


def main() -> None:
    series = CosineSeries(x=0.3, epsilon=1e-7)

    with ThreadPoolExecutor(max_workers=2) as executor:
        series_future = executor.submit(series.calculate)
        control_future = executor.submit(series.control_value)

        series_sum = series_future.result()
        control_value = control_future.result()

    difference = abs(series_sum - control_value)

    print(f"x = {series.x}")
    print(f"Точность члена ряда = {series.epsilon}")
    print(f"Сумма ряда S = {series_sum:.12f}")
    print(f"Контрольное значение cos(x) = {control_value:.12f}")
    print(f"Абсолютная разница = {difference:.12f}")


if __name__ == "__main__":
    main()