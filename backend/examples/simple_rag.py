"""
最简 RAG 系统示例 - 理解核心概念
"""
import logging
from typing import List
from llama_index.core import Document, VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.llms.openai import OpenAI

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SimpleRAG:
    """最简单的 RAG 实现"""
    
    def __init__(self, api_key: str):
        # 1. 初始化 Embedding 模型
        self.embed_model = OpenAIEmbedding(api_key=api_key)
        
        # 2. 初始化 LLM
        self.llm = OpenAI(api_key=api_key, model="gpt-3.5-turbo")
        
        # 3. 初始化文本切分器
        self.text_splitter = SentenceSplitter(
            chunk_size=512,    # 每个块的大小
            chunk_overlap=50   # 块之间的重叠
        )
        
        # 4. 索引（内存存储）
        self.index = None
        
    def build_index(self, texts: List[str]):
        """构建索引 - 对应离线流程"""
        logger.info("开始构建索引...")
        
        # 创建文档对象
        documents = [Document(text=text) for text in texts]
        
        # 创建索引
        self.index = VectorStoreIndex.from_documents(
            documents,
            embed_model=self.embed_model,
            transformations=[self.text_splitter],
            show_progress=True
        )
        
        logger.info(f"索引构建完成，共处理 {len(documents)} 个文档")
        
    def query(self, question: str, top_k: int = 3) -> str:
        """查询 - 对应在线流程"""
        if not self.index:
            return "请先构建索引"
            
        logger.info(f"查询问题: {question}")
        
        # 1. 检索相关文档
        retriever = self.index.as_retriever(
            similarity_top_k=top_k
        )
        nodes = retriever.retrieve(question)
        
        # 2. 构建上下文
        context = "\n\n".join([
            f"[文档 {i+1}]\n{node.node.text}" 
            for i, node in enumerate(nodes)
        ])
        
        # 3. 构建 Prompt
        prompt = f"""基于以下文档内容回答问题。如果文档中没有相关信息，请说"我无法根据提供的文档回答这个问题"。

相关文档：
{context}

问题：{question}

回答："""
        
        # 4. 生成答案
        response = self.llm.complete(prompt)
        
        logger.info(f"生成答案完成")
        return response.text

# 使用示例
if __name__ == "__main__":
    # 准备一些示例文档
    documents = [
        "RAG（Retrieval-Augmented Generation）是一种结合检索和生成的技术，通过检索相关文档来增强大语言模型的能力。",
        "向量数据库用于存储文本的向量表示，支持基于语义相似度的快速检索。常见的向量数据库包括 Pinecone、Weaviate 和 Chroma。",
        "文本切分是 RAG 系统的重要步骤，需要将长文档切分成适当大小的块，以便于检索和处理。切分时要考虑语义完整性。",
        "Embedding 是将文本转换为向量表示的过程。好的 Embedding 模型能够捕捉文本的语义信息，使得语义相似的文本在向量空间中距离较近。"
    ]
    
    # 初始化 RAG 系统
    rag = SimpleRAG(api_key="your-api-key")
    
    # 构建索引
    rag.build_index(documents)
    
    # 测试查询
    questions = [
        "什么是 RAG？",
        "向量数据库有哪些？",
        "为什么要进行文本切分？"
    ]
    
    for q in questions:
        print(f"\n问题: {q}")
        answer = rag.query(q)
        print(f"答案: {answer}") 