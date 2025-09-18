"""
AutoFlow 切分策略实战演示
"""
from typing import List, Dict
import json

def demonstrate_autoflow_chunking_config():
    """展示实际的 AutoFlow 切分配置"""
    
    # 1. 通用模式配置 - 适合快速开始
    general_config = {
        "mode": "general",
        "chunk_size": 1024,      # Token 数量
        "chunk_overlap": 200,     # 重叠部分，保证上下文连续性
        "paragraph_separator": "\n\n"  # 段落分隔符
    }
    
    # 2. 高级模式配置 - 精细化控制
    advanced_config = {
        "mode": "advanced",
        "rules": {
            # 纯文本文档
            "text/plain": {
                "splitter": "sentence_splitter",
                "splitter_options": {
                    "chunk_size": 1024,
                    "chunk_overlap": 200,
                    "paragraph_separator": "\n\n"
                }
            },
            # Markdown 文档 - 特殊处理
            "text/markdown": {
                "splitter": "markdown_node_parser", 
                "splitter_options": {
                    "chunk_size": 2048,  # Markdown 可以更大，因为有结构
                    "chunk_header_level": 2  # 按二级标题切分
                }
            },
            # PDF 文档
            "application/pdf": {
                "splitter": "sentence_splitter",
                "splitter_options": {
                    "chunk_size": 800,
                    "chunk_overlap": 100
                }
            }
        }
    }
    
    return general_config, advanced_config


def explain_markdown_chunking_process():
    """解释 Markdown 切分的核心流程"""
    
    sample_markdown = """# AutoFlow 使用指南

## 1. 简介

AutoFlow 是一个先进的 RAG 系统，提供了强大的文档处理能力。

### 1.1 核心特性

- 智能文档切分
- 多知识库管理
- 知识图谱增强

### 1.2 适用场景

适用于企业知识管理、智能客服等场景。

## 2. 快速开始

### 2.1 安装

```bash
pip install autoflow
```

### 2.2 基本使用

创建知识库并上传文档...

## 3. 高级功能

### 3.1 自定义切分策略

可以根据文档类型配置不同的切分参数...
"""
    
    print("=== Markdown 切分过程 ===\n")
    
    # 模拟 AutoFlow 的处理过程
    chunks = []
    
    # 假设按二级标题切分
    chunk_1 = {
        "text": """# AutoFlow 使用指南

## 1. 简介

AutoFlow 是一个先进的 RAG 系统，提供了强大的文档处理能力。

### 1.1 核心特性

- 智能文档切分
- 多知识库管理
- 知识图谱增强

### 1.2 适用场景

适用于企业知识管理、智能客服等场景。""",
        "metadata": {
            "Header_1": "AutoFlow 使用指南",
            "Header_2": "1. 简介",
            "Header_Level": 2,
            "document_id": 123,
            "chunk_index": 0
        }
    }
    
    chunk_2 = {
        "text": """# AutoFlow 使用指南

## 2. 快速开始

### 2.1 安装

```bash
pip install autoflow
```

### 2.2 基本使用

创建知识库并上传文档...""",
        "metadata": {
            "Header_1": "AutoFlow 使用指南", 
            "Header_2": "2. 快速开始",
            "Header_Level": 2,
            "document_id": 123,
            "chunk_index": 1
        }
    }
    
    chunks = [chunk_1, chunk_2]
    
    for i, chunk in enumerate(chunks):
        print(f"块 {i+1}:")
        print(f"文本预览: {chunk['text'][:100]}...")
        print(f"元数据: {json.dumps(chunk['metadata'], indent=2, ensure_ascii=False)}")
        print("-" * 50)
    
    return chunks


def explain_chunking_benefits():
    """解释 AutoFlow 切分策略的优势"""
    
    benefits = """
AutoFlow 切分策略的优势：

1. **保持语义完整性**
   - 不会在句子中间切断
   - Markdown 按章节结构切分
   - 保留必要的上下文信息

2. **灵活的配置**
   - 可针对不同文档类型优化
   - 支持动态调整块大小
   - 可配置重叠区域

3. **元数据增强**
   - 保留文档结构信息
   - 记录章节层级关系
   - 便于检索时的精确定位

4. **生产环境优化**
   - 支持大规模文档处理
   - 异步处理提高效率
   - 错误重试机制

5. **检索效果提升**
   - 更准确的语义匹配
   - 支持结构化查询
   - 便于重排序和过滤
    """
    
    return benefits


def compare_with_simple_chunking():
    """对比简单切分和 AutoFlow 切分"""
    
    text = "RAG系统需要将文档切分成合适的块。切分策略直接影响检索效果。AutoFlow提供了智能的切分方案。"
    
    print("=== 切分策略对比 ===\n")
    
    # 简单固定大小切分
    print("1. 简单固定大小切分（每30个字符）:")
    simple_chunks = []
    for i in range(0, len(text), 30):
        simple_chunks.append(text[i:i+30])
    for i, chunk in enumerate(simple_chunks):
        print(f"   块{i+1}: {chunk}")
    
    print("\n问题：可能在词语中间切断，破坏语义")
    
    # AutoFlow 句子感知切分
    print("\n2. AutoFlow 句子感知切分:")
    sentences = text.split("。")
    autoflow_chunks = []
    current_chunk = ""
    
    for sentence in sentences:
        if sentence:
            if len(current_chunk) + len(sentence) <= 40:
                current_chunk += sentence + "。"
            else:
                if current_chunk:
                    autoflow_chunks.append(current_chunk)
                current_chunk = sentence + "。"
    
    if current_chunk:
        autoflow_chunks.append(current_chunk)
    
    for i, chunk in enumerate(autoflow_chunks):
        print(f"   块{i+1}: {chunk}")
    
    print("\n优势：保持句子完整，语义连贯")


# 主程序
if __name__ == "__main__":
    print("🔍 AutoFlow 切分策略详解\n")
    
    # 1. 展示配置
    print("1. 配置示例")
    print("=" * 60)
    general, advanced = demonstrate_autoflow_chunking_config()
    print("通用模式配置:")
    print(json.dumps(general, indent=2, ensure_ascii=False))
    print("\n高级模式配置（Markdown 部分）:")
    print(json.dumps(advanced["rules"]["text/markdown"], indent=2, ensure_ascii=False))
    
    # 2. Markdown 切分演示
    print("\n\n2. Markdown 切分演示")
    print("=" * 60)
    explain_markdown_chunking_process()
    
    # 3. 对比演示
    print("\n\n3. 切分策略对比")
    print("=" * 60)
    compare_with_simple_chunking()
    
    # 4. 优势说明
    print("\n\n4. AutoFlow 切分策略的优势")
    print("=" * 60)
    print(explain_chunking_benefits()) 