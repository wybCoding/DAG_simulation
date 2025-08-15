#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:read.py
# author:武榆博
# datetime:2024/12/23 19:51
# software: PyCharm
"""
this is function  description 
"""
import os
from error import error
# import module your need

from basicDataStructure.quaternion import Quaternion

TYPE_FILE = 1
TYPE_STRING = 2


def file_translate_to_quaternionsls(filename, type=TYPE_FILE):
    """
        attention:
                文件正确时，返回四元式组；
                文件错误时，返回错误号，错误号定义在了四元式模块中
    """
    if type == TYPE_STRING:
        lines = filename.split('\n')

        quaternion_list = []

        for line in lines:
            if line == '':
                continue

            quaternion = Quaternion.change_to_quaternion(line)
            if isinstance(quaternion, error):  # 出错
                return quaternion
            else:
                quaternion_list.append(quaternion)

        return quaternion_list

    elif type == TYPE_FILE:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()

            quaternion_list = []

            for line in lines:

                quaternion = Quaternion.change_to_quaternion(line)
                if isinstance(quaternion, error):  # 出错
                    return quaternion
                else:
                    quaternion_list.append(quaternion)

            return quaternion_list
