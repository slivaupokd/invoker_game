#!/usr/bin/env python


class Spell:
    """
    Класс с описанием заклинания Инвокера.
    """

    def __init__(self, name, combination, description, image):
        """
        Создаёт объект заклинания.

        :param name: Название заклинания.

        :param combination: Комбинация сфер для вызова заклинания.

        :param description: Описание действия заклинания.

        :param image: Название файла изображения заклинания.
        """
        self._name = name
        self._combination = combination
        self._description = description
        self._image = image

    @property
    def name(self):
        """
        Возвращает название заклинания.

        :return: Название заклинания.
        """
        return self._name

    @property
    def combination(self):
        """
        Возвращает комбинацию сфер заклинания.

        :return: Кортеж сфер для вызова заклинания.
        """
        return self._combination

    @property
    def description(self):
        """
        Возвращает описание заклинания.

        :return: Описание действия заклинания.
        """
        return self._description

    @property
    def image(self):
        """
        Возвращает название файла изображения.

        :return: Название файла изображения заклинания.
        """
        return self._image


if __name__ == '__main__':
    pass
