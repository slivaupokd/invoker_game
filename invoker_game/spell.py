#!/usr/bin/env python


class Spell:
    """
    Класс с описанием скилла Инвокера.
    """

    def __init__(self, name, combination):
        self._name = name
        self._combination = combination

    @property
    def name(self):
        return self._name

    @property
    def combination(self):
        return self._combination


if __name__ == '__main__':
    pass
