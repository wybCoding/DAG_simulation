#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:calculate.py
# author:武榆博
# datetime:2024/12/24 18:06
# software: PyCharm
"""
this is function  description 
"""
from basicDataStructure.quaternion import Quaternion
from utils.numberUtils import NumberUtils
from error import error
from basicDataStructure.virtualMemory import VirtualMemory


# import module your need
class Calculate:
    virtual_memory = VirtualMemory()

    # 常量的计算操作函数！因此传入的参数中arg1，arg2要保证是数字!
    @classmethod
    def calculate(cls, quaternion: Quaternion, num1: float, num2: float = None) -> error | float:
        """
        常量的计算操作函数
        返回error代表出错，返回float代表成功
        :param quaternion:
        :return: error|float
        """
        # if not isconstant_operation(quaternion):
        #     return error("CALCULATE_ERROR")
        # 1型计算
        if quaternion.type == 1:
            if quaternion.op == "+":
                return float(num1)
            elif quaternion.op == "-":
                return -float(num1)
            else:
                return error("CALCULATE_ERROR")

        elif quaternion.type == 2:
            if quaternion.op == "+":
                return float(num1) + float(num2)
            elif quaternion.op == "-":
                return -float(num1) - float(num2)
            elif quaternion.op == "*":
                return float(num1) * float(num2)
            elif quaternion.op == "/":
                if float(num2) == "0":
                    return error("CALCULATE_ERROR")
                return float(num1) / float(num2)
            elif quaternion.op == "=[]":
                res = cls.virtual_memory.get( int(num1) )
                if res == error("MEMORY_ACCESS_ERROR"):
                    return error("MEMORY_ACCESS_ERROR")
            else:
                return error("CALCULATE_ERROR")

        elif quaternion.type == 3 and quaternion.op.startswith("j"):
            # 3型计算中的jump计算，返回类型为布尔型
            if quaternion.op == "je":
                return float(num1) == float(num2)
            elif quaternion.op == "jne":
                return float(num1) != float(num2)
            elif quaternion.op == "jg":
                return float(num1) > float(num2)
            elif quaternion.op == "jge":
                return float(num1) >= float(num2)
            elif quaternion.op == "jl":
                return float(num1) < float(num2)
            elif quaternion.op == "jle":
                return float(num1) <= float(num2)
            else:
                return error("CALCULATE_ERROR")




