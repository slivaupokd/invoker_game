#!/usr/bin/env python

import platform

if platform.system() == 'Windows':
    import msvcrt
else:
    import tty
    import termios


def read_key():
    """
    Считывает одну клавишу без нажатия Enter.
    """
    if platform.system() == 'Windows':
        return msvcrt.getwch().upper()

    with open('/dev/tty', 'r') as terminal:
        old_settings = termios.tcgetattr(terminal)

        try:
            tty.setcbreak(terminal.fileno())
            return terminal.read(1).upper()
        finally:
            termios.tcsetattr(
                terminal,
                termios.TCSADRAIN,
                old_settings
            )


def read_answer():
    """
    Считывает комбинацию сфер до нажатия R.
    """
    answer = ''

    while True:
        key = read_key()

        if key in ('Q', 'W', 'E'):
            answer = (answer + key)[-3:]
            print(key, end='', flush=True)

        elif key == 'R':
            print(key)
            return answer + key


if __name__ == '__main__':
    pass
