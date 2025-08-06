# -*- coding: utf-8 -*-

import re
import os
from typing import Dict, List, Tuple

class MindmapVisualizer:
    """思维导图可视化模块"""
    
    def __init__(self):
        self.node_scores = {}
        self.failing_nodes = []  # 分数<80的节点
        self.passing_nodes = []  # 分数>=80的节点
        
    def parse_scored_mindmap(self, scored_mindmap: str) -> Tuple[Dict, List, List]:
        """
        解析带分数的思维导图
        
        Args:
            scored_mindmap (str): 带分数的思维导图文本
            
        Returns:
            Tuple[Dict, List, List]: (节点分数字典, 不合格节点列表, 合格节点列表)
        """
        lines = scored_mindmap.strip().split('\n')
        node_scores = {}
        failing_nodes = []
        passing_nodes = []
        
        for line in lines:
            if line.strip() and '*' in line:
                # 提取节点内容和分数
                stars = len(line) - len(line.lstrip('*'))
                content = line.strip('* ').strip()
                
                # 查找分数模式 (XX分)
                score_match = re.search(r'\((\d+)分\)', content)
                if score_match:
                    score = int(score_match.group(1))
                    node_name = re.sub(r'\s*\(\d+分\)', '', content).strip()
                    node_scores[node_name] = score
                    
                    if score < 80:
                        failing_nodes.append(node_name)
                    else:
                        passing_nodes.append(node_name)
        
        self.node_scores = node_scores
        self.failing_nodes = failing_nodes
        self.passing_nodes = passing_nodes
        
        return node_scores, failing_nodes, passing_nodes
    
    def display_console_mindmap(self, scored_mindmap: str):
        """
        在控制台显示彩色思维导图
        
        Args:
            scored_mindmap (str): 带分数的思维导图文本
        """
        # ANSI颜色代码
        RED = '\033[91m'      # 红色 - 不合格
        GREEN = '\033[92m'    # 绿色 - 合格
        YELLOW = '\033[93m'   # 黄色 - 标题
        BLUE = '\033[94m'     # 蓝色 - 主节点
        RESET = '\033[0m'     # 重置颜色
        BOLD = '\033[1m'      # 粗体
        
        print(f"\n{BOLD}{YELLOW}{'='*60}")
        print("技能掌握情况可视化思维导图")
        print(f"{'='*60}{RESET}")
        
        lines = scored_mindmap.strip().split('\n')
        
        for line in lines:
            if line.strip() and '*' in line:
                stars = len(line) - len(line.lstrip('*'))
                content = line.strip('* ').strip()
                indent = '  ' * (stars - 1)  # 缩进
                
                # 检查是否有分数
                score_match = re.search(r'\((\d+)分\)', content)
                if score_match:
                    score = int(score_match.group(1))
                    node_name = re.sub(r'\s*\(\d+分\)', '', content).strip()
                    
                    # 根据分数选择颜色
                    if score < 80:
                        color = RED
                        status = "❌"
                    else:
                        color = GREEN
                        status = "✅"
                    
                    # 显示带颜色的节点
                    if stars == 1:  # 主题
                        print(f"{indent}{BOLD}{BLUE}{'*' * stars} {node_name} ({score}分) {status}{RESET}")
                    else:
                        print(f"{indent}{color}{'*' * stars} {node_name} ({score}分) {status}{RESET}")
                else:
                    # 没有分数的节点（通常是中间节点）
                    if stars == 1:
                        print(f"{indent}{BOLD}{BLUE}{'*' * stars} {content}{RESET}")
                    else:
                        print(f"{indent}{'*' * stars} {content}")
            elif line.strip():
                print(line)
        
        # 显示图例
        print(f"\n{BOLD}{YELLOW}图例说明：{RESET}")
        print(f"{GREEN}✅ 合格 (≥80分){RESET}")
        print(f"{RED}❌ 不合格 (<80分){RESET}")
        
        # 显示统计信息
        self.parse_scored_mindmap(scored_mindmap)
        total_nodes = len(self.node_scores)
        passing_count = len(self.passing_nodes)
        failing_count = len(self.failing_nodes)
        
        if total_nodes > 0:
            pass_rate = (passing_count / total_nodes) * 100
            print(f"\n{BOLD}{YELLOW}评估统计：{RESET}")
            print(f"总评估项目: {total_nodes}")
            print(f"{GREEN}合格项目: {passing_count}{RESET}")
            print(f"{RED}不合格项目: {failing_count}{RESET}")
            print(f"合格率: {pass_rate:.1f}%")
    
    def create_tree_mindmap(self, scored_mindmap: str, save_path: str = "mindmap_tree.txt"):
        """
        创建树形文本思维导图
        
        Args:
            scored_mindmap (str): 带分数的思维导图文本
            save_path (str): 保存路径
        """
        self.parse_scored_mindmap(scored_mindmap)
        
        # 生成树形文本
        tree_text = self._generate_tree_structure(scored_mindmap)
        
        # 显示树形思维导图
        print(f"\n🌳 技能掌握情况树形思维导图")
        print("="*60)
        print(tree_text)
        print("="*60)
        
        # 显示统计信息
        total_nodes = len(self.node_scores)
        passing_count = len(self.passing_nodes)
        failing_count = len(self.failing_nodes)
        
        if total_nodes > 0:
            pass_rate = (passing_count / total_nodes) * 100
            print(f"\n📊 评估统计信息：")
            print(f"总评估项目: {total_nodes}")
            print(f"✅ 合格项目: {passing_count} (≥80分)")
            print(f"❌ 不合格项目: {failing_count} (<80分)")
            print(f"📈 合格率: {pass_rate:.1f}%")
        
        # 保存到文件
        try:
            with open(save_path, 'w', encoding='utf-8') as f:
                f.write("技能掌握情况树形思维导图\n")
                f.write("="*60 + "\n")
                f.write(tree_text)
                f.write("\n" + "="*60 + "\n\n")
                
                if total_nodes > 0:
                    f.write("评估统计信息：\n")
                    f.write(f"总评估项目: {total_nodes}\n")
                    f.write(f"合格项目: {passing_count} (≥80分)\n")
                    f.write(f"不合格项目: {failing_count} (<80分)\n")
                    f.write(f"合格率: {pass_rate:.1f}%\n")
            
            print(f"\n💾 树形思维导图已保存到: {save_path}")
        except Exception as e:
            print(f"保存文件时出错: {e}")
    
    def _generate_tree_structure(self, scored_mindmap: str) -> str:
        """
        生成树形文本结构
        
        Args:
            scored_mindmap (str): 带分数的思维导图文本
            
        Returns:
            str: 树形文本
        """
        lines = scored_mindmap.strip().split('\n')
        tree_lines = []
        
        # ANSI颜色代码
        RED = '\033[91m'      # 红色 - 不合格
        GREEN = '\033[92m'    # 绿色 - 合格
        YELLOW = '\033[93m'   # 黄色 - 参考内容
        RESET = '\033[0m'     # 重置颜色
        
        # 构建层级结构数据
        level_prefixes = ["", "", "", "", ""]  # 各层级的前缀
        
        for i, line in enumerate(lines):
            if line.strip() and '*' in line:
                stars = len(line) - len(line.lstrip('*'))
                content = line.strip('* ').strip()
                
                # 提取节点名称和分数
                score_match = re.search(r'\((\d+)分\)', content)
                if score_match:
                    score = int(score_match.group(1))
                    node_name = re.sub(r'\s*\(\d+分\)', '', content).strip()
                    
                    # 根据分数选择颜色和状态图标
                    if score < 80:
                        color = RED
                        status = "❌"
                    else:
                        color = GREEN
                        status = "✅"
                    
                    display_text = f"{node_name} ({score}分) {status}"
                else:
                    # 没有分数的节点
                    node_name = content
                    if '仅供参考' in content or '前置基础' in content or '应用拓展' in content:
                        color = YELLOW
                        status = "📖"
                    else:
                        color = ""
                        status = ""
                    
                    display_text = f"{node_name} {status}".strip()
                
                # 确定前缀
                if stars == 1:
                    # 根节点
                    tree_lines.append(f"{color}{display_text}{RESET}")
                    level_prefixes = ["", "", "", "", ""]  # 重置所有前缀
                else:
                    # 计算是否为最后一个子节点
                    is_last = self._is_last_child(lines, i, stars)
                    
                    # 构建前缀
                    prefix_parts = []
                    
                    # 添加上级层次的前缀
                    for level in range(2, stars):
                        if level-2 < len(level_prefixes):
                            prefix_parts.append(level_prefixes[level-2])
                    
                    # 添加当前层次的前缀
                    if is_last:
                        current_prefix = "└── "
                        level_prefixes[stars-2] = "    "  # 为下级层次准备空格前缀
                    else:
                        current_prefix = "├── "
                        level_prefixes[stars-2] = "│   "  # 为下级层次准备管道前缀
                    
                    prefix_parts.append(current_prefix)
                    final_prefix = "".join(prefix_parts)
                    
                    tree_lines.append(f"{final_prefix}{color}{display_text}{RESET}")
        
        return "\n".join(tree_lines)
    
    def _is_last_child(self, lines: list, current_index: int, current_level: int) -> bool:
        """
        判断当前节点是否为同级最后一个子节点
        
        Args:
            lines (list): 所有行
            current_index (int): 当前行索引
            current_level (int): 当前层级
            
        Returns:
            bool: 是否为最后一个子节点
        """
        # 查看后续行，找到同级或更高级的节点
        for i in range(current_index + 1, len(lines)):
            line = lines[i]
            if line.strip() and '*' in line:
                stars = len(line) - len(line.lstrip('*'))
                if stars < current_level:
                    # 遇到更高级节点，当前节点是最后一个
                    return True
                elif stars == current_level:
                    # 遇到同级节点，当前节点不是最后一个
                    return False
        
        # 没有找到同级或更高级节点，当前节点是最后一个
        return True
    

    
    def get_failing_nodes(self) -> List[str]:
        """获取不合格的节点列表"""
        return self.failing_nodes.copy()
    
    def get_passing_nodes(self) -> List[str]:
        """获取合格的节点列表"""
        return self.passing_nodes.copy()
    
    def get_node_scores(self) -> Dict[str, int]:
        """获取所有节点分数"""
        return self.node_scores.copy()


