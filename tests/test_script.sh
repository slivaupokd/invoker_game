#!/bin/bash

set -e

cd "$(dirname "$0")/.."

echo "========== INVOKER GAME TESTS =========="

echo "Тест 1: импорт пакета"
python3 -c "import invoker_game"
echo "OK"
echo

echo "Тест 2: справка по командам"
python3 bin/invoker.py --help
echo "OK"
echo

echo "Тест 3: информация о заклинаниях"
python3 bin/invoker.py --info
echo "OK"
echo

echo "Тест 4: создание короткой тренировки"
python3 -c "
from invoker_game import Game

training = Game().create_training(10)

assert len(training) == 10
assert len(set(spell.name for spell in training)) == 10
"
echo "OK"
echo

echo "Тест 5: создание длинной тренировки"
python3 -c "
from invoker_game import Game

training = Game().create_training(27)

assert len(training) == 27
"
echo "OK"
echo

echo "Тест 6: проверка правильной комбинации"
python3 -c "
from invoker_game import Game

spell = Game.create_spells()[0]

assert Game.check_answer('QQQR', spell)
"
echo "OK"
echo

echo "Тест 7: проверка неправильной комбинации"
python3 -c "
from invoker_game import Game

spell = Game.create_spells()[0]

assert not Game.check_answer('WWWR', spell)
"
echo "OK"
echo

echo "Тест 8: проверка порядка сфер"
python3 -c "
from invoker_game import Game

spell = Game.create_spells()[1]

assert Game.check_answer('QQWR', spell)
assert Game.check_answer('QWQR', spell)
assert Game.check_answer('WQQR', spell)
"
echo "OK"
echo

echo "Тест 9: проверка комбинации без R"
python3 -c "
from invoker_game import Game

spell = Game.create_spells()[0]

assert not Game.check_answer('QQQ', spell)
"
echo "OK"
echo

echo "Тест 10: проверка статистики"
python3 -c "
from invoker_game import Game, Statistics

spell = Game.create_spells()[0]
statistics = Statistics()

statistics.add_result(spell, 2.0)
statistics.add_result(spell, 4.0)
statistics.add_error()
statistics.add_error()
statistics.set_total_time(6.0)

assert statistics.errors == 2
assert statistics.accuracy() == 50.0
assert statistics.average_time() == 3.0
assert statistics.total_time == 6.0
assert statistics.fastest_spell()['reaction_time'] == 2.0
"
echo "OK"
echo

echo "Тест 11: некорректное количество заклинаний"

if python3 bin/invoker.py --count 15; then
    echo "FAILED"
    exit 1
fi

echo "OK"
echo

echo "Тест 12: некорректный режим тренировки"

if python3 bin/invoker.py --mode random; then
    echo "FAILED"
    exit 1
fi

echo "OK"
echo

echo "========================================"
echo "Все 12 тестов успешно завершены!"
echo "========================================"