#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:DAGtree.py
# author:武榆博
# datetime:2024/12/24 12:20
# software: PyCharm
"""
this is function  description 
"""
from basicDataStructure.quaternion import Quaternion
from generate import DAGtreeNode
from utils import listUtils
from utils.numberUtils import NumberUtils
from typing import Union
from error import error


# import module your need

class DAGTree:
    NOT_CONTAIN = -1
    NOT_HAVE = -2

    def __init__(self):
        self.treeNodes = {}

    def add_node(self, node: DAGtreeNode):  # 添加结点到树中，但没有指定关系,应先创建node再创建add_node
        self.treeNodes[node.id] = node

    def remove_node(self, id: int):  # 从树中删除结点，同时删除关系，因此调用一次即可
        if id in self.treeNodes.keys():
            # 针对parent和children的处理
            for child in self.treeNodes[id].children:
                child.parent.remove(self.treeNodes[id])
            del self.treeNodes[id]

    @staticmethod
    def is_contains(arg: Union[float, str], DAGtree: 'DAGTree'):
        """用于判定这棵树中是否含有对应的常数或者标识符
            返回-1，表明不含有，否则返回对应的node的id
        """
        if isinstance(arg, str):
            if NumberUtils.is_number(arg):  # 是常数
                for i in DAGtree.treeNodes.values():  # 判断是否已经有这个常数了
                    if i.number is not None and float(i.number) == float(arg):
                        return i.id
            else:  # 变量
                for i in DAGtree.treeNodes.values():
                    if arg in i.relative_vars:  # 判断是否已经有这个变量了
                        return i.id
            return DAGtree.NOT_CONTAIN
        elif isinstance(arg, float):
            for i in DAGtree.treeNodes.values():  # 判断是否已经有这个常数了
                if i.number is not None and float(i.number) == float(arg):
                    return i.id
            return DAGtree.NOT_CONTAIN

    def analysis_is_constant_and_leaf(self, node: DAGtreeNode):
        is_constant = False
        is_leaf = False

        if len(node.children) == 0:
            is_leaf = True

        if node.number is not None:
            is_constant = True

        return is_constant and is_leaf

    def is_have_same_suffixes(self, quaternion: Quaternion, node1: DAGtreeNode,
                              node2: DAGtreeNode = None, result: DAGtreeNode = None):
        """检查树中是否具有相同后缀以及操作的结点,成功返回id，识别返回NOT_HAVE"""
        if quaternion.type == 1:
            comparison_list = [node1]

        elif quaternion.type == 2:
            comparison_list = [node1, node2]

        elif quaternion.type == 3:
            comparison_list = [node1, node2, result]

        else:
            return error("LOGIC_ERROR")

        # 进行内部匹配算法
        return self._inside_is_have_same_suffixes(comparison_list, quaternion)

    def _inside_is_have_same_suffixes(self, comparison_list: list, quaternion: Quaternion):
        for value in self.treeNodes.values():
            # 前缀判断
            if value.op == quaternion.op and value.children == comparison_list:
                return value.id  # 匹配成功
        return DAGTree.NOT_HAVE  # 匹配失败
