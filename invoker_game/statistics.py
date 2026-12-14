#!/usr/bin/env python


class Statistics:
    """
    Класс для хранения и анализа статистики тренировки.
    """

    def __init__(self):
        """
        Создаёт объект для хранения статистики тренировки.
        """
        self._results = []
        self._errors = 0
        self._total_time = 0

    @property
    def results(self):
        """
        Возвращает результаты тренировки.

        :return: Список результатов вызова заклинаний.
        """
        return self._results

    @property
    def errors(self):
        """
        Возвращает количество ошибок.

        :return: Количество неправильных комбинаций.
        """
        return self._errors

    @property
    def total_time(self):
        """
        Возвращает общее время тренировки.

        :return: Продолжительность тренировки в секундах.
        """
        return self._total_time

    def add_result(self, spell, reaction_time):
        """
        Добавляет результат вызова заклинания.

        :param spell: Вызванное заклинание.

        :param reaction_time: Время вызова заклинания в секундах.
        """
        result = {'spell': spell,
            'reaction_time': reaction_time}
        self._results.append(result)

    def add_error(self):
        """
        Увеличивает количество ошибок на единицу.
        """
        self._errors += 1

    def set_total_time(self, total_time):
        """
        Сохраняет общее время тренировки.

        :param total_time: Продолжительность тренировки в секундах.
        """
        self._total_time = total_time

    def accuracy(self):
        """
        Рассчитывает точность вызова заклинаний.

        :return: Процент правильных попыток.
        """
        correct_answers = len(self._results)
        total_answers = correct_answers + self._errors

        if total_answers == 0:
            return 0

        return correct_answers / total_answers * 100

    def average_time(self):
        """
        Рассчитывает среднее время вызова заклинаний.

        :return: Среднее время вызова заклинания в секундах.
        """
        if not self._results:
            return 0

        total_time = 0

        for result in self._results:
            total_time += result['reaction_time']

        return total_time / len(self._results)

    def fastest_spell(self):
        """
        Определяет заклинание с наименьшим временем вызова.

        :return: Результат самого быстрого вызова.
        """
        if not self._results:
            return None

        fastest = self._results[0]

        for result in self._results:
            if result['reaction_time'] < fastest['reaction_time']:
                fastest = result

        return fastest


if __name__ == '__main__':
    pass
