#!/usr/bin/env python

import random

from .constants import SPELLS, SHORT_TRAINING, LONG_TRAINING, QUAS, WEX, EXORT, INVOKE
from .spell import Spell


class Game:
    """
    Класс тренировки заклинаний и ее проверки.
    """
    def __init__(self):
        """
        Создаёт объект игры со списком всех заклинаний.
        """
        self._spells = self.create_spells()


    @staticmethod
    def create_spells():
        """
        Создаёт список всех доступных заклинаний.

        :return: Список объектов класса Spell.
        """
        spells = []

        for spell_data in SPELLS:
            spell = Spell(
                spell_data['name'],
                spell_data['combination'],
                spell_data['description'],
                spell_data['image']
            )
            spells.append(spell)

        return spells


    def create_training(self, count):
        """
        Создаёт случайную последовательность заклинаний.

        :param count: Количество заклинаний в тренировке.

        :return: Список заклинаний для тренировки.
        """
        if count == SHORT_TRAINING:
            return random.sample(self._spells, SHORT_TRAINING)

        if count == LONG_TRAINING:
            training = []

            for _ in range(LONG_TRAINING):
                spell = random.choice(self._spells)
                training.append(spell)

            return training


    @staticmethod
    def check_answer(answer, spell):
        """
        Проверяет правильность введённой комбинации.

        :param answer: Комбинация, введенная пользователем.

        :param spell: Заклинание, которое необходимо вызвать.

        :return: True, если комбинация правильная.
        """
        answer = answer.upper().strip()

        if len(answer) != 4:
            return False

        if answer[-1] != INVOKE:
            return False

        combination = answer[:3]

        for symbol in combination:
            if symbol not in (QUAS, WEX, EXORT):
                return False

        return sorted(combination) == sorted(spell.combination)


if __name__ == '__main__':
    pass

