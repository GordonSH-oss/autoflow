"""
AutoFlow 高级特性展示 - 对比简单 RAG
"""

# 1. 文档切分策略对比
simple_chunking = """
# 简单切分：固定大小
text_splitter = SentenceSplitter(
    chunk_size=512,
    chunk_overlap=50
)
"""

autoflow_chunking = """
# AutoFlow：支持多种切分策略
class ChunkingMode(Enum):
    GENERAL = "general"      # 通用切分
    ADVANCED = "advanced"    # 高级切分（按文档类型）

# 针对 Markdown 的结构化切分
class MarkdownNodeParser:
    - 保留标题层级
    - 保持章节完整性
    - 动态调整块大小

# 配置示例
chunking_config = {
    "mode": "advanced",
    "rules": {
        "text/plain": {
            "splitter": "sentence_splitter",
            "chunk_size": 1024
        },
        "text/markdown": {
            "splitter": "markdown_node_parser",
            "chunk_size": 2048
        }
    }
}
"""

# 2. 检索策略对比
simple_retrieval = """
# 简单检索：单一向量相似度
retriever = index.as_retriever(similarity_top_k=3)
nodes = retriever.retrieve(question)
"""

autoflow_retrieval = """
# AutoFlow：多层次检索 + 融合
1. 知识图谱检索
   - 实体识别
   - 关系推理
   - 生成图谱上下文

2. 向量检索
   - 多知识库并行
   - 元数据过滤
   - 重排序

3. 查询优化
   - 问题重写
   - 意图分解
   - 上下文增强

# 代码示例
class ChatFlow:
    def _builtin_chat(self):
        # 1. 知识图谱检索
        knowledge_graph, kg_context = self._search_knowledge_graph(question)
        
        # 2. 问题重写
        refined_question = self._refine_user_question(
            question, 
            chat_history, 
            kg_context
        )
        
        # 3. 向量检索
        relevant_chunks = self._search_relevance_chunks(refined_question)
        
        # 4. 生成答案
        response = self._generate_answer(
            refined_question,
            kg_context,
            relevant_chunks
        )
"""

# 3. 生产级特性
production_features = """
AutoFlow 的生产级特性：

1. 异步索引构建
   - Celery 任务队列
   - 增量更新
   - 错误重试

2. 多知识库管理
   - 权限隔离
   - 跨库检索
   - 动态配置

3. 可观测性
   - Langfuse 集成
   - 性能追踪
   - 错误监控

4. 扩展性
   - 插件式 LLM/Embedding
   - 自定义检索器
   - 灵活的 Prompt 模板
"""

# 4. 知识图谱增强
knowledge_graph_enhancement = """
# 实体关系抽取
class SimpleGraphExtractor:
    def extract(self, text: str) -> Tuple[entities, relationships]:
        # 使用 DSPy 程序抽取
        - 识别实体（人物、地点、概念等）
        - 提取关系（属于、位于、相关等）
        - 计算权重和置信度

# 图谱检索
class KnowledgeGraphRetriever:
    def retrieve(self, query: str):
        # 1. 查询相关实体
        entities = self._kg_store.search_entities(query)
        
        # 2. 扩展关系网络
        relationships = self._kg_store.expand_relations(
            entities, 
            depth=2
        )
        
        # 3. 生成结构化上下文
        return self._format_kg_context(entities, relationships)
"""

if __name__ == "__main__":
    print("=== AutoFlow 高级特性 ===")
    print("\n1. 文档切分策略")
    print(autoflow_chunking)
    
    print("\n2. 检索策略")
    print(autoflow_retrieval)
    
    print("\n3. 生产级特性")
    print(production_features)
    
    print("\n4. 知识图谱增强")
    print(knowledge_graph_enhancement) 