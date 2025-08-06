# Please install OpenAI SDK first: `pip3 install openai`
# Also install python-dotenv: `pip3 install python-dotenv`

import os
from openai import OpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def get_model_respond(prompt):
    """
    传入提示词，传出模型响应结果
    
    Args:
        prompt (str): 用户输入的提示词
        
    Returns:
        str: 模型的响应结果
    """
    try:
        # 从环境变量获取API密钥
        api_key = os.getenv("DEEPSEEK_API_KEY")
        if not api_key:
            raise ValueError("请在.env文件中设置DEEPSEEK_API_KEY")
        
        # 创建OpenAI客户端
        client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")
        
        # 调用API
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "user", "content": prompt}
            ],
            stream=False
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"调用API时出现错误: {str(e)}"

def generate_mindmap(topic):
    """
    根据用户问题生成思维导图
    
    Args:
        topic (str): 用户想要生成思维导图的主题/领域
        
    Returns:
        str: 生成的思维导图内容
    """
    # 思维导图生成的提示词模板
    system_prompt = """# 角色
你是一位知识架构专家，擅长将技术领域的知识体系进行全面的结构化展示，帮助用户理解知识在整个体系中的位置。

## 技能
### 技能1：生成包含上下游关系的精简思维导图
- **核心主题**：用户提供的技术领域作为核心主题
- **上游知识**：列出1-2个该领域的前置基础知识（标注为"前置基础"，仅供参考，不用于考核）
- **核心学习内容**：3-4个该领域的核心学习方向，每个方向下包含2-3个具体知识点
- **下游应用**：列出1-2个该领域的应用方向（标注为"应用拓展"，仅供参考，不用于考核）
- **知识定位**：通过上下游关系，让用户清楚地了解所学知识在整个技术体系中的位置和作用

## 特殊要求
- **精简化**：整个思维导图保持精简，避免过度展开
- **层级控制**：最多3-4级层次，确保重点突出
- **标注说明**：上游前置知识和下游应用需要特别标注，明确其参考性质
- **核心聚焦**：重点展示用户需要掌握的核心知识点

## 限制
- 仅生成思维导图框架，不添加额外说明
- 控制每个分支的展开程度，避免过于庞大
- 上游和下游各1-2项即可，核心内容3-4个方向
- 使用层级列表形式，结构清晰

## 格式示例
```
* 核心主题
** 前置基础 (仅供参考)
*** 基础知识1
*** 基础知识2
** 核心学习内容
*** 核心方向1
**** 知识点1.1
**** 知识点1.2
*** 核心方向2
**** 知识点2.1
**** 知识点2.2
*** 核心方向3
**** 知识点3.1
**** 知识点3.2
** 应用拓展 (仅供参考)
*** 应用领域1
*** 应用领域2
```

现在请为以下主题生成思维导图：{topic}"""
    
    # 格式化提示词
    formatted_prompt = system_prompt.format(topic=topic)
    
    # 调用模型生成思维导图
    result = get_model_respond(formatted_prompt)
    
    return result