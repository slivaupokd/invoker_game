#!/usr/bin/env python

import argparse
import time

from .constants import SHORT_TRAINING, LONG_TRAINING, TIME_MODE, STATISTICS_MODE
from .game import Game
from .statistics import Statistics
from .visualization import Visualization
from .keyboard import read_answer


def main():
    """
    Обрабатывает аргументы командной строки, запускает тренировку и выводит ее результаты.
    """
    parser = argparse.ArgumentParser(description='Invoker spell training game')
    parser.add_argument('-c', '--count', type=int,
                        choices=(SHORT_TRAINING, LONG_TRAINING), default=SHORT_TRAINING,
                        help='Количество спеллов в тренировке')

    parser.add_argument('-m', '--mode', choices=(TIME_MODE, STATISTICS_MODE),
                        default=TIME_MODE, help='Режим тренировки')
    parser.add_argument('-i', '--info', action='store_true',
                        help='Информация о заклинаниях')
    parser.add_argument('-g', '--gui', action='store_true',
                        help='Запуск графического интерфейса')

    args = parser.parse_args()

    if args.info:
        Visualization.show_spell_info(Game.create_spells())
        return

    if args.gui:
        from . import gui

        gui.main()
        return

    game = Game()
    statistics = Statistics()

    training = game.create_training(args.count)

    training_start = time.time()
    completed_count = 0

    for spell in training:
        spell_start = time.time()

        while True:
            elapsed_time = time.time() - training_start

            Visualization.show_spell(
                spell,
                completed_count,
                args.count,
                elapsed_time
            )

            print('Кастуй! ', end='', flush=True)
            answer = read_answer()

            if game.check_answer(answer, spell):
                reaction_time = (
                    time.time()
                    - spell_start
                )

                statistics.add_result(
                    spell,
                    reaction_time
                )

                completed_count += 1
                break

            statistics.add_error()

    total_time = time.time() - training_start

    statistics.set_total_time(total_time)

    Visualization.show_results(statistics, args.mode)


if __name__ == '__main__':
    pass
