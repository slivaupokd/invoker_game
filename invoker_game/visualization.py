#!/usr/bin/env python

from .constants import STATISTICS_MODE


class Visualization:
    """
    Класс для отображения информации о тренировке.
    """

    @staticmethod
    def show_spell(
        spell,
        completed_count,
        total_count,
        elapsed_time
    ):
        print()
        print('==============================================')
        print()
        print(f'Заклинание: {spell.name}')
        print(
            'Комбинация:',
            ''.join(spell.combination),
            '+ R'
        )
        print()
        print(f'Время: {elapsed_time:.2f} сек.')
        print(
            f'Прогресс: '
            f'{completed_count}/{total_count}'
        )
        print()

    @staticmethod
    def show_results(statistics, mode):
        print()
        print('================ РЕЗУЛЬТАТЫ =================')
        print()
        print(
            f'Общее время: '
            f'{statistics.total_time:.2f} сек.'
        )
        print(
            f'Точность: '
            f'{statistics.accuracy():.2f}%'
        )
        print(
            f'Ошибок: '
            f'{statistics.errors}'
        )

        fastest = statistics.fastest_spell()

        if fastest:
            print(
                f'Самый быстрый спелл: '
                f'{fastest["spell"].name} — '
                f'{fastest["reaction_time"]:.2f} сек.'
            )

        if mode == STATISTICS_MODE:
            print(
                f'Среднее время реакции: '
                f'{statistics.average_time():.2f} сек.'
            )


if __name__ == '__main__':
    pass
