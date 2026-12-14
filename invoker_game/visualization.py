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
        """
        Отображает информацию о текущем заклинании.

        :param spell: Текущее заклинание.

        :param completed_count: Количество выполненных заклинаний.

        :param total_count: Общее количество заклинаний.

        :param elapsed_time: Время с начала тренировки в секундах.
        """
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
        """
        Отображает итоговые результаты тренировки.

        :param statistics: Объект со статистикой тренировки.

        :param mode: Выбранный режим тренировки.
        """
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


    @staticmethod
    def show_spell_info(spells):
        """
        Отображает подробную информацию о заклинаниях.

        :param spells: Список объектов класса Spell.
        """
        print()
        print('================ ЗАКЛИНАНИЯ ================')

        for spell in spells:
            print()
            print(f'Заклинание: {spell.name}')
            print(
                'Комбинация:',
                ''.join(spell.combination),
                '+ R'
            )
            print(f'Описание: {spell.description}')
            print('--------------------------------------------')


if __name__ == '__main__':
    pass
