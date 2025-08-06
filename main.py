# -*- coding: utf-8 -*-

import os
import sys
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 导入自定义模块
try:
    from mindmap_generator import generate_mindmap
    from initial_assessment import InitialAssessment
    from mindmap_show import MindmapVisualizer
    from knowledge_generating import KnowledgeGenerator
except ImportError as e:
    print(f"模块导入错误: {e}")
    print("请确保所有必需的文件都在同一目录下")
    sys.exit(1)

class SmartLearningSystem:
    """智能学习评估系统主程序"""
    
    def __init__(self):
        self.current_mindmap = ""
        self.scored_mindmap = ""
        self.assessment = InitialAssessment()
        self.visualizer = MindmapVisualizer()
        self.knowledge_generator = KnowledgeGenerator()
        
    def check_environment(self) -> bool:
        """检查环境配置"""
        print("🔧 检查环境配置...")
        
        # 检查DeepSeek API Key
        deepseek_key = os.getenv("DEEPSEEK_API_KEY")
        if not deepseek_key:
            print("❌ 未找到 DEEPSEEK_API_KEY")
            print("请在 .env 文件中设置 DEEPSEEK_API_KEY")
            return False
        else:
            print("✅ DeepSeek API Key 已配置")
        
        # 检查阿里云API Key
        dashscope_key = os.getenv("DASHSCOPE_API_KEY")
        if not dashscope_key:
            print("⚠️ 未找到 DASHSCOPE_API_KEY")
            print("学习指导功能将无法使用，但可以进行思维导图生成和初始评估")
        else:
            print("✅ 阿里云 API Key 已配置")
        
        return True
    
    def display_welcome(self):
        """显示欢迎界面"""
        print("\n" + "="*60)
        print("🎓 智能学习评估系统")
        print("="*60)
        print("功能特性：")
        print("• 🗺️  智能思维导图生成（包含上下游知识架构）")
        print("• 📊 技能初始评估（可选择跳过，直接进入学习）")
        print("• 🎨 可视化技能展示（红绿标识掌握程度）")
        print("• 📚 详细知识文档生成（AI生成深度学习资料）")
        print("• 📋 个性化学习计划制定")
        print("• 💾 学习资料保存和管理")
        print("="*60)
    
    def get_learning_topic(self) -> str:
        """获取用户想要学习的主题"""
        print("\n📚 请输入您想要学习和评估的技术领域：")
        print("例如：人工智能、Web开发、数据科学、云计算等")
        
        while True:
            topic = input("\n您的选择: ").strip()
            if topic:
                return topic
            else:
                print("请输入有效的技术领域")
    
    def generate_mindmap_step(self, topic: str) -> bool:
        """生成思维导图步骤"""
        print(f"\n🗺️ 正在为 '{topic}' 生成思维导图...")
        
        try:
            self.current_mindmap = generate_mindmap(topic)
            
            if "调用API时出现错误" in self.current_mindmap:
                print("❌ 思维导图生成失败:")
                print(self.current_mindmap)
                return False
            
            print("✅ 思维导图生成成功！")
            print("\n" + "="*50)
            print("生成的思维导图：")
            print("="*50)
            print(self.current_mindmap)
            print("="*50)
            
            return True
            
        except Exception as e:
            print(f"❌ 生成思维导图时出现错误: {e}")
            return False
    
    def initial_assessment_step(self) -> bool:
        """初始评估步骤"""
        print(f"\n📊 开始初始技能评估...")
        
        try:
            # 运行评估
            self.scored_mindmap = self.assessment.run_full_assessment(self.current_mindmap)
            
            if not self.scored_mindmap:
                print("❌ 初始评估失败")
                return False
            
            print("✅ 初始评估完成！")
            return True
            
        except Exception as e:
            print(f"❌ 初始评估时出现错误: {e}")
            return False
    
    def visualization_step(self):
        """可视化展示步骤"""
        print(f"\n🎨 展示技能掌握情况...")
        
        try:
            # 显示控制台版本的可视化
            self.visualizer.display_console_mindmap(self.scored_mindmap)
            
            # 生成树形文本版本
            self.visualizer.create_tree_mindmap(self.scored_mindmap)
            
        except Exception as e:
            print(f"❌ 可视化展示时出现错误: {e}")
    
    def knowledge_generation_step(self) -> bool:
        """知识文档生成步骤"""
        print(f"\n📚 开始知识文档生成阶段...")
        
        # 检查是否有不合格项目
        failing_topics = self.knowledge_generator.extract_failing_topics(self.scored_mindmap)
        
        if not failing_topics:
            print("🎉 恭喜！所有技能都已达到合格标准！")
            # 询问是否还要生成知识文档
            choice = input("是否要为已掌握的技能生成详细知识文档？(y/n): ").lower().strip()
            if choice != 'y':
                return True
        else:
            print(f"发现 {len(failing_topics)} 个需要重点学习的领域")
        
        # 询问是否进行知识文档生成
        generate_choice = input("是否开始生成详细学习资料？(y/n): ").lower().strip()
        if generate_choice != 'y':
            print("跳过知识文档生成阶段")
            return True
        
        try:
            # 选择生成模式
            print("\n📋 选择生成模式：")
            print("1. 批量生成（为所有待学习领域生成文档）")
            print("2. 选择性生成（逐个选择要生成的领域）")
            
            mode_choice = input("请选择模式 (1/2): ").strip()
            
            if mode_choice == "1":
                # 批量生成
                self.knowledge_generator.batch_generate_knowledge(self.scored_mindmap)
            elif mode_choice == "2":
                # 选择性生成
                if failing_topics:
                    print(f"\n需要重点学习的领域：")
                    for i, topic in enumerate(failing_topics, 1):
                        print(f"{i}. {topic}")
                    
                    while True:
                        try:
                            choice = input(f"\n请选择要生成知识文档的领域 (1-{len(failing_topics)}, 0退出, 支持多选如: 1,2,5): ").strip()
                            if choice == "0":
                                break
                            
                            # 支持多选：解析逗号分隔的数字
                            if ',' in choice:
                                try:
                                    indices = [int(x.strip()) - 1 for x in choice.split(',') if x.strip()]
                                    valid_indices = [i for i in indices if 0 <= i < len(failing_topics)]
                                    
                                    if not valid_indices:
                                        print(f"请输入1到{len(failing_topics)}之间的有效数字")
                                        continue
                                    
                                    print(f"\n🎯 将为 {len(valid_indices)} 个领域生成知识文档...")
                                    
                                    for i, index in enumerate(valid_indices, 1):
                                        selected_topic = failing_topics[index]
                                        print(f"\n[{i}/{len(valid_indices)}] 正在处理: {selected_topic}")
                                        self.knowledge_generator.interactive_knowledge_generation(selected_topic)
                                    
                                    print(f"\n🎉 批量知识文档生成完成！共处理了 {len(valid_indices)} 个领域")
                                    break
                                    
                                except ValueError:
                                    print("输入格式错误，请使用逗号分隔的数字，如: 1,2,5")
                                    continue
                            else:
                                # 单选模式
                                index = int(choice) - 1
                                if 0 <= index < len(failing_topics):
                                    selected_topic = failing_topics[index]
                                    self.knowledge_generator.interactive_knowledge_generation(selected_topic)
                                else:
                                    print(f"请输入1到{len(failing_topics)}之间的数字")
                        except ValueError:
                            print("请输入有效的数字或用逗号分隔的数字组合")
                else:
                    topic = input("请输入要生成知识文档的技术领域: ").strip()
                    if topic:
                        self.knowledge_generator.interactive_knowledge_generation(topic)
            else:
                print("无效选择，跳过")
                return True
            
            print("✅ 知识文档生成完成！")
            return True
                
        except Exception as e:
            print(f"❌ 知识文档生成时出现错误: {e}")
            return False
    
    def save_results(self, topic: str):
        """保存结果"""
        try:
            # 生成文件名
            safe_topic = "".join(c for c in topic if c.isalnum() or c in (' ', '-', '_')).strip()
            filename = f"learning_result_{safe_topic.replace(' ', '_')}.txt"
            
            # 保存内容
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"智能学习评估系统 - 评估结果\n")
                f.write(f"="*50 + "\n")
                f.write(f"学习领域: {topic}\n")
                f.write(f"评估时间: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                f.write("原始思维导图:\n")
                f.write("-"*30 + "\n")
                f.write(self.current_mindmap + "\n\n")
                
                f.write("最终评估结果:\n")
                f.write("-"*30 + "\n")
                f.write(self.scored_mindmap + "\n")
            
            print(f"✅ 评估结果已保存到: {filename}")
            
        except Exception as e:
            print(f"保存结果时出现错误: {e}")
    
    def run_complete_workflow(self):
        """运行完整工作流程"""
        # 显示欢迎界面  
        self.display_welcome()
        
        # 检查环境
        if not self.check_environment():
            print("\n请参考 README.md 文件配置环境后重新运行")
            return
        
        try:
            # 1. 获取学习主题
            topic = self.get_learning_topic()
            
            # 2. 生成思维导图
            if not self.generate_mindmap_step(topic):
                print("❌ 思维导图生成失败，程序退出")
                return
            
            # 3. 初始评估
            if not self.initial_assessment_step():
                print("❌ 初始评估失败，程序退出")
                return
            
            # 4. 可视化展示
            self.visualization_step()
            
            # 5. 知识文档生成
            self.knowledge_generation_step()
            
            # 6. 保存结果
            save_choice = input("\n是否保存评估结果到文件？(y/n): ").lower().strip()
            if save_choice == 'y':
                self.save_results(topic)
            
            # 完成
            print(f"\n🎉 学习评估流程完成！")
            print("感谢使用智能学习评估系统！")
            
        except KeyboardInterrupt:
            print(f"\n\n用户中断程序执行")
        except Exception as e:
            print(f"\n❌ 程序运行时出现错误: {e}")
            print("请检查配置和网络连接")
    
    def run_interactive_mode(self):
        """运行交互模式"""
        while True:
            print(f"\n📋 选择功能：")
            print("1. 完整学习评估流程")
            print("2. 仅生成思维导图")
            print("3. 仅初始评估 (需要先生成思维导图)")
            print("4. 仅可视化展示 (需要先完成评估)")
            print("5. 仅知识文档生成 (需要先完成评估)")
            print("6. 直接生成知识文档 (无需评估)")
            print("0. 退出程序")
            
            choice = input("\n请选择 (0-6): ").strip()
            
            if choice == '0':
                print("感谢使用！再见！")
                break
            elif choice == '1':
                self.run_complete_workflow()
            elif choice == '2':
                topic = self.get_learning_topic()
                self.generate_mindmap_step(topic)
            elif choice == '3':
                if not self.current_mindmap:
                    print("请先生成思维导图")
                    continue
                self.initial_assessment_step()
            elif choice == '4':
                if not self.scored_mindmap:
                    print("请先完成初始评估")
                    continue
                self.visualization_step()
            elif choice == '5':
                if not self.scored_mindmap:
                    print("请先完成初始评估")
                    continue
                self.knowledge_generation_step()
            elif choice == '6':
                topic = self.get_learning_topic()
                self.knowledge_generator.interactive_knowledge_generation(topic)
            else:
                print("无效选择，请重新输入")


def main():
    """主函数"""
    system = SmartLearningSystem()
    
    # 检查命令行参数
    if len(sys.argv) > 1:
        if sys.argv[1] == '--interactive':
            system.run_interactive_mode()
        elif sys.argv[1] == '--help':
            print("使用方法:")
            print("python main.py                # 运行完整流程")
            print("python main.py --interactive  # 运行交互模式")
            print("python main.py --help         # 显示帮助")
        else:
            print("未知参数，使用 --help 查看帮助")
    else:
        # 默认运行完整流程
        system.run_complete_workflow()


if __name__ == "__main__":
    main()