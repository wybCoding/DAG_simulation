#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:numberUtils.py
# author:武榆博
# datetime:2024/12/24 16:24
# software: PyCharm
"""
this is function  description 
"""


# import module your need
class NumberUtils:

    @staticmethod
    def is_integer(s: str) -> bool:
        """
        判断字符串是否是整数。

        :param s: 要判断的字符串
        :return: 如果是整数则返回 True，否则返回 False
        """
        if not isinstance(s, str):
            return False
        try:
            int(s)
            return True
        except ValueError:
            return False

    @staticmethod
    def is_float(s: str) -> bool:
        """
        判断字符串是否是浮点数。

        :param s: 要判断的字符串
        :return: 如果是浮点数则返回 True，否则返回 False
        """
        if not isinstance(s, str):
            return False
        try:
            float(s)
            return True
        except ValueError:
            return False

    @staticmethod
    def is_decimal(s: str) -> bool:
        """
        判断字符串是否是十进制数（可以是整数或浮点数，但不允许科学计数法）。
        注意：这个方法比 is_float 更严格，因为它不允许科学计数法表示的数字。

        :param s: 要判断的字符串
        :return: 如果是十进制数则返回 True，否则返回 False
        """
        if not isinstance(s, str):
            return False
        # 使用正则表达式来匹配十进制数
        import re
        pattern = r'^[-+]?\d*(\.\d+)?$'
        return bool(re.match(pattern, s))

    @staticmethod
    def is_number(s: str) -> bool:
        """
        判断字符串是否是数字（整数或浮点数）。

        :param s: 要判断的字符串
        :return: 如果是数字则返回 True（包括整数和浮点数），否则返回 False
        """
        return NumberUtils.is_integer(s) or NumberUtils.is_float(s)
