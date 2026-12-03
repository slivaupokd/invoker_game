#!/usr/bin/env python

import argparse
import time

from invoker_game import Game, Statistics, Visualization
from invoker_game.constants import SHORT_TRAINING, LONG_TRAINING, TIME_MODE,STATISTICS_MODE


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Invoker spell training game')
    parser.add_argument('-c', '--count', type=int,
                        choices=(SHORT_TRAINING, LONG_TRAINING), default=SHORT_TRAINING,
                        help='Количество спеллов в тренировке')

    parser.add_argument('-m','--mode', choices=(TIME_MODE, STATISTICS_MODE),
                        default=TIME_MODE, help='Режим тренировки')

    args = parser.parse_args()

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

            answer = input(
                'Кастуй! '
            )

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