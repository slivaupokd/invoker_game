#!/usr/bin/env python

import pygame
import time
import importlib.resources

from .game import Game
from .statistics import Statistics
from .constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE,
    BACKGROUND_COLOR, FPS,
    SPELL_IMAGE_SIZE, ORB_IMAGE_SIZE, ORB_IMAGES,
    TEXT_COLOR, TITLE_COLOR, SECONDARY_TEXT_COLOR,
    BUTTON_COLOR, BUTTON_HOVER_COLOR,
    TITLE_FONT_SIZE, TEXT_FONT_SIZE, FONT_NAME,
    MENU_IMAGE, MENU_IMAGE_SIZE,
    MENU_STATE, TRAINING_STATE, RESULTS_STATE,
    SHORT_TRAINING, LONG_TRAINING,
    QUAS, WEX, EXORT, INVOKE,
    RESULT_FONT_SIZE, DIVIDER_COLOR,
    SMALL_FONT_SIZE, TIMER_FONT_SIZE,
    ACTIVE_ORB_SIZE, EMPTY_ORB_COLOR, ORB_BORDER_COLOR
)


def load_image(folder, filename, size):
    """
    Загружает изображение из ресурсов пакета.

    :param folder: Название папки с изображением.

    :param filename: Название файла изображения.

    :param size: Размер изображения.

    :return: Изображение Pygame.
    """
    path = importlib.resources.files('invoker_game').joinpath(
        'assets', folder, filename
    )

    with path.open('rb') as file:
        image = pygame.image.load(file, filename).convert_alpha()

    return pygame.transform.smoothscale(image, size)


