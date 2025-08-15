#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:DAGtreeNode.py
# author:武榆博
# datetime:2024/12/24 0:24
# software: PyCharm
"""
this is function  description 
"""
# import module your need
from utils.numberUtils import NumberUtils
from typing import Union





class DAGTreeNode(object):
    queue = 0

    def __init__(self, relative_vars: list = None, op: str = None, number=None,
                 childrenls: list = None):
        if relative_vars is None:
            self.relative_vars = []
        else:
            self.relative_vars = relative_vars
        self.id = DAGTreeNode._generate_id()
        self.op = op
        self.number = number
        if childrenls is None:
            self.children = []
        else:
            self.children = childrenls
        self.parent = []
        self.level = self._calculate_level()

    def _calculate_level(self):
        if self.children == []:
            return 0
        else:
            return max([i.level for i in self.children]) + 1


    @staticmethod
    def _generate_id():
        DAGTreeNode.queue += 1
        if DAGTreeNode.queue > 200: # 限定最大结点数量
            DAGTreeNode.queue = 0
        return DAGTreeNode.queue

    def add_tree(self, DAGtreeNode: 'DAGTreeNode'):
        self.children.append(DAGtreeNode)

    def add_parent(self, DAGtreeNode: 'DAGTreeNode'):
        self.parent.append(DAGtreeNode)

    def remove_tree(self, DAGtreeNode: 'DAGTreeNode'):
        if DAGtreeNode in self.children:
            self.children.remove(DAGtreeNode)

    @staticmethod
    def calculate_level(DAGtreeNode: 'DAGTreeNode'):
        """计算节点的层级"""
        if not DAGtreeNode.children:
            return 0

        return (max([i.calculate_level(DAGtreeNode) for i in DAGtreeNode.children])) + 1

    @staticmethod
    def generate_node(arg: Union[str, float] = None, childrenls:list = None, result = None, is_singal_jump:bool = False, op:str = None) -> 'DAGTreeNode':
        """产生结点的工厂方法"""
        if is_singal_jump:
            temp_node =  DAGTreeNode(relative_vars = [result], childrenls=childrenls, op=op)

        elif arg is None:
            temp_node =  DAGTreeNode(childrenls=childrenls, op = op)
        elif isinstance(arg, str):
            # 返回的布尔值用于判定是常数还是变量
            if NumberUtils.is_number(arg):  # 是常数
                temp_node = DAGTreeNode(relative_vars=[], number=float(arg), childrenls=childrenls, op = op)
            else:  # 变量
                temp_node = DAGTreeNode(relative_vars=[arg], childrenls=childrenls, op = op)
        elif isinstance(arg, float):
            temp_node = DAGTreeNode(relative_vars=[], number=float(arg), childrenls=childrenls, op = op)


        # 父亲的指定：
        if childrenls is not None:
            for i in childrenls:
                i.add_parent(temp_node)

        return temp_node

    def get_present(self):
        # 找到结点的代表，用于最终生成结果四元式
        if self.number is not None:
            return self.number
        else:
            if self.relative_vars[0].endswith("_$"):
                return self.relative_vars[0][:-2]
            return self.relative_vars[0]




