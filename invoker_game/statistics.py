#!/usr/bin/env python


class Statistics:
    """
    Класс для хранения и анализа статистики тренировки.
    """

    def __init__(self):
        self._results = []
        self._errors = 0
        self._total_time = 0

    @property
    def results(self):
        return self._results

    @property
    def errors(self):
        return self._errors

    @property
    def total_time(self):
        return self._total_time

    def add_result(self, spell, reaction_time):
        result = {'spell': spell,
            'reaction_time': reaction_time}
        self._results.append(result)

    def add_error(self):
        self._errors += 1

    def set_total_time(self, total_time):
        self._total_time = total_time

    def accuracy(self):
        correct_answers = len(self._results)
        total_answers = correct_answers + self._errors

        if total_answers == 0:
            return 0

        return correct_answers / total_answers * 100

    def average_time(self):
        if not self._results:
            return 0

        total_time = 0

        for result in self._results:
            total_time += result['reaction_time']

        return total_time / len(self._results)

    def fastest_spell(self):
        if not self._results:
            return None

        fastest = self._results[0]

        for result in self._results:
            if result['reaction_time'] < fastest['reaction_time']:
                fastest = result

        return fastest


if __name__ == '__main__':
    pass
