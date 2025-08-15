#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:test2.py.py
# author:武榆博
# datetime:2024/12/24 0:15
# software: PyCharm
"""
this is function  description 
"""
# import module your need
from read import file_translate_to_quaternionsls


if __name__ == '__main__':
    ls = file_translate_to_quaternionsls("test2.txt")
    for i in ls:
        print(i.op, i.arg1, i.arg2, i.result)