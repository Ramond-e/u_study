# 智能学习评估系统

一个基于AI的技能评估和学习指导系统，能够生成思维导图、进行技能评估、提供个性化学习指导和测试。

## 功能特性

- 🗺️ **智能思维导图生成**：根据用户输入的技术领域生成包含上下游知识的结构化思维导图
- 📊 **技能初始评估**：通过自评和费曼学习法评估用户技能掌握程度（可选择跳过或中途退出）
- 🌳 **树形文本可视化**：使用字符绘制清晰的树形结构，彩色标识技能掌握情况
- 📚 **详细知识文档生成**：使用AI生成深度、全面的技术学习资料（3000+字）
- 📋 **个性化学习计划**：针对不同技能水平制定详细的学习路径
- 🎯 **批量多选功能**：支持一次选择多个领域进行学习（如：1,2,5,7）
- 💾 **主题化Markdown文档**：每个主题生成独立的Markdown文件，文件名显示技术内容，便于管理

## 安装依赖

```bash
# 基础依赖
pip install openai python-dotenv

# 阿里云大模型支持
pip install dashscope
```

## 配置说明

### 1. 创建环境配置文件

在项目根目录创建 `.env` 文件：

```
# DeepSeek API 配置（用于思维导图生成和评估）
DEEPSEEK_API_KEY=your_deepseek_api_key_here

# 阿里云大模型 API 配置（用于学习指导）  
DASHSCOPE_API_KEY=your_dashscope_api_key_here
```

### 2. 获取 DeepSeek API Key