def create_round_image(image):
    """
    Создаёт круглое изображение сферы.

    :param image: Исходное изображение сферы.

    :return: Круглое изображение сферы.
    """
    image = pygame.transform.smoothscale(
        image,
        (ACTIVE_ORB_SIZE, ACTIVE_ORB_SIZE)
    )

    mask = pygame.Surface(
        (ACTIVE_ORB_SIZE, ACTIVE_ORB_SIZE),
        pygame.SRCALPHA
    )

    pygame.draw.circle(
        mask,
        (255, 255, 255, 255),
        (ACTIVE_ORB_SIZE // 2, ACTIVE_ORB_SIZE // 2),
        ACTIVE_ORB_SIZE // 2
    )

    image.blit(
        mask,
        (0, 0),
        special_flags=pygame.BLEND_RGBA_MULT
    )

    return image


def draw_text(screen, text, font, color, x, y):
    """
    Отображает текст в графическом окне.

    :param screen: Поверхность игрового окна.

    :param text: Отображаемый текст.

    :param font: Шрифт текста.

    :param color: Цвет текста.

    :param x: Координата центра текста по горизонтали.

    :param y: Координата центра текста по вертикали.
    """
    text_image = font.render(text, True, color)

    text_rect = text_image.get_rect(
        center=(x, y)
    )

    screen.blit(text_image, text_rect)


def draw_button(screen, button, text, font):
    """
    Отображает кнопку в графическом окне.

    :param screen: Поверхность игрового окна.

    :param button: Прямоугольная область кнопки.

    :param text: Надпись на кнопке.

    :param font: Шрифт надписи.
    """
    mouse_position = pygame.mouse.get_pos()

    if button.collidepoint(mouse_position):
        color = BUTTON_HOVER_COLOR
    else:
        color = BUTTON_COLOR

    pygame.draw.rect(screen, color, button)

    draw_text(
        screen, text, font, TEXT_COLOR,
        button.centerx, button.centery
    )


def draw_active_orbs(screen, answer, round_orb_images):
    """
    Отображает три активные сферы.

    :param screen: Поверхность игрового окна.

    :param answer: Текущая комбинация сфер.

    :param round_orb_images: Словарь круглых изображений сфер.
    """
    radius = ACTIVE_ORB_SIZE // 2

    x = WINDOW_WIDTH // 2 - 90
    y = 425

    for index in range(3):
        if index < len(answer):
            image = round_orb_images[answer[index]]

            screen.blit(
                image,
                (x - radius, y - radius)
            )

        else:
            pygame.draw.circle(
                screen,
                EMPTY_ORB_COLOR,
                (x, y),
                radius
            )

        pygame.draw.circle(
            screen,
            ORB_BORDER_COLOR,
            (x, y),
            radius,
            2
        )

        x += 90


def draw_menu(
        screen, menu_image, title_font,
        text_font, short_button, long_button
):
    """
    Отображает главное меню игры.

    :param screen: Поверхность игрового окна.

    :param menu_image: Изображение главного меню.

    :param title_font: Шрифт заголовка.

    :param text_font: Шрифт текста.

    :param short_button: Кнопка короткой тренировки.

    :param long_button: Кнопка длинной тренировки.
    """
    draw_text(
        screen, WINDOW_TITLE, title_font,
        TITLE_COLOR, WINDOW_WIDTH // 2, 70
    )

    screen.blit(menu_image, (480, 200))

    draw_text(
        screen, 'Выберите тренировку',
        text_font, TEXT_COLOR, 240, 240
    )

    draw_button(
        screen, short_button,
        f'{SHORT_TRAINING} заклинаний',
        text_font
    )

    draw_button(
        screen, long_button,
        f'{LONG_TRAINING} заклинаний',
        text_font
    )


def draw_training(
        screen, spell, spell_images, orb_images,
        round_orb_images, title_font, text_font,
        small_font, timer_font, elapsed_time,
        answer, completed_count, total_count
):
    """
    Отображает игровое поле тренировки.

    :param screen: Поверхность игрового окна.

    :param spell: Текущее заклинание.

    :param spell_images: Словарь изображений заклинаний.

    :param orb_images: Словарь изображений сфер.

    :param round_orb_images: Круглые изображения сфер.

    :param title_font: Шрифт заголовка.

    :param text_font: Шрифт текста.

    :param small_font: Шрифт второстепенного текста.

    :param timer_font: Шрифт таймера.

    :param elapsed_time: Время с начала тренировки.

    :param answer: Текущая комбинация сфер.

    :param completed_count: Количество выполненных заклинаний.

    :param total_count: Общее количество заклинаний.
    """
    draw_text(
        screen, WINDOW_TITLE, title_font,
        TITLE_COLOR, WINDOW_WIDTH // 2, 50
    )

    draw_text(
        screen, f'{elapsed_time:.2f}',
        timer_font, TEXT_COLOR,
        WINDOW_WIDTH // 2, 125
    )

    draw_text(
        screen, f'{completed_count} / {total_count}',
        small_font, TITLE_COLOR, 650, 140
    )

    spell_card = pygame.Rect(
        220, 190, 560, 184
    )

    pygame.draw.rect(
        screen,
        ORB_BORDER_COLOR,
        spell_card,
        width=1,
        border_radius=18
    )

    screen.blit(
        spell_images[spell.name],
        (245, 210)
    )

    draw_text(
        screen, spell.name, text_font,
        TEXT_COLOR, 575, 255
    )

    draw_text(
        screen,
        ''.join(spell.combination) + ' + ' + INVOKE,
        text_font, SECONDARY_TEXT_COLOR,
        575, 305
    )

    draw_active_orbs(
        screen,
        answer,
        round_orb_images
    )

    x = 336

    for key in ORB_IMAGES:
        screen.blit(
            orb_images[key],
            (x, 500)
        )

        draw_text(
            screen, key, text_font,
            TEXT_COLOR, x + 32, 585
        )

        x += 88

    draw_text(
        screen, 'ESC — главное меню',
        small_font, SECONDARY_TEXT_COLOR,
        WINDOW_WIDTH // 2, 665
    )


def draw_results(
        screen, statistics, completed_count,
        total_count, title_font, text_font,
        result_font, restart_button, menu_button
):
    """
    Отображает результаты завершённой тренировки.

    :param screen: Поверхность игрового окна.

    :param statistics: Объект со статистикой тренировки.

    :param completed_count: Количество выполненных заклинаний.

    :param total_count: Общее количество заклинаний.

    :param title_font: Шрифт заголовка.

    :param text_font: Шрифт текста.

    :param result_font: Шрифт числовых результатов.

    :param restart_button: Кнопка повторной тренировки.

    :param menu_button: Кнопка возвращения в меню.
    """
    draw_text(
        screen, 'Тренировка завершена',
        title_font, TITLE_COLOR,
        WINDOW_WIDTH // 2, 60
    )

    pygame.draw.line(
        screen, DIVIDER_COLOR,
        (60, 110), (940, 110)
    )

    draw_text(
        screen, 'Общее время',
        text_font, TEXT_COLOR, 280, 155
    )

    draw_text(
        screen, f'{statistics.total_time:.2f} сек.',
        result_font, TEXT_COLOR, 280, 200
    )

    draw_text(
        screen, 'Точность',
        text_font, TEXT_COLOR, 720, 155
    )

    draw_text(
        screen, f'{statistics.accuracy():.2f}%',
        result_font, TEXT_COLOR, 720, 200
    )

    draw_text(
        screen, 'Ошибки',
        text_font, TEXT_COLOR, 280, 265
    )

    draw_text(
        screen, str(statistics.errors),
        result_font, TEXT_COLOR, 280, 310
    )

    draw_text(
        screen, 'Выполнено',
        text_font, TEXT_COLOR, 720, 265
    )

    draw_text(
        screen, f'{completed_count} / {total_count}',
        result_font, TEXT_COLOR, 720, 310
    )

    pygame.draw.line(
        screen, DIVIDER_COLOR,
        (60, 365), (940, 365)
    )

    fastest = statistics.fastest_spell()

    if fastest:
        draw_text(
            screen, 'Самый быстрый спелл',
            text_font, TEXT_COLOR, 500, 405
        )

        draw_text(
            screen,
            f'{fastest["spell"].name} — '
            f'{fastest["reaction_time"]:.2f} сек.',
            result_font, TEXT_COLOR, 500, 450
        )

    draw_text(
        screen,
        f'Среднее время реакции: '
        f'{statistics.average_time():.2f} сек.',
        text_font, TEXT_COLOR, 500, 510
    )

    draw_button(
        screen, restart_button,
        'Повторить тренировку', text_font
    )

    draw_button(
        screen, menu_button,
        'Главное меню', text_font
    )


def main():
    """
    Запускает графический интерфейс игры.
    """
    pygame.init()

    screen = pygame.display.set_mode(
        (WINDOW_WIDTH, WINDOW_HEIGHT)
    )

    pygame.display.set_caption(WINDOW_TITLE)

    clock = pygame.time.Clock()

    game = Game()
    spells = Game.create_spells()

    spell_images = {}

    for spell in spells:
        spell_images[spell.name] = load_image(
            'spells',
            spell.image,
            SPELL_IMAGE_SIZE
        )

    orb_images = {}

    for key in ORB_IMAGES:
        orb_images[key] = load_image(
            'orbs',
            ORB_IMAGES[key],
            ORB_IMAGE_SIZE
        )

    round_orb_images = {}

    for key in (QUAS, WEX, EXORT):
        round_orb_images[key] = create_round_image(
            orb_images[key]
        )

    menu_image = load_image(
        'menu',
        MENU_IMAGE,
        MENU_IMAGE_SIZE
    )

    title_font = pygame.font.SysFont(
        FONT_NAME, TITLE_FONT_SIZE
    )

    text_font = pygame.font.SysFont(
        FONT_NAME, TEXT_FONT_SIZE
    )

    small_font = pygame.font.SysFont(
        FONT_NAME, SMALL_FONT_SIZE
    )

    timer_font = pygame.font.SysFont(
        FONT_NAME, TIMER_FONT_SIZE
    )

    result_font = pygame.font.SysFont(
        FONT_NAME, RESULT_FONT_SIZE
    )

    short_button = pygame.Rect(60, 300, 360, 60)
    long_button = pygame.Rect(60, 390, 360, 60)

    restart_button = pygame.Rect(60, 590, 420, 60)
    menu_button = pygame.Rect(520, 590, 420, 60)

    state = MENU_STATE

    training = []
    statistics = Statistics()

    count = 0
    completed_count = 0
    answer = ''

    training_start = 0
    spell_start = 0

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    state = MENU_STATE
                    continue

            start_training = False

            if state == MENU_STATE:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        if short_button.collidepoint(event.pos):
                            count = SHORT_TRAINING
                            start_training = True

                        elif long_button.collidepoint(event.pos):
                            count = LONG_TRAINING
                            start_training = True

            elif state == TRAINING_STATE:
                if event.type == pygame.KEYDOWN:
                    key = event.unicode.upper()

                    if key in (QUAS, WEX, EXORT):
                        answer = (answer + key)[-3:]

                    elif key == INVOKE:
                        spell = training[completed_count]

                        if game.check_answer(
                            answer + INVOKE,
                            spell
                        ):
                            current_time = time.perf_counter()

                            reaction_time = (
                                current_time - spell_start
                            )

                            statistics.add_result(
                                spell,
                                reaction_time
                            )

                            completed_count += 1
                            spell_start = current_time

                            if completed_count == len(training):
                                statistics.set_total_time(
                                    current_time - training_start
                                )

                                state = RESULTS_STATE

                        else:
                            statistics.add_error()

                        answer = ''

            elif state == RESULTS_STATE:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        if restart_button.collidepoint(event.pos):
                            start_training = True

                        elif menu_button.collidepoint(event.pos):
                            state = MENU_STATE

            if start_training:
                training = game.create_training(count)
                statistics = Statistics()

                completed_count = 0
                answer = ''

                training_start = time.perf_counter()
                spell_start = training_start

                state = TRAINING_STATE

        if not running:
            break

        screen.fill(BACKGROUND_COLOR)

        if state == MENU_STATE:
            draw_menu(
                screen, menu_image, title_font,
                text_font, short_button, long_button
            )

        elif state == TRAINING_STATE:
            spell = training[completed_count]

            elapsed_time = (
                time.perf_counter() - training_start
            )

            draw_training(
                screen, spell, spell_images,
                orb_images, round_orb_images,
                title_font, text_font,
                small_font, timer_font,
                elapsed_time, answer,
                completed_count, len(training)
            )

        elif state == RESULTS_STATE:
            draw_results(
                screen, statistics, completed_count,
                len(training), title_font, text_font,
                result_font, restart_button, menu_button
            )

        pygame.display.flip()

        clock.tick(FPS)

    pygame.quit()


if __name__ == '__main__':
    pass