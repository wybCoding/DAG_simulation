#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:listUtils.py
# author:武榆博
# datetime:2024/12/24 20:49
# software: PyCharm
"""
this is function  description 
"""


# import module your need

def change_list_element(ls: list, source, target):
    for i in range(len(ls)):
        if ls[i] == source:
            ls[i] = target
            return True
    return False


def delete_list_according_to_sublist(ls: list, sub_ls: list):
    # 使用redo避免少删除
    redo = True
    while redo:
        redo = False
        for item in ls:
            if item in sub_ls:
                ls.remove(item)
                redo = True

    return ls


def delete_list_according_to_sublist_store_at_least_one(ls: list, sub_ls: list):
    if len(ls) <= 1:
        return ls
    # 使用redo避免少删除
    redo = True
    while redo:
        redo = False

        for item in ls:
            if item in sub_ls:
                ls.remove(item)
                if len(ls) <= 1:
                    break
                else:
                    redo = True
    return ls