1. 访问 [https://platform.deepseek.com/](https://platform.deepseek.com/)
2. 注册并登录账户
3. 在控制台中创建 API Key
4. 将 API Key 复制到 `.env` 文件中的 `DEEPSEEK_API_KEY=` 后面

### 3. 获取阿里云 API Key

1. 访问 [https://dashscope.console.aliyun.com/](https://dashscope.console.aliyun.com/)
2. 登录阿里云账户
3. 开通灵积模型服务DashScope
4. 创建 API Key
5. 将 API Key 复制到 `.env` 文件中的 `DASHSCOPE_API_KEY=` 后面

## 使用方法

### 方式一：运行完整系统

```bash
python main.py
```

### 方式二：多选批量生成知识文档

在选择性生成模式下，支持批量选择：
```
请选择要生成知识文档的领域 (1-10, 0退出, 支持多选如: 1,2,5): 1,3,5,7
```

### 方式三：单独使用各模块

#### 生成思维导图
```python
from mindmap_generator import generate_mindmap

mindmap = generate_mindmap("人工智能")
print(mindmap)
```

#### 初始技能评估
```python
from initial_assessment import InitialAssessment

assessment = InitialAssessment()
scored_mindmap = assessment.run_full_assessment(mindmap)
```

#### 可视化展示
```python
from mindmap_show import MindmapVisualizer

visualizer = MindmapVisualizer()
# 控制台彩色显示
visualizer.display_console_mindmap(scored_mindmap)
# 树形文本格式
visualizer.create_tree_mindmap(scored_mindmap)
```

树形显示效果：
```
前端开发
├── 前置基础 (仅供参考) 📖
│   ├── HTML基础 📖
│   └── CSS基础 📖
├── 核心学习内容
│   ├── 前端框架 (55分) ❌
│   │   ├── React (45分) ❌
│   │   └── Vue.js (60分) ❌
│   └── 构建工具 (85分) ✅
└── 应用拓展 (仅供参考) 📖
```

#### 主题化Markdown文档
每个主题生成独立的文档文件，例如 `knowledge_激光雷达特征提取.md`：
```markdown
# 📚 激光雷达特征提取 - 技术知识文档

这是关于 **激光雷达特征提取** 的详细技术学习资料，由AI生成并持续更新。

**文档创建时间**: 2024-01-15 16:45:30

---

#### 激光雷达特征提取概述
激光雷达特征提取是SLAM系统中的关键技术环节...

#### 核心算法
- 点云预处理
- 特征点检测
- 描述子生成

## 📋 学习计划

#### 学习目标
- 掌握激光雷达数据处理原理
- 理解特征提取的核心算法
- 能够实现基本的特征提取功能
```

#### 知识文档生成
```python
from knowledge_generating import KnowledgeGenerator

knowledge_generator = KnowledgeGenerator()
knowledge_generator.interactive_knowledge_generation("人工智能")
```

## 文件结构

```
├── main.py                    # 主程序入口
├── mindmap_generator.py       # 思维导图生成模块
├── initial_assessment.py      # 初始技能评估模块
├── mindmap_show.py           # 思维导图可视化模块
├── knowledge_generating.py   # 知识文档生成模块
├── .env                      # 环境配置文件（需要自己创建）
├── README.md                 # 说明文档
├── requirements.txt          # 依赖列表
└── 生成的文件/
    ├── knowledge_激光雷达特征提取.md    # 激光雷达相关技术文档
    ├── knowledge_粒子滤波Particle_Filter.md # 粒子滤波算法文档
    ├── knowledge_栅格地图Grid_Map.md    # 地图构建技术文档
    ├── mindmap_tree.txt                # 树形思维导图文件
    └── learning_result_*.txt           # 评估结果文件（可选）
```

## 系统流程

1. **输入学科领域** → 系统生成包含上下游知识的思维导图
2. **初始评估（灵活可控）** → 多种评估模式：
   - 完整评估：自评 + 费曼学习法测试
   - 跳过评估：直接初始化为待学习状态  
   - 中途退出：随时输入 `q` 退出，为剩余主题设置默认分数
3. **可视化展示** → 彩色显示各领域掌握程度（红色待学习，绿色已掌握）
4. **知识文档生成** → 为待学习领域生成详细的技术文档（3000+字）
5. **学习计划制定** → 根据技能水平生成个性化学习路径
6. **主题化文档保存** → 自动保存到 `knowledge_主题名.md`，每个主题独立文档
7. **持续学习** → 用户可随时为任意技术领域生成学习资料，建立专业技术文档库

## 注意事项

- API Key 包含敏感信息，请勿提交到代码仓库
- 确保 API Key 有足够的使用额度
- 首次运行建议从简单领域开始测试
- 在 Windows 上运行请使用 `python` 命令而非 `python3`

## 故障排除

### 常见问题

1. **API 调用失败**
   - 检查网络连接
   - 确认 API Key 正确且有效
   - 查看账户余额是否充足

2. **导入错误**
   - 确认所有依赖已正确安装
   - 检查 Python 版本兼容性

3. **多选输入问题**
   - 支持格式：`1,2,5` 或 `1, 2, 5`（带空格）
   - 无效选择会被自动过滤
   - 单选模式仍然支持：直接输入数字如 `3`

4. **学习计划生成**
   - 系统自动为每个技术领域生成学习计划
   - 无需用户确认，提高使用效率
   - 计划包含学习目标、阶段划分、资源推荐等

5. **评估中途退出**
   - 在任意评估环节输入 `q` 或 `quit` 即可退出
   - 支持确认机制，防止误操作
   - 三种默认分数策略：低分(30)、中等(60)、随机(30-70)
   - 显示评估进度和剩余主题数量

6. **主题化Markdown文档管理**
   - 每个主题生成独立的Markdown文件，如 `knowledge_激光雷达特征提取.md`
   - 文件名直接反映技术主题，便于识别和管理
   - 自动格式化为专业的Markdown格式
   - 包含时间戳、目录结构和分隔线

7. **树形结构显示优化**
   - 修复层级显示错乱问题
   - 正确的 `├── └── │` 字符对齐
   - 清晰的父子关系和同级关系

## 技术支持

如有问题或建议，请查阅相关API文档：
- [DeepSeek API 文档](https://platform.deepseek.com/api-docs)
- [阿里云灵积API 文档](https://help.aliyun.com/zh/model-studio/developer-reference)