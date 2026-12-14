#!/usr/bin/env python


SHORT_TRAINING = 10
LONG_TRAINING = 27

TIME_MODE = 'time'
STATISTICS_MODE = 'statistics'

QUAS = 'Q'
WEX = 'W'
EXORT = 'E'
INVOKE = 'R'

SPELLS = (
    {
        'name': 'Cold Snap',
        'combination': ('Q', 'Q', 'Q'),
        'description': 'Враг получит урон и будет ненадолго заморожен. Последующий урон, полученный в этом состоянии, вновь заморозит врага и нанесёт ему дополнительный урон.',
        'image': 'cold_snap.png'
    },
    {
        'name': 'Ghost Walk',
        'combination': ('Q', 'Q', 'W'),
        'description': 'Герой комбинирует стихии льда и молнии, становясь невидимым и ускоряя себе восстановление здоровья и маны.',
        'image': 'ghost_walk.png'
    },
    {
        'name': 'Ice Wall',
        'combination': ('Q', 'Q', 'E'),
        'description': 'Создаёт ледяную стену, которая замедляет противников и наносит им периодический урон.',
        'image': 'ice_wall.png'
    },
    {
        'name': 'E.M.P.',
        'combination': ('W', 'W', 'W'),
        'description': 'Создаёт концентрированный сгусток энергии, который спустя 2,9 сек. взрывается, выжигая ману у всех врагов в области действия, нанося им урон, пропорциональный выжженной мане.',
        'image': 'emp.png'
    },
    {
        'name': 'Tornado',
        'combination': ('Q', 'W', 'W'),
        'description': 'Выпускает стремительный торнадо, который поднимает в воздух врагов на своём пути, а затем обрушивает их на землю.',
        'image': 'tornado.png'
    },
    {
        'name': 'Alacrity',
        'combination': ('W', 'W', 'E'),
        'description': 'Вызывает у союзника прилив сил, увеличивая его скорость атаки в зависимости от уровня Wex и повышая урон от атак в зависимости от уровня Exort.',
        'image': 'alacrity.png'
    },
    {
        'name': 'Deafening Blast',
        'combination': ('Q', 'W', 'E'),
        'description': 'Выпускает мощную звуковую волну, наносящую всем задетым врагам урон, основанный на уровне Exort. Исключительная мощь волны отталкивает противников и накладывает на них бессилие.',
        'image': 'deafening_blast.png'
    },
    {
        'name': 'Sun Strike',
        'combination': ('E', 'E', 'E'),
        'description': 'Посылает катастрофический луч ожесточённой энергии солнца в заданную точку, который сжигает всех стоящих под ним врагов, как только достигнет земли.',
        'image': 'sun_strike.png'
    },
    {
        'name': 'Forge Spirit',
        'combination': ('Q', 'E', 'E'),
        'description': 'Призывает духа-элементаля, живое воплощение сил льда и огня. Атаки духа снижают броню вражеских героев.',
        'image': 'forge_spirit.png'
    },
    {
        'name': 'Chaos Meteor',
        'combination': ('W', 'E', 'E'),
        'description': 'Герой низвергает с небес пылающий метеорит, который после падения катится вперёд на расстояние, зависящее от уровня Wex.',
        'image': 'chaos_meteor.png'
    }
)

WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700
WINDOW_TITLE = 'Invoker Game'
BACKGROUND_COLOR = (25, 28, 35)
FPS = 60

SPELL_IMAGE_SIZE = (144, 144)
ORB_IMAGE_SIZE = (64, 64)
ORB_IMAGES = {
    QUAS: 'quas.png',
    WEX: 'wex.png',
    EXORT: 'exort.png',
    INVOKE: 'invoke.png'
}
SMALL_FONT_SIZE = 16
TIMER_FONT_SIZE = 48

SECONDARY_TEXT_COLOR = (140, 145, 155)

ACTIVE_ORB_SIZE = 70
EMPTY_ORB_COLOR = (35, 40, 50)
ORB_BORDER_COLOR = (110, 90, 55)

TEXT_COLOR = (235, 235, 235)
TITLE_COLOR = (229, 205, 161)

BUTTON_COLOR = (45, 50, 60)
BUTTON_HOVER_COLOR = (65, 70, 80)

TITLE_FONT_SIZE = 48
TEXT_FONT_SIZE = 26

MENU_IMAGE = 'invoker.jpg'
MENU_IMAGE_SIZE = (480, 270)

MENU_STATE = 'menu'
TRAINING_STATE = 'training'
RESULTS_STATE = 'results'

FONT_NAME = 'dejavuserif,georgia,liberationserif,timesnewroman'
RESULT_FONT_SIZE = 36
DIVIDER_COLOR = (60, 65, 75)


if __name__ == '__main__':
    pass
