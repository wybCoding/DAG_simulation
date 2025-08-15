#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:quaternions.py
# author:武榆博
# datetime:2024/12/23 22:34
# software: PyCharm
"""
this is function  description 
"""
from basicDataStructure.basicBlock import BasicBlock
from error import error
from basicDataStructure.quaternion import Quaternion
# from basicDataStructure.basicBlock import BasicBlock


# import module your need

class Quaternions:

    def __init__(self, quaternions: list, startpoint: int = 0):  # 默认从0开始
        self.quaternions = quaternions
        # self.first_quaternion
        # self.last_quaternion
        self.startpoint = startpoint

    def _calculate_endpoint(self):
        return self.startpoint + len(self.quaternions) * Quaternion.quaternion_size

    def add_quaternion(self, quaternion: Quaternion):
        self.quaternions.append(quaternion)

    def get_basic_block(self) -> []:

        """
        获取基本块
        :return: 含有基本块列表

        一.基本块起始语句特点：
        1. 起始语句一定是起点
        2. 跳转指令的目标
        3. 条件跳转语句后的那个语句

        二.基本块终止语句特点：
        1. 终点语句一定是终点
        2. 跳转指令本身
        3. 所有入口语句前的那个语句 (使用上述方法后这一点自动满足)
        """
        start_quaternion = []
        end_quaternion = []

        # (1.1, 2.1)第一句四元式一定是起点， 最后一句四元式一定是终点
        start_quaternion.append(self.quaternions[0])
        end_quaternion.append(self.quaternions[-1])

        for i in range(Quaternion.quaternion_size):

            quaternion = self.quaternions[i]

            # 跳转指令的地址
            quaternion_addr = i + self.startpoint
            # 分析该条指令是否指定了起点/终点/非法

            # 是跳转指令
            if Quaternion.is_jump(quaternion):

                # 非法：跳转越界
                if quaternion.result < self.startpoint or quaternion.result > self._calculate_endpoint:
                    return error("JMP_OUT_OF_RANGE")
                else:
                    # (1.2)将跳转目标地址提供给起点列表
                    if quaternion.result not in start_quaternion:
                        start_quaternion.append(quaternion.result)
                    # (2.2)将跳转本身地址提供给终点列表
                    if quaternion_addr not in end_quaternion:
                        end_quaternion.append(quaternion_addr)

            # (1.3)是条件跳转指令（用于起点语句判断）
            if Quaternion.is_conditional_jump(quaternion):
                if not (quaternion_addr == self._calculate_endpoint):  # 不是最后一句
                    start_quaternion.append(quaternion_addr + Quaternion.quaternion_size)  # 将它后面一句视作起始地址
            # (2.3)不需要额外的逻辑，上述写法下所有入口语句前面那个语句都已经添加到终点列表中了

            if len(start_quaternion) != len(end_quaternion):
                return error("LOGIC_ERROR_OF_BASIC_BLOCK")

            basic_blocks = []

            sorted(start_quaternion)
            sorted(end_quaternion)
            for i in range(len(start_quaternion)):
                block = BasicBlock.generate_basic_block(self.startpoint, self.quaternions, start_quaternion[i],
                                                        end_quaternion[i])
                basic_blocks.append(block)

            return basic_blocks

        def is_a_block(self):
            for i in range(Quaternion.quaternion_size):
                quaternion = self.quaternions[i]
                if Quaternion.is_jump(quaternion) and not ((i + self.startpoint) == self._calculate_endpoint):
                    return False
            return True

    def to_string(self):
        string = ""
        for i in self.quaternions:
            op = i.op if i.op is not None else "_"
            arg1 = i.arg1 if i.arg1 is not None else "_"
            arg2 = i.arg2 if i.arg2 is not None else "_"
            result = i.result if i.result is not None else "_"
            string += f"({op},{arg1},{arg2},{result}) \n"
        return string

    @staticmethod
    def is_quaternion_vaild_block(quaternions:'Quaternions'):
        for index, quaternion in enumerate(quaternions.quaternions):
            # 先检查四元式本身是否正确：
            type = Quaternion.analyse_type(quaternion)
            if isinstance(type, error):
                return type
            # 再检查是否具有中间的跳转指令
            if   quaternion.op.startswith("j") and index != len(quaternions.quaternions)-1 :
                return False

        return True