#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:virtualMemory.py
# author:武榆博
# datetime:2024/12/24 18:33
# software: PyCharm
"""
this is function  description 
"""
import random

# import module your need
from error import error


# 模拟的内存类
class VirtualMemory:
    def __init__(self, size=500, max_value=100):
        # 初始化一个列表来模拟内存空间，默认大小为500个单元
        self.memory = [random.randint(0, max_value) for _ in range(size)]
        self.size = size  # 内存空间的大小
        self.max_value = max_value

    def get(self, index:int):
        # 获取指定位置的内存单元的值
        # 检查索引是否在有效范围内
        if 0 <= index < self.size:
            return self.memory[index]
        else:
            return error("MEMORY_ACCESS_ERROR")

    # 可以选择性地添加一个set方法来设置内存单元的值
    def set(self, index, value):
        # 设置指定位置的内存单元的值
        # 检查索引是否在有效范围内，并且值是否为一个数字（这里简单检查是否为int或float）
        if 0 <= index < self.size and isinstance(value, (int, float)):
            self.memory[index] = value
        else:
            raise IndexError("Index out of range") or ValueError("Value must be a number")
