#!/usr/bin/env python

from setuptools import setup, find_packages

setup(
    name='invoker_game',
    version='0.0.1',
    packages=find_packages('.'),
    scripts=['bin/project.py'],
    url='https://github.com/slivaupokd/invoker_game',
    license='Apache-2.0',
    author='Anastasia Polyudova',
    author_email='foxnessnav@gmail.com',
    description='Invoker spell training game',
    include_package_data=True
)