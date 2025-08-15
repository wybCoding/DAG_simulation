#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:quaternion.py
# author:武榆博
# datetime:2024/12/23 19:53
# software: PyCharm
"""
this is function  description 
"""
from typing import Union

# import module your need
from error import error


class Quaternion:
    # 假定一个四元式占据 1 个 字节大小 ，startpoint 是 起始地址
    quaternion_size = 1

    def __init__(self, op:str, arg1:str, arg2:str, result:str, type:int):
        self.op = op
        self.arg1 = arg1
        self.arg2 = arg2
        self.result = result
        self.type = type

    @staticmethod
    def change_to_quaternion(expression: str):
        # 去除字符串两端的空格
        expression = expression.strip()

        # 检查是否以括号开头和结尾
        if not (expression.startswith('(') and expression.endswith(')')):
            return error("PARENTHESES_FORMAT_ERROR")

        # 去除括号
        expression = expression[1:-1]

        parts = expression.strip().split(',')
        if len(parts) != 4:
            return error("INVALID_QUATERNION_EXPERSSION")

        op = parts[0].strip()
        arg1 = parts[1].strip()
        arg2 = parts[2].strip()
        result = parts[3].strip()

        temp = Quaternion(op, arg1, arg2, result, 0)

        # 分析四元式类型
        quaternion_type = Quaternion.analyse_type(temp)

        if isinstance(quaternion_type,error):
            return error("NOT_DEFINED_QUATERNION_TYPE")

        return Quaternion(op, arg1, arg2, result, quaternion_type)

    @staticmethod
    def analyse_type(quaternion: 'Quaternion'):
        if quaternion.op == '_' or quaternion.op == None or quaternion.op == '':
            return error("NOT_DEFINED_QUATERNION_TYPE")
        elif quaternion.op == '=' and quaternion.arg1 != '_' and quaternion.arg2 == '_' and quaternion.result != '_':
            quaternion.type = 0  # 0型四元式 A = B
        elif quaternion.op != '=' and quaternion.arg1 != '_' and quaternion.arg2 == '_' and quaternion.result != '_':
            quaternion.type = 1  # 1型四元式 A = op B
        elif (quaternion.op != '[]=' and not quaternion.op.startswith(
                "j")) and quaternion.arg1 != '_' and quaternion.arg2 != '_' and quaternion.result != '_':
            quaternion.type = 2  # 2型四元式 A = B op C 或 A = B[C]
        elif quaternion.op == '[]=':
            quaternion.type = 3  # 3型四元式 A[B] = C
        elif quaternion.op.startswith("j"):
            if quaternion.op == "j" and quaternion.arg1 == '_' and quaternion.arg2 == '_' and quaternion.result != '_':
                quaternion.type = 3  # 3型四元式 无条件jump
            elif quaternion.op != "j" and quaternion.arg1 != '_' and quaternion.arg2 != '_' and quaternion.result != '_':
                quaternion.type = 3  # 3型四元式  有条件jump
            else:
                return error("NOT_DEFINED_QUATERNION_TYPE")
        else:
            return error("NOT_DEFINED_QUATERNION_TYPE")

        return quaternion.type

    @staticmethod
    def is_jump(quaternion: 'Quaternion'):
        return True if quaternion.op.startswith("j") else False

    @staticmethod
    def is_conditional_jump(quaternion: 'Quaternion'):
        return True if ( quaternion.op.startswith("j") and quaternion.op != "j" ) else False

    @staticmethod
    def generate_quaternion(op, arg1:str, arg2:str, result = None) -> Union['Quaternion', error]:
            quaternion_type = Quaternion.analyse_type(Quaternion(op, arg1, arg2, result, 0))
            if isinstance(quaternion_type, error):
                return quaternion_type

            return Quaternion(op, arg1, arg2, result, quaternion_type)
