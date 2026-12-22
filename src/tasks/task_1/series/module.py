#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math


class CosineSeries:
    def __init__(self, x: float, epsilon: float) -> None:
        if not math.isfinite(x):
            raise ValueError("x должен быть конечным числом")
        if not math.isfinite(epsilon) or epsilon <= 0:
            raise ValueError("epsilon должен быть положительным конечным числом")

        self.x = x
        self.epsilon = epsilon

    def calculate(self) -> float:
        total = 0.0
        term = 1.0
        n = 0

        while abs(term) >= self.epsilon:
            total += term
            n += 1
            term *= -(self.x * self.x) / ((2 * n - 1) * (2 * n))

        return total

    def control_value(self) -> float:
        return math.cos(self.x)