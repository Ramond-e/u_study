# -*- coding: utf-8 -*-

import os
import re
from typing import List, Dict
from http import HTTPStatus
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

try:
    from dashscope import Application
    DASHSCOPE_AVAILABLE = True
except ImportError:
    DASHSCOPE_AVAILABLE = False
    print("警告：dashscope库未安装，请使用 'pip install dashscope' 安装")

from mindmap_show import MindmapVisualizer

class KnowledgeGenerator:
    """知识生成模块 - 专注于生成详细的技术知识文档"""
    
    def __init__(self):
        self.app_id = "85085e8c8bd44f67987b686a8c9c0a78"
        self.failing_topics = []
        self.knowledge_documents = {}
        
    def call_ali_model(self, prompt: str) -> str:
        """
        调用阿里云大模型应用
        
        Args:
            prompt (str): 提示词
            
        Returns:
            str: 模型响应
        """
        if not DASHSCOPE_AVAILABLE:
            return "错误：dashscope库未安装，无法调用阿里云大模型"
        
        try:
            api_key = os.getenv("DASHSCOPE_API_KEY")
            if not api_key:
                return "错误：请在.env文件中设置DASHSCOPE_API_KEY"
            
            response = Application.call(
                api_key=api_key,
                app_id=self.app_id,
                prompt=prompt
            )
            
            if response.status_code != HTTPStatus.OK:
                error_msg = f"API调用失败:\n"
                error_msg += f"request_id={response.request_id}\n"
                error_msg += f"code={response.status_code}\n"
                error_msg += f"message={response.message}\n"
                error_msg += f"请参考文档：https://help.aliyun.com/zh/model-studio/developer-reference/error-code"
                return error_msg
            else:
                return response.output.text
                
        except Exception as e:
            return f"调用阿里云API时出现错误: {str(e)}"
    
    def extract_failing_topics(self, scored_mindmap: str) -> List[str]:
        """
        从带分数的思维导图中提取不合格项目
        
        Args:
            scored_mindmap (str): 带分数的思维导图
            
        Returns:
            List[str]: 不合格项目列表
        """
        visualizer = MindmapVisualizer()
        visualizer.parse_scored_mindmap(scored_mindmap)
        self.failing_topics = visualizer.get_failing_nodes()
        return self.failing_topics
    
    def generate_comprehensive_knowledge_document(self, topic: str) -> str:
        """
        生成指定技术领域的详细知识文档
        
        Args:
            topic (str): 技术领域
            
        Returns:
            str: 详细的知识文档
        """
        prompt = f"""请为"{topic}"这个技术领域生成一份非常详细的知识文档，要求内容全面深入：

## 文档结构要求：

### 1. 概述与定义 (约200字)
- 清晰定义{topic}的概念
- 说明其在技术体系中的重要地位
- 概述主要特点和优势

### 2. 核心理论基础 (约400字)
- 详细阐述理论基础和基本原理
- 关键概念的深入解释
- 理论发展历程和重要里程碑

### 3. 技术架构与组成 (约400字)
- 系统架构和组件说明
- 各部分的功能和相互关系
- 技术栈和工具链

### 4. 核心技术与方法 (约500字)
- 主要技术方法的详细说明
- 算法原理和实现机制
- 技术实现的最佳实践

### 5. 实际应用场景 (约300字)
- 具体的应用领域和场景
- 成功案例分析
- 解决的实际问题

### 6. 开发实践指南 (约400字)
- 开发环境搭建
- 常用工具和框架
- 开发流程和规范
- 代码示例和最佳实践

### 7. 性能优化与调试 (约300字)
- 性能瓶颈识别方法
- 优化策略和技巧
- 常见问题排查和解决

### 8. 学习路径建议 (约200字)
- 初学者入门步骤
- 进阶学习方向
- 推荐资源和学习材料

### 9. 未来发展趋势 (约200字)
- 技术发展方向
- 新兴技术和创新点
- 行业发展前景

### 10. 注意事项与常见误区 (约200字)
- 学习和应用中的常见错误
- 需要特别注意的要点
- 避坑指南

## 内容要求：
- 每个部分都要详细深入，提供具体的技术细节
- 使用专业且易懂的语言
- 包含实用的建议和指导
- 结构清晰，逻辑性强
- 总字数至少3000字，确保内容充实

请现在开始生成关于"{topic}"的详细知识文档："""

        return self.call_ali_model(prompt)
    
    def generate_targeted_learning_plan(self, topic: str, current_score: int = 0) -> str:
        """
        为特定技术领域生成针对性学习计划
        
        Args:
            topic (str): 技术领域
            current_score (int): 当前掌握程度分数
            
        Returns:
            str: 学习计划文档
        """
        skill_level = "初学者" if current_score < 40 else "进阶者" if current_score < 70 else "提升者"
        
        prompt = f"""请为{skill_level}制定一份关于"{topic}"的详细学习计划，当前技能水平：{current_score}分

## 学习计划要求：

### 1. 学习目标设定
- 明确具体的学习目标和期望达到的技能水平
- 细分短期目标（1-2周）和中期目标（1-2个月）
- 可量化的学习成果指标

### 2. 学习阶段划分
- 基础阶段：核心概念和理论学习
- 实践阶段：动手实验和项目实战
- 进阶阶段：深入应用和优化提升
- 每个阶段的学习重点和时间分配

### 3. 详细学习内容
- 每个阶段具体要学习的知识点
- 推荐的学习资源（书籍、课程、文档等）
- 实践项目和练习建议
- 学习顺序和依赖关系

### 4. 学习方法指导
- 适合该领域的学习方法和技巧
- 理论学习与实践结合的策略
- 如何建立知识体系和思维框架

### 5. 时间安排建议
- 每日/每周的学习时间分配
- 学习进度里程碑设置
- 复习和巩固的时间安排

### 6. 实践项目规划
- 从简单到复杂的项目安排
- 每个项目的学习目标和技能锻炼点  
- 项目实施的具体步骤

### 7. 学习效果检验
- 自我评估的方法和标准
- 阶段性测试和练习题
- 技能掌握程度的判断标准

### 8. 学习资源推荐
- 权威教材和参考书籍
- 优质在线课程和视频教程
- 实用工具和开发环境
- 技术社区和交流平台

请生成详细的学习计划，确保内容实用且具有可操作性。"""

        return self.call_ali_model(prompt)
    
    def interactive_knowledge_generation(self, topic: str):
        """
        交互式知识文档生成
        
        Args:
            topic (str): 学习主题
        """
        print(f"\n{'='*60}")
        print(f"📚 知识文档生成系统")
        print(f"{'='*60}")
        print(f"正在为 '{topic}' 生成详细的技术知识文档...")
        
        # 生成详细知识文档
        print(f"\n🔄 正在生成综合知识文档...")
        knowledge_doc = self.generate_comprehensive_knowledge_document(topic)
        
        print(f"\n📖 {topic} - 详细知识文档")
        print("="*80)
        print(knowledge_doc)
        print("="*80)
        
        # 自动生成学习计划
        print(f"\n🔄 正在生成学习计划...")
        learning_plan = self.generate_targeted_learning_plan(topic)
        
        print(f"\n📋 {topic} - 学习计划")
        print("="*80)
        print(learning_plan)
        print("="*80)
        
        # 自动保存到统一的Markdown文件
        self.save_knowledge_document_to_markdown(topic, knowledge_doc, learning_plan)
        
        # 存储到内存
        self.knowledge_documents[topic] = {
            'knowledge_doc': knowledge_doc,
            'learning_plan': learning_plan
        }
        
        print(f"\n✅ '{topic}' 知识文档生成完成！")
    
    def save_knowledge_document_to_markdown(self, topic: str, knowledge_doc: str, learning_plan: str = None, filename: str = None):
        """
        将知识文档保存到以主题命名的Markdown文件中
        
        Args:
            topic (str): 主题
            knowledge_doc (str): 知识文档内容
            learning_plan (str): 学习计划内容（可选）
            filename (str): 自定义文件名（可选，默认根据主题自动生成）
        """
        try:
            import os
            from datetime import datetime
            
            # 如果没有指定文件名，根据主题自动生成
            if filename is None:
                # 生成安全的文件名
                safe_topic = "".join(c for c in topic if c.isalnum() or c in (' ', '-', '_', '(', ')')).strip()
                # 替换特殊字符
                safe_topic = safe_topic.replace(' ', '_').replace('(', '').replace(')', '')
                filename = f"knowledge_{safe_topic}.md"
            
            # 检查文件是否存在，如果不存在则创建文件头
            file_exists = os.path.exists(filename)
            
            with open(filename, 'w' if not file_exists else 'a', encoding='utf-8') as f:
                # 如果是新文件，添加文件头
                if not file_exists:
                    f.write(f"# 📚 {topic} - 技术知识文档\n\n")
                    f.write(f"这是关于 **{topic}** 的详细技术学习资料，由AI生成并持续更新。\n\n")
                    f.write(f"**文档创建时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                    f.write("---\n\n")
                
                # 如果文件已存在，添加更新分隔
                else:
                    f.write("\n---\n\n")
                    f.write(f"## 📝 文档更新 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                # 添加知识文档内容
                formatted_doc = self._format_text_to_markdown(knowledge_doc)
                f.write(formatted_doc)
                f.write("\n\n")
                
                # 添加学习计划
                if learning_plan:
                    f.write("## 📋 学习计划\n\n")
                    formatted_plan = self._format_text_to_markdown(learning_plan)
                    f.write(formatted_plan)
                    f.write("\n\n")
            
            print(f"✅ 知识文档已追加到: {filename}")
            
        except Exception as e:
            print(f"保存文档时出现错误: {e}")
    
    def _format_text_to_markdown(self, text: str) -> str:
        """
        将普通文本格式化为Markdown格式
        
        Args:
            text (str): 原始文本
            
        Returns:
            str: 格式化后的Markdown文本
        """
        if not text:
            return ""
        
        lines = text.split('\n')
        formatted_lines = []
        
        for line in lines:
            line = line.strip()
            if not line:
                formatted_lines.append("")
                continue
            
            # 检测标题行（以##开头或全大写）
            if line.startswith('##') or (line.isupper() and len(line) < 50):
                if not line.startswith('#'):
                    line = "#### " + line
            # 检测列表项
            elif line.startswith(('- ', '• ', '* ', '1. ', '2. ', '3. ', '4. ', '5. ')):
                # 保持原有的列表格式
                pass
            # 检测数字标题
            elif line.startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.', '10.')):
                line = "#### " + line
            # 普通段落
            else:
                # 如果行很短且像标题，加粗
                if len(line) < 100 and ('：' in line or ':' in line) and not line.endswith('。'):
                    line = "**" + line + "**"
            
            formatted_lines.append(line)
        
        return '\n'.join(formatted_lines)
    
    def batch_generate_knowledge(self, scored_mindmap: str):
        """
        批量为不合格项目生成知识文档
        
        Args:
            scored_mindmap (str): 带分数的思维导图
        """
        # 提取不合格项目
        failing_topics = self.extract_failing_topics(scored_mindmap)
        
        if not failing_topics:
            print("🎉 所有技能都已达标，无需生成额外的学习文档！")
            return
        
        print(f"\n📚 批量知识文档生成")
        print("="*60)
        print(f"检测到 {len(failing_topics)} 个需要重点学习的领域")
        
        for i, topic in enumerate(failing_topics, 1):
            print(f"\n[{i}/{len(failing_topics)}] 正在处理: {topic}")
            
            # 询问是否为该主题生成文档
            while True:
                choice = input(f"是否为'{topic}'生成详细知识文档？(y/n/a-全部生成): ").lower().strip()
                if choice in ['y', 'yes', '是']:
                    self.interactive_knowledge_generation(topic)
                    break
                elif choice in ['n', 'no', '否']:
                    print(f"跳过 {topic}")
                    break
                elif choice in ['a', 'all', '全部']:
                    # 为所有剩余主题生成文档
                    for j in range(i-1, len(failing_topics)):
                        current_topic = failing_topics[j]
                        print(f"\n自动生成: {current_topic}")
                        print(f"🔄 正在生成知识文档...")
                        knowledge_doc = self.generate_comprehensive_knowledge_document(current_topic)
                        learning_plan = self.generate_targeted_learning_plan(current_topic)
                        print(f"📖 {current_topic} 知识文档和学习计划已生成")
                        self.save_knowledge_document_to_markdown(current_topic, knowledge_doc, learning_plan)
                    return
                else:
                    print("请输入 y、n 或 a")
        
        print(f"\n✅ 批量知识文档生成完成！")
    
    def get_knowledge_document(self, topic: str) -> Dict:
        """
        获取已生成的知识文档
        
        Args:
            topic (str): 主题
            
        Returns:
            Dict: 知识文档信息
        """
        return self.knowledge_documents.get(topic, {})


def main():
    """主函数 - 演示用法"""
    # 示例带分数的思维导图
    sample_scored_mindmap = """* 人工智能
** 前置基础 (仅供参考)
*** 数学基础
*** 编程基础
** 核心学习内容
*** 机器学习 (60分)
*** 深度学习 (45分)  
*** 自然语言处理 (30分)
** 应用拓展 (仅供参考)
*** 计算机视觉
*** 智能推荐"""
    
    # 创建知识生成器
    generator = KnowledgeGenerator()
    
    print("🎓 智能知识生成系统演示")
    print("="*50)
    
    # 选择模式
    print("请选择使用模式：")
    print("1. 单个主题知识生成")
    print("2. 批量生成（基于评估结果）")
    
    choice = input("请选择 (1/2): ").strip()
    
    if choice == "1":
        topic = input("请输入技术领域: ").strip()
        if topic:
            generator.interactive_knowledge_generation(topic)
    elif choice == "2":
        generator.batch_generate_knowledge(sample_scored_mindmap)
    else:
        print("无效选择")


if __name__ == "__main__":
    main()