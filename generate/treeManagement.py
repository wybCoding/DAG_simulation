#!/usr/bin/env python
# -*- coding:utf-8 -*-

# file:generateTree.py
# author:武榆博
# datetime:2024/12/24 0:42
# software: PyCharm
"""
this is function  description
"""
from typing import Union

# import module your need
from basicDataStructure.quaternion import Quaternion
from basicDataStructure.quaternions import Quaternions
from basicDataStructure.varTable import VarTable
from generate.DAGtreeNode import DAGTreeNode
from utils import listUtils
from utils.numberUtils import NumberUtils
from generate.DAGtree import DAGTree
from basicDataStructure.calculate import Calculate
from error import error
from utils.listUtils import change_list_element


class TreeManagement():

    def __init__(self, DAGtree: 'DAGTree'):
        self.DAGtree = DAGtree

    # 要基于基本块构建

    # 难点, 参考逻辑图分析
    # 注意： 该函数在对基本块最后一行进行处理时，要调用其他的方法
    def build_one_step(self, quaternion: Quaternion):

        # part1: 判断是否含有各前缀性节点

        # 跳转语句单独处理如下：
        # TODO: 跳转语句的处理

        # 是否含有的查询

        # 第一个操作数的查询
        if quaternion.arg1 != '_':

            # 是否是新创建的节点
            just_created1 = False

            local = self.DAGtree.is_contains(quaternion.arg1, self.DAGtree)
            # 如果不含有
            if local == DAGTree.NOT_CONTAIN:
                node1 = DAGTreeNode.generate_node(quaternion.arg1)
                self.DAGtree.add_node(node1)
                just_created1 = True
            # 如果含有
            else:
                # 根据id确定是哪个节点
                node1 = self.DAGtree.treeNodes[local]

            # 判断该结点的性质
            # 判定是否是常量且为叶子结点
            is_constant_and_leaf1 = self.DAGtree.analysis_is_constant_and_leaf(node1)

        # 第二个操作数的查询
        if quaternion.arg2 != '_':

            # 是否是新创建的节点
            just_created2 = False

            local = self.DAGtree.is_contains(quaternion.arg2, self.DAGtree)
            # 如果不含有
            if local == DAGTree.NOT_CONTAIN:
                node2 = DAGTreeNode.generate_node(quaternion.arg2)
                self.DAGtree.add_node(node2)
                just_created2 = True
            # 如果含有
            else:
                # 根据id确定是哪个节点
                node2 = self.DAGtree.treeNodes[local]
            # 判断该结点的性质
            # 判定是否是常量且为叶子结点
            is_constant_and_leaf2 = self.DAGtree.analysis_is_constant_and_leaf(node2)

        # 特殊：单独的3型处理，针对[]=符号进行处理
        if quaternion.result != '_' and quaternion.op == '[]=':
            local = self.DAGtree.is_contains(quaternion.result, self.DAGtree)
            if local == DAGTree.NOT_CONTAIN:
                node3 = DAGTreeNode.generate_node(quaternion.result)
                self.DAGtree.add_node(node3)
            else:
                node3 = self.DAGtree.treeNodes[local]

        # part2: 判断四元式类型并进行中间处理
        # 使用"n"作为统一的中间结果变量
        # 使用"p"作为统一的常数计算结果

        # 0型四元式:
        if quaternion.type == 0:
            # 直接赋给n
            n = node1

        # 1型四元式:
        elif quaternion.type == 1:
            # 是否是叶子常量结点
            if is_constant_and_leaf1:
                # 缓存参与的“数字”
                num1 = node1.number
                # 是否是刚刚新创建的结点
                if just_created1:
                    # 那么就删除原来的结点
                    self.DAGtree.remove_node(node1.id)

                # 直接修改成使用新的结点的形式为计算后的结果
                p = Calculate.calculate(quaternion, num1)
                # 计算出错
                if isinstance(p, error):
                    return p
                # 计算成功
                # 检查该结点是否已经存在了(是否有定义)
                temp_id = self.DAGtree.is_contains(p, self.DAGtree)
                if temp_id != DAGTree.NOT_CONTAIN:
                    # 存在的情况（获取到引用）
                    n = self.DAGtree.treeNodes[temp_id]
                else:
                    # 不存在的情况(创建一个)
                    n = DAGTreeNode.generate_node(p)
                    self.DAGtree.add_node(n)

            # 1型四元式，但不是叶子常量结点
            else:
                res = self.DAGtree.is_have_same_suffixes(quaternion, node1)
                if isinstance(res, error):
                    return res  # 出错，返回错误
                if res == DAGTree.NOT_HAVE:
                    # 需要重新生成一个结点(注意：不能传入结果，结果需要另行处理)
                    n = DAGTreeNode.generate_node(childrenls=[node1])
                    n.op = quaternion.op
                    self.DAGtree.add_node(n)
                else:
                    # 已经存在了，直接获取即可
                    n = self.DAGtree.treeNodes[res]


        # 2型四元式:
        elif quaternion.type == 2:
            # 叶子常数结点判定
            if is_constant_and_leaf1 and is_constant_and_leaf2:
                # 缓存参与的“数字”
                num1 = node1.number
                num2 = node2.number
                # 是否是刚刚创建出来的结点
                if just_created1:
                    # 结点刚刚创建，那么就删除原来的结点
                    self.DAGtree.remove_node(node1.id)
                if just_created2:
                    # 结点刚刚创建，那么就删除原来的结点
                    self.DAGtree.remove_node(node2.id)

                # 直接修改成使用新的结点的形式为计算后的结果
                p = Calculate.calculate(quaternion, num1, num2)
                # 计算出错
                if isinstance(p, error):
                    return p
                # 计算成功
                # 检查该结点是否已经存在了(是否有定义)
                temp_id = self.DAGtree.is_contains(p, self.DAGtree)
                if temp_id != DAGTree.NOT_CONTAIN:
                    # 存在的情况（获取到引用，不用加入）
                    n = self.DAGtree.treeNodes[temp_id]
                else:
                    # 不存在的情况(创建一个并加入)
                    n = DAGTreeNode.generate_node(p)
                    self.DAGtree.add_node(n)

            # 2型四元式，但不是叶子常量结点
            else:
                res = self.DAGtree.is_have_same_suffixes(quaternion, node1, node2)
                if isinstance(res, error):
                    return res  # 出错，返回错误
                if res == DAGTree.NOT_HAVE:
                    # 需要重新生成一个结点（并加入）
                    n = DAGTreeNode.generate_node(childrenls=[node1, node2])
                    n.op = quaternion.op
                    self.DAGtree.add_node(n)
                else:
                    # 已经存在了，直接获取即可(不需要加入)
                    n = self.DAGtree.treeNodes[res]


        # 3型四元式:跳转指令
        elif quaternion.type == 3 and quaternion.op.startswith("j"):
            if quaternion.arg1 != "_":  # 证明是双操作数格式
                # 叶子常数结点判定
                if is_constant_and_leaf1 and is_constant_and_leaf2:
                    # 缓存参与的“数字”
                    num1 = node1.number
                    num2 = node2.number
                    # 是否是刚刚创建出来的结点
                    if just_created1:
                        # 结点刚刚创建，那么就删除原来的结点
                        self.DAGtree.remove_node(node1.id)
                    if just_created2:
                        # 结点刚刚创建，那么就删除原来的结点
                        self.DAGtree.remove_node(node2.id)

                    can_jump = Calculate.calculate(quaternion, num1, num2)
                    # 计算出错
                    if isinstance(can_jump, error):
                        return can_jump
                    # 计算成功:
                    if can_jump:
                        # 只有能够跳转时才生成结点:
                        # TODO: 下面这句可能有问题！！！
                        n = DAGTreeNode.generate_node(is_singal_jump=True,op="j",result=quaternion.result)  # 此结点为单跳转，我们应该为其创建工厂方法
                        self.DAGtree.add_node(n)

                #jump类指令，但是非双叶子结点
                else:
                    # 需要重新生成一个结点（并加入）
                    n = DAGTreeNode.generate_node(is_singal_jump=True,childrenls=[node1, node2],op=quaternion.op, result=quaternion.result)
                    self.DAGtree.add_node(n)



            # 证明是jump的零操作数模式（即直接跳转）
            else:
                node4 = DAGTreeNode.generate_node(result=quaternion.result, is_singal_jump=True,op="j")
                self.DAGtree.add_node(node4)
                n = node4


        # part3: 最终处理
        # 只针对非3型[]=的四元式，那种情况未来实现
        if (quaternion.type == 3 and quaternion.op == "[]="):
            pass  # TODO: 扩展功能可以考虑实现
        elif quaternion.type == 3 and quaternion.op.startswith("j"):
            pass # 就没有处理
        else:
            # 进行result处理
            # 检查result是否已经存在了
            temp_id = self.DAGtree.is_contains(quaternion.result, self.DAGtree)
            if temp_id != DAGTree.NOT_CONTAIN:
                # 存在的情况（获取到引用） 要考虑叶子结点导致（要修改叶子结点对应名称）
                if self.DAGtree.treeNodes[temp_id].children == []:
                    # 索引到是叶子结点(特殊处理，比如把A修改为A_$)
                    # 特殊处理前先分析该结点是否存在常数
                    if self.DAGtree.treeNodes[temp_id].number is not None:
                        # 是常数
                        self.DAGtree.treeNodes[temp_id].relative_vars.remove(quaternion.result)
                        n.relative_vars.append(quaternion.result)
                    else:
                        change_list_element(self.DAGtree.treeNodes[temp_id].relative_vars,
                                        quaternion.result, f"{quaternion.result}_$")
                        # 然后将result提供给新的结点
                        n.relative_vars.append(quaternion.result)
                else:
                    # 索引到的是非叶子结点,先删除这个结点中的那个变量
                    self.DAGtree.treeNodes[temp_id].relative_vars.remove(quaternion.result)
                    # 然后将result提供给新的结点
                    n.relative_vars.append(quaternion.result)
            # 注意：上述处理中要将叶子结点作特殊处理(特殊处理，比如把A修改为A_$)，是为了避免其它情况下索引错误

            else:
                # 不存在的情况
                n.relative_vars.append(quaternion.result)

    def reformat_with_ignored_variable(self, varTable: 'VarTable'):
        """根据未来不需要的变量修改树的特点
            注意叶子结点中所有是_$结尾的结点
        """
        # step1: 找出所有的符号表中canIgnore为True的变量存储到相应var_ls中
        var_from_this_block = []
        var_from_font_block = []
        for i in varTable.table.values():
            # 细节注意：对于"_$"我们可以把它当作已经定义过了，这是因为后续又定义了一次
            var_from_this_block.append(f"{i.name}_$")
            if i.can_ignored:
                if i.defined_in_this_block:
                    var_from_this_block.append(i.name)
                    # var_from_this_block.append(f"{i.name}_$")

                else:
                    var_from_font_block.append(i.name)
                    # var_from_font_block.append(f"{i.name}_$")

        # step2: 针对var_ls中每个变量，寻找含有该变量的结点并进行处理
        # 根据树从上层向下层寻找
        # 当前结点中的最大层级
        max_level = max([i.level for i in self.DAGtree.treeNodes.values()])
        # 当前层级
        current_level = max_level
        while current_level >= 0:
            # 遍历当前层级的所有结点
            rego = -1

            for i in self.DAGtree.treeNodes.values():
                if i.level == current_level:
                    # 找到了该层级的结点
                    # 先判断是否有parent
                    if not i.parent:
                        # 没有parent,根据var_from_this_block和var_from_font_block进行删除
                        listUtils.delete_list_according_to_sublist(i.relative_vars, var_from_this_block)
                        listUtils.delete_list_according_to_sublist(i.relative_vars, var_from_font_block)
                        # 如果相关变量为空，进行处理：
                        if not i.relative_vars:
                            # 删除该结点
                            # 考虑到python的特性，使用rego进行删除结点，重新执行！
                            rego = i.id
                            break
                    else:
                        # 有parent,根据var_from_this_block和var_from_font_block进行删除
                        if i.number is not None:  # 检查是否有常数
                            # 有常数，可以随便删除，但不能删除该结点
                            listUtils.delete_list_according_to_sublist(i.relative_vars, var_from_this_block)
                            listUtils.delete_list_according_to_sublist(i.relative_vars, var_from_font_block)
                        else:
                            # 无常数，删除时至少保留一个标识符
                            listUtils.delete_list_according_to_sublist_store_at_least_one(i.relative_vars,
                                                                                          var_from_this_block)
                            listUtils.delete_list_according_to_sublist_store_at_least_one(i.relative_vars,
                                                                                          var_from_font_block)
            if rego >= 0:
                # 表明要删除对应结点
                self.DAGtree.remove_node(rego)
            else:
                current_level -= 1

        # 之后统一进行结果替换：
        # 遍历叶子结点，找到所有以_$结尾的变量进行存储
        reuse_list = []

        for i in self.DAGtree.treeNodes.values():
            if i.level == 0:
                # 找到叶子结点
                for var in i.relative_vars:
                    if var[-2:] == "_$":
                        # 找到以_$结尾的变量（即重复变量）
                        reuse_list.append(var[0:-2])

        # 重新检查，看看这些变量是否被删除了
        is_repeat = False

        # 错误纠正步骤
        for var in reuse_list:
            for i in self.DAGtree.treeNodes.values():
                if var in i.relative_vars:
                    is_repeat = True
                    break  # 证明仍然有重复名字
            # 检查
            if not is_repeat:
                # 没有重复，直接修正
                for i in self.DAGtree.treeNodes.values():
                    if i.level == 0:
                        # 找到叶子结点,修改删除末尾的_$
                        listUtils.change_list_element(i.relative_vars, var, var[:-2])

    def generate_quaternion_with_DAGtree(self, varTable: 'VarTable') -> Union['Quaternions', error]:
        """根据DAG树生成最后的四元式组的算法"""
        quaternions = Quaternions([])
        max_level = max([i.level for i in self.DAGtree.treeNodes.values()])
        current_level = 0

        final = None # 转为跳转指令设计

        while current_level <= max_level:
            for i in self.DAGtree.treeNodes.values():
                if i.level == current_level:
                    if i.op is not None and i.op.startswith("j"):  # 跳转指令
                        left = i.children[0].get_present() if len(i.children) > 0 else "_"
                        right = i.children[1].get_present() if len(i.children) > 1 else "_"
                        final = Quaternion.generate_quaternion(i.op,str(left),str(right),i.relative_vars[0]) # 这里i.relative_vars[0]与前面处理相关！
                    elif len(i.relative_vars) == 0:  # 没有标识符，不需要处理
                        continue
                    else:  # 有标识符，需要生成四元式
                        calculated_chache = None
                        for var in i.relative_vars:
                            # 避免_$的影响
                            if var[-2:] == "_$":
                                var = var[:-2]
                            # 进行处理
                            if not varTable.table[var].defined_in_this_block and i.level == 0 and i.number is None:
                                # 注意，这里后面条件的要求更重要，只有是叶子非常数结点并且不是在本模块中定义的才能直接跳过，因为其它情况下存在“重定义”
                                continue  # 如果不在当前块中定义，则跳过
                            if i.number is not None:
                                res = Quaternion.generate_quaternion("=", str(i.number), None, var)
                            else:
                                if calculated_chache is not None:  # 如果已经计算过，则直接使用缓存
                                    res = Quaternion.generate_quaternion("=", calculated_chache, None, var)
                                else:  # 进行计算
                                    left = i.children[0].get_present() if len(i.children) > 0 else "_"
                                    right = i.children[1].get_present() if len(i.children) > 1 else "_"
                                    third = i.children[2].get_present() if len(i.children) > 2 else var
                                    res = Quaternion.generate_quaternion(i.op, str(left), str(right), str(third))
                                    calculated_chache = i.get_present()

                            if isinstance(res, error):
                                return res
                            quaternions.add_quaternion(res)

            current_level += 1

        if final is not None:
            quaternions.add_quaternion(final)

        return quaternions
