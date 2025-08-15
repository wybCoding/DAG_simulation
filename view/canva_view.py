#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:canva_view.py
# author:武榆博
# datetime:2024/12/24 23:55
# software: PyCharm
"""
this is function  description 
"""
import random

# 绘制DAGTree的函数
import networkx as nx
import matplotlib.pyplot as plt

from generate.DAGtree import DAGTree
from generate.treeManagement import TreeManagement
from read import file_translate_to_quaternionsls


def draw_dagtree(dagtree, fig):
    G = nx.DiGraph()

    # 添加节点和边到图形
    for node_id, node in dagtree.treeNodes.items():
        G.add_node(node_id, op=node.op, number=node.number, relative_vars=node.relative_vars)
        for child in node.children:
            G.add_edge(node_id, child.id)

    # 计算每个节点的层级
    levels = {}

    def assign_levels(node):
        if node.id in levels:
            return levels[node.id]
        if not node.children:
            levels[node.id] = 0
        else:
            max_child_level = max(assign_levels(child) for child in node.children)
            levels[node.id] = max_child_level + 1
        return levels[node.id]

    # 计算所有节点的层级
    for node_id, node in dagtree.treeNodes.items():
        assign_levels(node)

    # 根据层级和ID对节点进行排序
    sorted_nodes = sorted(levels.items(), key=lambda x: (x[1], x[0]))

    max_level = sorted_nodes[-1][1]

    # 为每个层级分配位置
    pos = {}
    level_offsets = {}
    for idx, (node_id, level) in enumerate(sorted_nodes):
        if level not in level_offsets:
            level_offsets[level] = int(level * 1.5)   # TODO: 一种尝试避免重叠，原本是0和1
        pos[node_id] = (level_offsets[level], level)
        level_offsets[level] += max_level+1

    # 绘制标签
    labels = {node_id: str(node_id) for node_id in G.nodes()}
    for node_id, node in dagtree.treeNodes.items():
        label_lines = []    # label_lines = [str(node_id)] 尝试不显示node_id
        if node.number is not None:
            label_lines.append(str(node.number))
        if node.relative_vars:
            label_lines.append(",".join(node.relative_vars))    #  label_lines.append(str(node.relative_vars))
        if node.op:
            label_lines.append(str(node.op))
        labels[node_id] = "\n".join(label_lines)

    # 使用更深的颜色方案
    node_colors = ['#3366CC', '#DC3912', '#FF9900', '#109618', '#990099']
    edge_colors = ['#2B579A', '#AA0808', '#CC7A00', '#0C7512', '#660066']
    
    # 清除当前图形
    fig.clear()
    ax = fig.add_subplot(111)
    
    # 绘制节点
    nx.draw_networkx_nodes(G, pos, ax=ax, 
                          node_size=2200,  
                          node_color='#E6F3FF',
                          edgecolors='#2B7CE9',
                          linewidths=2)

    # 为每条边使用不同的深色
    for i, edge in enumerate(G.edges()):
        color = edge_colors[i % len(edge_colors)]
        nx.draw_networkx_edges(G, pos, ax=ax, 
                             edge_color=color,
                             arrows=True,
                             edgelist=[edge],
                             width=2.5,  # 加粗边线
                             arrowsize=25,
                             arrowstyle='-|>')  # 使用更清晰的箭头样式

    # 优化标签样式
    nx.draw_networkx_labels(G, pos, labels=labels, ax=ax,
                           font_color='#2B5173',
                           font_size=13,
                           font_weight='bold',
                           font_family='Arial')

    # 设置标题样式
    ax.set_title('DAG Visualization', 
                 fontsize=24,
                 fontweight='bold',
                 fontname="Arial",
                 pad=20)

    # 移除坐标轴和网格
    ax.set_axis_off()
    
    # 设置背景色
    ax.set_facecolor('#FFFFFF')
    fig.patch.set_facecolor('#FFFFFF')
    
    # 调整布局以避免重叠
    fig.tight_layout(pad=2.0)


if __name__ == "__main__":
    ls = file_translate_to_quaternionsls("..\\test\\test2.txt")
    DAGtree = DAGTree()
    generateTree = TreeManagement(DAGtree)
    for i in ls:
        generateTree.build_one_step(i)

    for i in DAGtree.treeNodes.values():
        print(i.id, i.op, i.number, i.relative_vars, end=" ")
        for j in i.children:
            print(j.id, end=",")
        print()
    # 示例使用
    dagtree = DAGtree
    # 这里你需要填充dagtree.treeNodes字典，创建DAGTreeNode实例，并设置它们之间的关系

    # 绘制DAGTree
    draw_dagtree(dagtree)
