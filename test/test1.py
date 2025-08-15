#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:test1.py
# author:武榆博
# datetime:2024/12/23 20:03
# software: PyCharm
"""
this is function  description 
"""
# import module your need
from basicDataStructure.quaternion import Quaternion


def main():
    test_expression1 = "(+,1,2,a)"
    test_expression2 = "(=,a,_,c)"
    test_expression3 = "(-,b,_,e)"
    test_expression4 = "(jgz,a,b,20)"
    test_expression5 = "(j,_,b,20)"
    r1 = Quaternion.change_to_quaternion(test_expression1)
    r2 = Quaternion.change_to_quaternion(test_expression2)
    r3 = Quaternion.change_to_quaternion(test_expression3)
    r4 = Quaternion.change_to_quaternion(test_expression4)
    r5 = Quaternion.change_to_quaternion(test_expression5)
    print(r1.type)
    print(r2.type)
    print(r3.type)
    print(r4.type)
    print(r5)


if __name__ == '__main__':
    main()



