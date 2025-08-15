#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:view.py.py
# author:武榆博
# datetime:2024/12/24 23:39
# software: PyCharm
"""
this is function  description 
"""
# import module your need
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, font

# from tkinter import filedialog, messagebox, scrolledtext, Checkbutton, Frame
from PIL import Image, ImageTk, ImageDraw
from matplotlib.backends._backend_tk import NavigationToolbar2Tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib as mpl
import tkinter.ttk as ttk

from basicDataStructure.quaternions import Quaternions
from basicDataStructure.varTable import VarTable
from view.canva_view import draw_dagtree
from error import error
from generate.DAGtree import DAGTree
from generate.treeManagement import TreeManagement
from read import file_translate_to_quaternionsls
from read import TYPE_STRING


def draw_dag_tree_on_canvas(canvas, dagtree: DAGTree):
    # 获取与canvas关联的Figure对象
    fig = canvas.figure

    # 清除当前Axes上的内容
    for ax in fig.axes:
        ax.clear()

    # 调用函数绘制
    draw_dagtree(dagtree, fig)

    # 异步更新
    canvas.draw_idle()


class DAGOptimizerApp:
    MAX_LENGTH = 1000

    def __init__(self, root):
        # 设置matplotlib的使用方式
        mpl.use('TkAgg')
        
        self.root = root
        self.root.title("DAG Optimizer")
        self.root.geometry("1100x680")  # 再次减小窗口高度
        self.root.configure(bg='#F5F6F7')
        
        # 自定义样式
        style = ttk.Style()
        style.theme_use('clam')
        
        # 更新Frame样式 - 使用扁平化设计
        style.configure('Clean.TFrame', 
                       background='#F5F6F7', 
                       borderwidth=0)
        
        # 现代化按钮样式
        style.configure('Custom.TButton',
                       font=('Segoe UI', 10),
                       padding=5,
                       background='#0078D4',
                       foreground='white')
        
        style.map('Custom.TButton',
                  background=[('active', '#106EBE')],
                  foreground=[('active', 'white')])
        
        # 创建主容器 - 使用权重分配空间
        main_container = ttk.Frame(self.root, style='Clean.TFrame')
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 左侧面板 (25%)
        left_panel = ttk.Frame(main_container, style='Clean.TFrame')
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(0,5))
        left_panel.configure(width=250)
        
        # 中间面板 (45%)
        middle_panel = ttk.Frame(main_container, style='Clean.TFrame')
        middle_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # 右侧面板 (30%)
        right_panel = ttk.Frame(main_container, style='Clean.TFrame')
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(5,0))
        right_panel.configure(width=300)
        
        # 文本框样式
        text_style = {
            'bg': '#FFFFFF',
            'fg': '#323130',
            'font': ('Segoe UI', 11),
            'relief': 'flat',
            'padx': 8,
            'pady': 8,
            'borderwidth': 1,
            'highlightthickness': 1,
            'highlightbackground': '#E1E1E1'
        }
        
        # 左侧输入区域
        input_label = ttk.Label(left_panel, 
                               text="Input Quaternions",
                               font=('Segoe UI', 11, 'bold'),
                               background='#F5F6F7')
        input_label.pack(pady=(0, 5), anchor='w')
        
        self.text_area = scrolledtext.ScrolledText(
            left_panel,
            wrap=tk.WORD,
            width=28,
            height=28,  # 减小高度以确保Load File按钮可见
            state=tk.DISABLED,
            **text_style
        )
        self.text_area.pack(fill=tk.BOTH, expand=True, pady=(0, 5))
        
        # 添加导入按钮
        button_frame = ttk.Frame(left_panel, style='Clean.TFrame')
        button_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=(5, 0))

        self.load_button = ttk.Button(button_frame, 
                                     text="Load File",
                                     style='Custom.TButton',
                                     command=self.load_file)
        self.load_button.pack(fill=tk.X)
        
        # 中间控制区域
        control_frame = ttk.Frame(middle_panel, style='Clean.TFrame')
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        button_style = {'width': 8, 'style': 'Custom.TButton'}  # 增加按钮宽度
        
        # 控制按钮布局
        nav_buttons = [
            ("First", self.show_first),
            ("Prev", self.show_prev),
            ("Next", self.show_next),
            ("Last", self.show_last)
        ]
        
        # 导航按钮
        for btn in nav_buttons:
            ttk.Button(control_frame, 
                       text=btn[0],
                       command=btn[1],
                       **button_style).pack(side=tk.LEFT, padx=2)
        
        # Generate按钮单独设置宽度
        self.generate_button = ttk.Button(control_frame,
                                        text="Generate",
                                        command=self.generate_final,
                                        width=10)  # 为Generate按钮设置更大的宽度
        self.generate_button.pack(side=tk.LEFT, padx=2)
        
        # 图形显示区域
        fig = Figure(figsize=(6, 5))
        self.canvas = FigureCanvasTkAgg(fig, master=middle_panel)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # 简化版工具栏
        toolbar = NavigationToolbar2Tk(self.canvas, middle_panel, pack_toolbar=False)
        toolbar.update()
        toolbar.set_message("")
        self.canvas.mpl_connect('motion_notify_event', lambda event: toolbar.set_message(""))
        toolbar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # 右侧结果区域
        result_label = ttk.Label(right_panel, 
                                text="Optimization Result",
                                font=('Segoe UI', 11, 'bold'),
                                background='#F5F6F7')
        result_label.pack(pady=(0, 5), anchor='w')
        
        self.result_text = tk.Text(
            right_panel,
            width=35,
            height=12,  # 减小高度
            **text_style
        )
        self.result_text.pack(fill=tk.BOTH, expand=True, pady=(0, 5))
        
        # 变量选择区域 - 只保留框架，标签移到update_checkboxes中
        self.checkbox_frame = ttk.Frame(right_panel, style='Clean.TFrame')
        self.checkbox_frame.pack(fill=tk.BOTH, expand=True)
        
        self.current_DAGtree = DAGTree()
        self.checkbox_vars = {}
        
        # 按钮样式
        style.configure('TButton', font=('Arial', 12), borderwidth='2')
        style.map('TButton', background=[('active', '!disabled', 'darkgrey')])

        # 配置复选框样式
        style.configure('TCheckbutton', font=('Arial', 12))

        # 配置文本区域样式
        style.configure('ScrolledText', background='white', foreground='black', borderwidth='1', relief='sunken')

        # 配置结果文本样式
        style.configure('TText', background='white', foreground='black', borderwidth='1', relief='sunken')

        # 配置框架样式
        style.configure('TFrame', background='white', borderwidth='1', relief='sunken')

        # 初始化状态
        self.current_step = 0
        self.state = {}  # 用于存储变量名动态生成复选框

    def load_file(self):
        """加载文件逻辑"""
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if file_path:
            with open(file_path, 'r') as file:
                content = file.read()
                # 检查是否是基本块
                quaternionsls = file_translate_to_quaternionsls(content, type=TYPE_STRING)
                if isinstance(quaternionsls, error):
                    messagebox.showerror("Error", f"File content error,{quaternionsls.msg}.")
                    return
                quaternions = Quaternions(quaternionsls)
                isvalid = Quaternions.is_quaternion_vaild_block(quaternions)
                if not isvalid:
                    messagebox.showerror("Error", f"{file_path} 不是基本块.")
                    return

                # 配置打开和闭合辑
                self.text_area.config(state=tk.NORMAL)
                self.text_area.delete(1.0, tk.END)
                self.text_area.insert(tk.END, content)
                self.text_area.config(state=tk.DISABLED)

        # # 检查是否是基本块
        # is_quaternion_vaild_block


        # 加载后应该清空当前的state以及step
        self.clean()

    def generate_final(self):
        """完善树，并生成最终结果"""
        ls = self._get_quaternionls(self.current_step)
        if ls == -1:
            return

        # 获取相应复选框状态
        varTable = VarTable()
        # 根据新的状态建立新的符号表
        for (cannot_ignored, var_element) in self.checkbox_vars.values():
            if not var_element.must_exist: # 判断是否必须存在，应用是所谓的跳转指令
                var_element.can_ignored = not cannot_ignored.get()
            else:
                var_element.can_ignored = False
            varTable.add_var_element(var_element)

        # 进行树的优化
        generateTree = TreeManagement(self.current_DAGtree)
        generateTree.reformat_with_ignored_variable(varTable)

        # 重绘
        draw_dag_tree_on_canvas(self.canvas, self.current_DAGtree)

        # 输出元式
        quaternions = generateTree.generate_quaternion_with_DAGtree(varTable)
        if isinstance(quaternions, error):
            messagebox.showerror("Error", quaternions.msg)

        # 先启用
        self.result_text.config(state=tk.NORMAL)

        self.result_text.delete('1.0', tk.END)
        self.result_text.insert(tk.END, quaternions.to_string())

        # 后禁用
        self.result_text.config(state=tk.DISABLED)

        # 禁用generate按钮直到树更新
        self.generate_button.config(state=tk.DISABLED)


    def clean(self):
        self.state = {}
        self.current_step = 0
        self.checkbox_vars.clear() # 清空复选框状态
        # 清除之前的复选框（如果有的话）
        for widget in self.checkbox_frame.winfo_children():
            widget.destroy()
        self.result_text.delete('1.0', tk.END)

    # 更新选项框
    def update_checkboxes(self, quaternions:'Quaternions'):
        # 恢复generate按钮
        self.generate_button.config(state=tk.NORMAL)
        
        # 清除之前的复选框
        for widget in self.checkbox_frame.winfo_children():
            widget.destroy()
        
        # 清除上一次的复选框状态
        self.checkbox_vars.clear()

        # 获取当前的变量
        varTable = VarTable()
        varTable.analysis_quaternions(quaternions)

        # 创建标题标签
        title_label = ttk.Label(self.checkbox_frame, 
                               text="Variable Selection",
                               font=('Segoe UI', 11, 'bold'),
                               background='#F5F6F7')
        title_label.pack(side=tk.TOP, pady=(0, 5))
        
        # 创建一个框架来容纳两列复选框
        checkbox_container = ttk.Frame(self.checkbox_frame, style='Clean.TFrame')
        checkbox_container.pack(fill=tk.BOTH, expand=True)
        
        # 创建左右两列框架
        left_column = ttk.Frame(checkbox_container, style='Clean.TFrame')
        right_column = ttk.Frame(checkbox_container, style='Clean.TFrame')
        left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        right_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        # 获取所有变量并排序
        all_vars = list(varTable.table.values())
        mid_point = (len(all_vars) + 1) // 2  # 确保均匀分配
        
        # 复选框样式
        checkbox_style = {
            'font': ('Segoe UI', 10),
            'bg': '#F5F6F7',
            'activebackground': '#F5F6F7',
            'pady': 2
        }
        
        # 创建左列复选框
        for element_var in all_vars[:mid_point]:
            bool_var = tk.BooleanVar(value=not element_var.can_ignored)
            self.checkbox_vars[element_var.name] = (bool_var, element_var)
            
            chk = tk.Checkbutton(left_column, 
                                text=element_var.name,
                                variable=bool_var,
                                **checkbox_style)
            chk.pack(side=tk.TOP, anchor=tk.W)
        
        # 创建右列复选框
        for element_var in all_vars[mid_point:]:
            bool_var = tk.BooleanVar(value=not element_var.can_ignored)
            self.checkbox_vars[element_var.name] = (bool_var, element_var)
            
            chk = tk.Checkbutton(right_column, 
                                text=element_var.name,
                                variable=bool_var,
                                **checkbox_style)
            chk.pack(side=tk.TOP, anchor=tk.W)

    def show_first(self):
        # 实现显示第一步的逻辑
        # ...
        self.update_display(1)

    def show_prev(self):
        # 实现显示上一步的逻辑
        # ...
        self.update_display(self.current_step - 1)

    def show_next(self):
        # 实现显示下一步的逻辑
        # ...
        self.update_display(self.current_step + 1)

    def show_last(self, ):
        # 实现显示最后一步的逻辑
        # ...
        self.update_display(self.MAX_LENGTH)

    def update_display(self, step):
        # 添加简单的过渡动画
        self.canvas.get_tk_widget().update()
        
        # 原有的更新逻辑
        ls, step = self._get_quaternionls(step)
        if ls == -1:
            return
        
        # 正常情况(开始绘制)
        DAGtree = DAGTree()
        generateTree = TreeManagement(DAGtree)
        
        # 如果有缓存直接读取
        if step in self.state:
            generateTree.DAGtree = self.state[step]
        # 否则，进行构建，只进行step步
        else:
            temp = 0
            for i in ls:
                if temp == step:
                    break
                res = generateTree.build_one_step(i)
                if isinstance(res, error):
                    messagebox.showerror("Error", res.msg)
                    return
                temp += 1
        
        # 绘制当前树
        draw_dag_tree_on_canvas(self.canvas, DAGtree)
        
        # 保存此次树
        self.current_DAGtree = DAGtree
        
        # 更新当前位置
        self.current_step = step
        
        # 更新变量列表
        self.update_checkboxes(Quaternions(ls[0:step]))

    def _get_quaternionls(self, step):
        """辅助方法，简化函数大小"""
        # step错误处理
        if step < 1:
            return -1
        # 获取到文本内容
        text_content = self.text_area.get("1.0", tk.END)
        # 使用函数转换为列表
        ls = file_translate_to_quaternionsls(text_content, type=TYPE_STRING)

        # 错误处理
        if isinstance(ls, error):
            messagebox.showwarning("Warning", "file is incorrect")
            return -1

        # 最大情况（传入最大长度，代表所有语句）
        if step == self.MAX_LENGTH:
            step = len(ls)

        return ls, step



if __name__ == "__main__":
    root = tk.Tk()
    app = DAGOptimizerApp(root)
    root.mainloop()