def main():
    """主函数 - 演示用法"""
    # 示例带分数的思维导图
    sample_scored_mindmap = """* 人工智能
** 机器学习
*** 监督学习 (75分)
*** 无监督学习 (85分)
*** 强化学习 (60分)
** 深度学习
*** 神经网络基础 (90分)
*** 卷积神经网络 (70分)
*** 循环神经网络 (95分)
** 自然语言处理
*** 文本预处理 (80分)
*** 词向量 (65分)
*** 情感分析 (88分)"""
    
    # 创建可视化器
    visualizer = MindmapVisualizer()
    
    # 显示控制台版本
    visualizer.display_console_mindmap(sample_scored_mindmap)
    
    # 创建图形版本（需要matplotlib）
    try:
        visualizer.create_visual_mindmap(sample_scored_mindmap)
    except ImportError:
        print("\n注意：要使用图形化显示功能，请安装matplotlib:")
        print("pip install matplotlib")
    except Exception as e:
        print(f"\n图形化显示出现问题: {e}")
        print("使用控制台版本显示")
    
    # 显示不合格项目
    failing = visualizer.get_failing_nodes()
    if failing:
        print(f"\n需要进一步学习的领域:")
        for i, node in enumerate(failing, 1):
            score = visualizer.get_node_scores()[node]
            print(f"{i}. {node} ({score}分)")


if __name__ == "__main__":
    main()