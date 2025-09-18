"""
文档切分策略详解 - RAG 系统的基础
"""
from typing import List, Dict
import re

class ChunkingStrategies:
    """展示不同的文档切分策略"""
    
    @staticmethod
    def fixed_size_chunking(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        """
        固定大小切分 - 最简单但可能破坏语义
        
        优点：
        - 实现简单
        - 块大小一致
        
        缺点：
        - 可能在句子中间切断
        - 破坏语义完整性
        """
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start = end - overlap
            
        return chunks
    
    @staticmethod
    def sentence_based_chunking(text: str, max_chunk_size: int = 500) -> List[str]:
        """
        基于句子的切分 - 保持句子完整性
        
        优点：
        - 保持句子完整
        - 语义相对完整
        
        缺点：
        - 块大小不一致
        - 可能有很短的块
        """
        # 简单的句子分割
        sentences = re.split(r'[.!?]+', text)
        
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
                
            # 如果加上这个句子不会超过限制，就加入
            if len(current_chunk) + len(sentence) + 1 <= max_chunk_size:
                if current_chunk:
                    current_chunk += ". "
                current_chunk += sentence
            else:
                # 保存当前块，开始新块
                if current_chunk:
                    chunks.append(current_chunk + ".")
                current_chunk = sentence
        
        if current_chunk:
            chunks.append(current_chunk + ".")
            
        return chunks
    
    @staticmethod
    def semantic_chunking(text: str, model=None) -> List[str]:
        """
        语义切分 - 基于内容相似度（概念示例）
        
        优点：
        - 语义完整性最好
        - 检索效果最佳
        
        缺点：
        - 计算成本高
        - 实现复杂
        """
        # 这里只是示例逻辑
        # 实际实现需要：
        # 1. 计算句子的向量表示
        # 2. 基于相似度阈值进行分组
        # 3. 合并相似的句子成块
        
        return ["语义块1", "语义块2", "语义块3"]
    
    @staticmethod
    def markdown_aware_chunking(markdown_text: str) -> List[Dict[str, str]]:
        """
        Markdown 感知切分 - AutoFlow 的方式
        
        优点：
        - 保持文档结构
        - 包含层级信息
        - 更好的上下文
        
        实现要点：
        - 识别标题层级
        - 保持章节完整
        - 携带元数据
        """
        chunks = []
        current_headers = {}
        current_content = []
        
        lines = markdown_text.split('\n')
        
        for line in lines:
            # 检测标题
            header_match = re.match(r'^(#+)\s+(.+)$', line)
            
            if header_match:
                # 保存之前的内容
                if current_content:
                    chunk = {
                        'content': '\n'.join(current_content),
                        'metadata': current_headers.copy()
                    }
                    chunks.append(chunk)
                    current_content = []
                
                # 更新标题层级
                level = len(header_match.group(1))
                title = header_match.group(2)
                
                # 清除更低层级的标题
                for i in range(level + 1, 7):
                    current_headers.pop(f'h{i}', None)
                
                current_headers[f'h{level}'] = title
            else:
                # 累积内容
                current_content.append(line)
        
        # 保存最后的内容
        if current_content:
            chunk = {
                'content': '\n'.join(current_content),
                'metadata': current_headers.copy()
            }
            chunks.append(chunk)
        
        return chunks


# 实践：AutoFlow 的切分配置
def demonstrate_autoflow_chunking():
    """展示 AutoFlow 如何配置不同的切分策略"""
    
    # 1. 通用模式配置
    general_config = {
        "mode": "general",
        "chunk_size": 1024,
        "chunk_overlap": 200,
        "paragraph_separator": "\n\n"
    }
    
    # 2. 高级模式配置 - 根据文件类型
    advanced_config = {
        "mode": "advanced",
        "rules": {
            "text/plain": {
                "splitter": "sentence_splitter",
                "splitter_options": {
                    "chunk_size": 1024,
                    "chunk_overlap": 200
                }
            },
            "text/markdown": {
                "splitter": "markdown_node_parser",
                "splitter_options": {
                    "chunk_size": 2048,
                    "include_metadata": True
                }
            },
            "application/pdf": {
                "splitter": "pdf_splitter",
                "splitter_options": {
                    "chunk_size": 1000,
                    "extract_images": False
                }
            }
        }
    }
    
    return general_config, advanced_config


# 测试不同策略
if __name__ == "__main__":
    sample_text = """
# RAG 系统介绍

RAG（Retrieval-Augmented Generation）是一种结合了检索和生成的技术。它通过检索相关文档来增强大语言模型的能力。

## 核心组件

### 1. 文档处理
文档处理是 RAG 系统的第一步。需要将原始文档转换为可检索的格式。这包括文本提取、清洗和标准化。

### 2. 索引构建
索引构建涉及将文档切分成块，并为每个块生成向量表示。向量表示能够捕捉文本的语义信息。

## 优势

RAG 系统相比纯 LLM 有以下优势：
- 可以访问最新信息
- 减少幻觉问题
- 支持私有数据
"""
    
    print("=== 固定大小切分 ===")
    fixed_chunks = ChunkingStrategies.fixed_size_chunking(sample_text, chunk_size=200, overlap=20)
    for i, chunk in enumerate(fixed_chunks[:3]):
        print(f"块 {i+1}: {chunk[:50]}...")
    
    print("\n=== 基于句子切分 ===")
    sentence_chunks = ChunkingStrategies.sentence_based_chunking(sample_text, max_chunk_size=200)
    for i, chunk in enumerate(sentence_chunks[:3]):
        print(f"块 {i+1}: {chunk}")
    
    print("\n=== Markdown 感知切分 ===")
    md_chunks = ChunkingStrategies.markdown_aware_chunking(sample_text)
    for i, chunk in enumerate(md_chunks[:3]):
        print(f"块 {i+1}:")
        print(f"  元数据: {chunk['metadata']}")
        print(f"  内容: {chunk['content'][:100]}...")
    
    print("\n=== AutoFlow 配置示例 ===")
    general, advanced = demonstrate_autoflow_chunking()
    print(f"通用配置: {general}")
    print(f"高级配置: {advanced['rules']['text/markdown']}") 