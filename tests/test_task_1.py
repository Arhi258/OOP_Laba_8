#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math

import pytest

from tasks.task_1.main import main
from tasks.task_1.series.module import CosineSeries


def test_series_for_variant() -> None:
    series = CosineSeries(0.3, 1e-7)

    assert abs(series.calculate() - series.control_value()) < 1e-7


def test_series_at_zero() -> None:
    series = CosineSeries(0.0, 1e-7)

    assert series.calculate() == 1.0


def test_series_with_negative_x() -> None:
    positive = CosineSeries(0.3, 1e-7)
    negative = CosineSeries(-0.3, 1e-7)

    assert positive.calculate() == negative.calculate()


def test_control_value() -> None:
    series = CosineSeries(0.3, 1e-7)

    assert series.control_value() == math.cos(0.3)


@pytest.mark.parametrize("epsilon", [0.0, -1.0, math.inf, math.nan])
def test_invalid_epsilon(epsilon: float) -> None:
    with pytest.raises(ValueError):
        CosineSeries(0.3, epsilon)


@pytest.mark.parametrize("x", [math.inf, -math.inf, math.nan])
def test_invalid_x(x: float) -> None:
    with pytest.raises(ValueError):
        CosineSeries(x, 1e-7)


def test_main_output(capsys: pytest.CaptureFixture[str]) -> None:
    main()

    output = capsys.readouterr().out
    assert "Сумма ряда S" in output
    assert "Контрольное значение cos(x)" in output
    assert "Абсолютная разница" in output