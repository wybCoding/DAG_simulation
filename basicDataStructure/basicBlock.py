#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:basicBlock.py
# author:武榆博
# datetime:2024/12/23 22:41
# software: PyCharm
"""
this is function  description 
"""



# import module your need

# 基本块
class BasicBlock:

    def __init__(self, start_point: int, end_point: int, quaternions: list):
        self.start_point = start_point
        self.end_point = end_point
        self.quaternions = quaternions

    @staticmethod
    def generate_basic_block(start_point: int,
                             all_quaternions: list, target_start_point: int, target_end_point: int) ->'BasicBlock':
        """ 产生基本块的工厂方法"""
        quaternions = all_quaternions[target_start_point - start_point : target_end_point - start_point]
        return BasicBlock(target_start_point, target_end_point, quaternions)



