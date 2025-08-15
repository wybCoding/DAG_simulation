#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:error.py
# author:武榆博
# datetime:2024/12/23 22:59
# software: PyCharm
"""
this is function  description 
"""


# import module your need

# 单个四元式的错误

class error:
    def __init__(self, type_name: str):
        self.msg = type_name
        self.index = self.errors[type_name]

    errors = {
        "PARENTHESES_FORMAT_ERROR": -1,
        "INVALID_QUATERNION_EXPERSSION": -2,
        "NOT_DEFINED_QUATERNION_TYPE": -3,
        "JMP_OUT_OF_RANGE": -4,  # 四元式文件的JMP错误
        "LOGIC_ERROR_OF_BASIC_BLOCK": -5,  # 程序逻辑错误（基本块）
        "CALCULATE_ERROR": -6,  # 计算错误
        "MEMORY_ACCESS_ERROR": -7,  # 访存错误
        "LOGIC_ERROR": -8,  # 逻辑错误
        "NOT A BASICBLOCK": -9  # 不是基本块
    }
