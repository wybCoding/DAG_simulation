#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:test4.py.py
# author:19928
# datetime:2024/12/24 21:03
# software: PyCharm
"""
测试4：验证“建立一步”功能是否正确
"""
# import module your need
from generate.treeManagement import TreeManagement
from generate.DAGtree import DAGTree
from generate.DAGtreeNode import DAGTreeNode
from read import file_translate_to_quaternionsls

if __name__ == '__main__':
    ls = file_translate_to_quaternionsls("test2.txt")
    DAGtree = DAGTree()
    generateTree = TreeManagement(DAGtree)
    for i in ls:
        generateTree.build_one_step(i)

        for i in DAGtree.treeNodes.values():
            print(i.id, i.op, i.number, i.relative_vars, end=" ")
            for j in i.children:
                print(j.id, end=",")
            print()
        print()
        print()







