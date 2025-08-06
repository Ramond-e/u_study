#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import re
from typing import List, Dict, Tuple
from mindmap_generator import get_model_respond

class InitialAssessment:
    """初始测评模块"""
    
    def __init__(self):
        self.leaf_nodes = []
        self.assessment_results = {}
    
    def extract_leaf_nodes(self, mindmap_content: str) -> List[str]:
        """
        从思维导图中提取叶子节点（最细分的领域）
        排除"前置基础"和"应用拓展"等仅供参考的内容
        
        Args:
            mindmap_content (str): 思维导图内容
            
        Returns:
            List[str]: 叶子节点列表
        """
        lines = mindmap_content.strip().split('\n')
        leaf_nodes = []
        
        # 标识是否在参考性内容区域
        in_reference_section = False
        
        for i, line in enumerate(lines):
            if line.strip():
                # 计算星号数量来确定层级
                stars = len(line) - len(line.lstrip('*'))
                if stars > 0:
                    content = line.strip('* ').strip()
                    
                    # 检查是否为参考性内容的开始
                    if '仅供参考' in content or '前置基础' in content or '应用拓展' in content:
                        in_reference_section = True
                        continue
                    elif stars <= 2:  # 二级或更高级别的节点可能结束参考区域
                        if '核心学习内容' in content or '核心' in content:
                            in_reference_section = False
                    
                    # 跳过参考性内容
                    if in_reference_section:
                        continue
                    
                    # 检查是否为叶子节点（下一行层级不比当前高）
                    is_leaf = True
                    
                    # 检查后续行是否有更深层级
                    for next_line in lines[i + 1:]:
                        if next_line.strip():
                            next_stars = len(next_line) - len(next_line.lstrip('*'))
                            if next_stars > stars:
                                is_leaf = False
                                break
                            elif next_stars <= stars:
                                break
                    
                    # 只有"核心学习内容"下的叶子节点才进行评估
                    if is_leaf and stars >= 3 and not in_reference_section:
                        leaf_nodes.append(content)
        
        self.leaf_nodes = leaf_nodes
        return leaf_nodes
    
    def generate_self_assessment_options(self, topic: str) -> Dict[str, str]:
        """
        为特定主题生成自评选项（A-E）
        
        Args:
            topic (str): 评估主题
            
        Returns:
            Dict[str, str]: 自评选项字典
        """
        prompt = f"""请为"{topic}"这个技术领域生成自评选项，要求：
1. 生成A、B、C、D、E五个选项，A表示十分熟练，E表示完全不知道
2. 每个选项要具体描述该水平下对{topic}的掌握程度
3. 描述要准确反映不同熟练度级别
4. 格式如下：
A: [具体描述十分熟练的表现]
B: [具体描述比较熟练的表现]
C: [具体描述一般熟练的表现]
D: [具体描述不太熟练的表现]
E: [具体描述完全不知道的表现]

请直接输出选项，不要其他说明文字。"""
        
        response = get_model_respond(prompt)
        
        # 解析响应为字典
        options = {}
        lines = response.strip().split('\n')
        for line in lines:
            if ':' in line and len(line.strip()) > 0:
                key = line.split(':')[0].strip()
                value = ':'.join(line.split(':')[1:]).strip()
                if key in ['A', 'B', 'C', 'D', 'E']:
                    options[key] = value
        
        return options
    
    def conduct_self_assessment(self, topic: str) -> Tuple[str, int]:
        """
        进行自评测试
        
        Args:
            topic (str): 评估主题
            
        Returns:
            Tuple[str, int]: (选择的选项, 得分)，如果用户选择退出返回 ('EXIT', -1)
        """
        print(f"\n=== {topic} 自评测试 ===")
        options = self.generate_self_assessment_options(topic)
        
        print("请根据您对该领域的掌握程度选择最符合的选项：")
        for key, value in options.items():
            print(f"{key}: {value}")
        
        print(f"\n💡 提示: 输入 'q' 或 'quit' 可跳过剩余评估，直接进入下一阶段")
        
        while True:
            choice = input("\n请输入您的选择 (A/B/C/D/E/q): ").strip()
            
            if choice.lower() in ['q', 'quit', '退出']:
                confirm = input("确定要跳过剩余评估吗？(y/n): ").lower().strip()
                if confirm in ['y', 'yes', '是']:
                    return 'EXIT', -1
                else:
                    continue
            elif choice.upper() in ['A', 'B', 'C', 'D', 'E']:
                # 计算得分：A=100, B=80, C=60, D=40, E=20
                score_map = {'A': 100, 'B': 80, 'C': 60, 'D': 40, 'E': 20}
                return choice.upper(), score_map[choice.upper()]
            else:
                print("请输入有效选项 (A/B/C/D/E) 或 'q' 退出")
    
    def conduct_feynman_test(self, topic: str) -> int:
        """
        进行费曼学习法测试
        
        Args:
            topic (str): 评估主题
            
        Returns:
            int: 费曼测试得分 (0-100)，如果用户选择退出返回 -1
        """
        print(f"\n=== {topic} 费曼学习法测试 ===")
        print("请用您自己的话解释您对这个领域的理解：")
        print("（请尽可能详细地描述您的理解，包括核心概念、应用场景等）")
        print("\n💡 提示: 输入 'q' 或 'quit' 可跳过剩余评估，直接进入下一阶段")
        
        user_explanation = input("\n您的解释: ").strip()
        
        # 检查是否要退出
        if user_explanation.lower() in ['q', 'quit', '退出']:
            confirm = input("确定要跳过剩余评估吗？(y/n): ").lower().strip()
            if confirm in ['y', 'yes', '是']:
                return -1
            else:
                user_explanation = input("\n请重新输入您的解释: ").strip()
        
        # 如果输入为空，给予低分
        if not user_explanation or user_explanation.lower() in ['skip', '跳过']:
            print("输入为空或跳过，给予默认分数")
            return 30
        
        # 使用AI评估用户的解释
        evaluation_prompt = f"""请评估用户对"{topic}"这个技术领域的理解程度。

用户的解释：
{user_explanation}

评估标准：
- 概念理解准确性 (25分)
- 知识点覆盖完整性 (25分)  
- 表达逻辑清晰度 (25分)
- 实际应用理解 (25分)

请给出0-100分的评分，并简要说明评分理由。
格式：评分：XX分
理由：[简要说明]"""
        
        evaluation_result = get_model_respond(evaluation_prompt)
        
        # 从评估结果中提取分数
        score_match = re.search(r'评分[：:]\s*(\d+)\s*分', evaluation_result)
        if score_match:
            score = int(score_match.group(1))
        else:
            # 如果无法提取分数，设默认分数为50
            score = 50
        
        print(f"\n费曼测试评估结果：")
        print(evaluation_result)
        
        return score
    
    def assess_topic(self, topic: str) -> int:
        """
        对单个主题进行完整评估
        
        Args:
            topic (str): 评估主题
            
        Returns:
            int: 最终评分 (0-100)，如果用户选择退出返回 -999
        """
        print(f"\n{'='*50}")
        print(f"开始评估: {topic}")
        print(f"{'='*50}")
        
        # 自评测试 (50%)
        choice, self_score = self.conduct_self_assessment(topic)
        
        # 检查是否要退出
        if choice == 'EXIT':
            return -999  # 特殊退出代码
        
        # 费曼学习法测试 (50%)
        feynman_score = self.conduct_feynman_test(topic)
        
        # 检查是否要退出
        if feynman_score == -1:
            return -999  # 特殊退出代码
        
        # 计算最终得分
        final_score = int(self_score * 0.5 + feynman_score * 0.5)
        
        print(f"\n--- {topic} 评估结果 ---")
        print(f"自评得分: {self_score}分 (权重50%)")
        print(f"费曼测试得分: {feynman_score}分 (权重50%)")
        print(f"最终得分: {final_score}分")
        
        return final_score
    
    def generate_scored_mindmap(self, original_mindmap: str, scores: Dict[str, int]) -> str:
        """
        生成带分数的思维导图
        
        Args:
            original_mindmap (str): 原始思维导图
            scores (Dict[str, int]): 各主题的分数
            
        Returns:
            str: 带分数的思维导图
        """
        lines = original_mindmap.strip().split('\n')
        scored_lines = []
        
        for line in lines:
            if line.strip():
                stars = len(line) - len(line.lstrip('*'))
                content = line.strip('* ').strip()
                
                # 检查是否为叶子节点
                if content in scores:
                    # 添加分数
                    scored_line = line.rstrip() + f" ({scores[content]}分)"
                    scored_lines.append(scored_line)
                else:
                    scored_lines.append(line)
            else:
                scored_lines.append(line)
        
        return '\n'.join(scored_lines)
    
    def initialize_all_red(self, mindmap_content: str) -> str:
        """
        将所有核心学习内容初始化为红色（低分）
        
        Args:
            mindmap_content (str): 思维导图内容
            
        Returns:
            str: 带分数的思维导图（全部低分）
        """
        # 提取叶子节点
        leaf_nodes = self.extract_leaf_nodes(mindmap_content)
        
        # 将所有节点初始化为低分（30分，显示为红色）
        scores = {}
        for topic in leaf_nodes:
            scores[topic] = 30
            self.assessment_results[topic] = 30
        
        # 生成带分数的思维导图
        scored_mindmap = self.generate_scored_mindmap(mindmap_content, scores)
        
        print(f"\n所有 {len(leaf_nodes)} 个技术领域已初始化为待学习状态（30分）")
        print("\n待学习的技术领域：")
        for i, topic in enumerate(leaf_nodes, 1):
            print(f"{i}. {topic}")
        
        return scored_mindmap

    def run_full_assessment(self, mindmap_content: str) -> str:
        """
        运行完整的初始评估流程
        
        Args:
            mindmap_content (str): 思维导图内容
            
        Returns:
            str: 带分数的思维导图
        """
        print("=== 初始技能评估系统 ===")
        print("本系统将对您在各个技术领域的掌握程度进行评估")
        print("评估方式：自评(50%) + 费曼学习法(50%)")
        
        # 提取叶子节点
        leaf_nodes = self.extract_leaf_nodes(mindmap_content)
        print(f"\n检测到 {len(leaf_nodes)} 个需要评估的技术领域：")
        for i, node in enumerate(leaf_nodes, 1):
            print(f"{i}. {node}")
        
        # 询问用户是否进行评估
        print(f"\n📋 评估选项：")
        print("• 进行评估：通过自评和费曼学习法测试您的技能掌握程度")
        print("• 跳过评估：将所有技能初始化为待学习状态，直接进入学习阶段")
        
        while True:
            choice = input("\n是否进行初始技能评估？(y/n): ").lower().strip()
            if choice in ['y', 'yes', '是']:
                perform_assessment = True
                break
            elif choice in ['n', 'no', '否']:
                perform_assessment = False
                break
            else:
                print("请输入 y 或 n")
        
        if not perform_assessment:
            print("\n⏭️ 跳过评估，初始化所有技能为待学习状态...")
            return self.initialize_all_red(mindmap_content)
        
        input("\n按回车键开始评估...")
        
        print("\n💡 提示：评估过程中可随时输入 'q' 跳过剩余评估，直接进入下一阶段")
        
        # 对每个叶子节点进行评估
        scores = {}
        early_exit = False
        
        for i, topic in enumerate(leaf_nodes):
            print(f"\n📊 进度：{i+1}/{len(leaf_nodes)}")
            score = self.assess_topic(topic)
            
            # 检查是否要提前退出
            if score == -999:
                print(f"\n⏭️ 用户选择跳过剩余评估")
                early_exit = True
                break
            
            scores[topic] = score
            self.assessment_results[topic] = score
        
        # 如果用户提前退出，为剩余主题设置默认分数
        if early_exit:
            remaining_topics = leaf_nodes[len(scores):]
            if remaining_topics:
                print(f"\n为剩余 {len(remaining_topics)} 个主题设置默认分数...")
                
                # 询问默认分数策略
                print("选择未评估主题的默认分数策略：")
                print("1. 低分 (30分) - 标记为需要学习")
                print("2. 中等分数 (60分) - 标记为需要提升")
                print("3. 随机分数 (30-70分) - 模拟真实评估")
                
                while True:
                    strategy = input("请选择策略 (1/2/3): ").strip()
                    if strategy == '1':
                        default_score = 30
                        break
                    elif strategy == '2':
                        default_score = 60
                        break
                    elif strategy == '3':
                        default_score = None  # 随机分数
                        break
                    else:
                        print("请输入有效选项 (1/2/3)")
                
                for topic in remaining_topics:
                    if default_score is None:
                        # 随机分数 30-70
                        import random
                        score = random.randint(30, 70)
                    else:
                        score = default_score
                    
                    scores[topic] = score
                    self.assessment_results[topic] = score
                    print(f"• {topic}: {score}分 (默认)")
        
        # 生成带分数的思维导图
        scored_mindmap = self.generate_scored_mindmap(mindmap_content, scores)
        
        print(f"\n{'='*50}")
        print("评估完成！")
        print(f"{'='*50}")
        print("\n最终评估报告：")
        for topic, score in scores.items():
            print(f"• {topic}: {score}分")
        
        # 显示提前退出的说明
        if early_exit:
            print(f"\n📝 说明：部分主题使用默认分数，您可以在后续学习阶段重点关注这些领域")
        
        print(f"\n带评分的思维导图：")
        print("="*50)
        print(scored_mindmap)
        
        return scored_mindmap
