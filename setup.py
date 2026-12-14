#!/usr/bin/env python

from setuptools import setup, find_packages

setup(
    name='invoker_game',
    version='0.0.2',
    packages=find_packages('.'),
    scripts=['bin/invoker.py'],
    url='https://github.com/slivaupokd/invoker_game',
    license='Apache-2.0',
    author='Anastasia Polyudova',
    author_email='foxnessnav@gmail.com',
    description='Invoker spell training game',
    include_package_data=True,
    package_data={
        'invoker_game': [
            'assets/spells/*.png',
            'assets/orbs/*.png',
            'assets/menu/*.jpg'
        ]
    },
    install_requires=['pygame-ce']
)