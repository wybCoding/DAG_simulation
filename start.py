#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:start.py.py
# author:19928
# datetime:2024/12/23 19:54
# software: PyCharm
"""
this is function  description 
"""
# import module your need
import tkinter as tk

from view.view import DAGOptimizerApp

if __name__ == "__main__":
    root = tk.Tk()
    app = DAGOptimizerApp(root)
    root.mainloop()
