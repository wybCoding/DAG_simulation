#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:varTable.py
# author:19928
# datetime:2024/12/24 21:35
# software: PyCharm
"""
变量表
"""
from basicDataStructure.quaternion import Quaternion
from basicDataStructure.quaternions import Quaternions
from utils.numberUtils import NumberUtils


# import module your need

class VarTable():
    def __init__(self):
        self.table = {}

    def add_var_element(self, var_element: 'VarTableElement'):
        self.table[var_element.name] = var_element

    def add_var(self, quaternion: Quaternion):
        """将四元式中所有的符号进行总结"""
        # 针对类型分开处理:
        if quaternion.type == 3 and quaternion.op == "[]=":
            # TODO: 针对"[]="操作的另外处理逻辑
            pass
        elif quaternion.type == 3 and quaternion.op.startswith("j"): # 要求跳转对应符号为_j,其它符号不能为它
            self.table[quaternion.result] = VarTableElement(quaternion.result, False, True,True)
        else:
            # 各符号的判断和添加
            self._normal_add_to_var_table(quaternion.arg1, True, False)
            self._normal_add_to_var_table(quaternion.arg2, True, False)
            self._normal_add_to_var_table(quaternion.result, False, True)

    def _normal_add_to_var_table(self, argument, canIgnored: bool, defined_in_this_block):
        if not NumberUtils.is_number(argument):
            # 如果不是数字，则说明是变量名，现在看这个变量是否不在变量表中
            if argument not in self.table:
                self.table[argument] = VarTableElement(argument, canIgnored, defined_in_this_block)

    def analysis_quaternions(self, quaternions: 'Quaternions'):
        for q in quaternions.quaternions:
            self.add_var(q)


class VarTableElement():

    def __init__(self, name: str, can_ignored: bool, defined_in_this_block: bool, must_exist:bool = False):
        self.name = name
        self.can_ignored = can_ignored
        self.defined_in_this_block = defined_in_this_block  # 是否是在本逻辑块中定义的
        self.must_exist = must_exist
