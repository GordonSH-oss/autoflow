"""
AutoFlow 检索系统实战示例
"""
from typing import List, Dict, Any
from dataclasses import dataclass
import json

@dataclass
class SearchConfig:
    """检索配置"""
    use_knowledge_graph: bool = True
    use_query_rewrite: bool = True
    top_k: int = 3
    rerank_top_k: int = 5
    min_score: float = 0.6

class AdvancedRetrieval:
    """高级检索示例"""
    
    def __init__(self, config: SearchConfig):
        self.config = config
        # 在实际系统中，这些会是真实的组件实例
        self.kg_retriever = None  
        self.vector_retriever = None
        self.reranker = None
        self.llm = None
    
    def search(self, query: str, knowledge_base_ids: List[int]) -> Dict[str, Any]:
        """执行高级检索"""
        results = {
            "original_query": query,
            "enhanced_query": None,
            "kg_context": None,
            "retrieved_chunks": [],
            "final_chunks": []
        }
        
        # 1. 知识图谱检索（可选）
        if self.config.use_knowledge_graph:
            kg_results = self._kg_search(query, knowledge_base_ids)
            results["kg_context"] = self._format_kg_context(kg_results)
            
            # 2. 查询重写（可选）
            if self.config.use_query_rewrite:
                enhanced_query = self._rewrite_query(
                    query,
                    kg_context=results["kg_context"]
                )
                results["enhanced_query"] = enhanced_query
                query = enhanced_query
        
        # 3. 向量检索（并行在多个知识库中搜索）
        chunks = []
        for kb_id in knowledge_base_ids:
            kb_chunks = self._vector_search(
                query,
                kb_id,
                top_k=self.config.rerank_top_k
            )
            chunks.extend(kb_chunks)
        
        results["retrieved_chunks"] = chunks
        
        # 4. 重排序
        if len(chunks) > 0:
            reranked_chunks = self._rerank(
                query,
                chunks,
                top_k=self.config.top_k
            )
            results["final_chunks"] = [
                chunk for chunk in reranked_chunks
                if chunk["score"] >= self.config.min_score
            ]
        
        return results
    
    def _kg_search(self, query: str, kb_ids: List[int]) -> List[Dict[str, Any]]:
        """知识图谱检索"""
        # 示例结果
        return [
            {
                "entity": "RAG",
                "type": "技术",
                "relationships": [
                    {"type": "使用", "target": "向量检索"},
                    {"type": "包含", "target": "文档处理"}
                ]
            }
        ]
    
    def _format_kg_context(self, kg_results: List[Dict[str, Any]]) -> str:
        """格式化知识图谱上下文"""
        if not kg_results:
            return ""
            
        context = []
        for item in kg_results:
            context.append(f"实体 '{item['entity']}' ({item['type']})")
            for rel in item["relationships"]:
                context.append(f"- {rel['type']} -> {rel['target']}")
                
        return "\n".join(context)
    
    def _rewrite_query(self, query: str, kg_context: str) -> str:
        """使用知识图谱上下文重写查询"""
        # 在实际系统中，这里会使用 LLM 重写
        if not kg_context:
            return query
            
        return f"{query} (根据知识图谱补充的上下文: {kg_context})"
    
    def _vector_search(
        self,
        query: str,
        kb_id: int,
        top_k: int
    ) -> List[Dict[str, Any]]:
        """向量检索"""
        # 示例结果
        return [
            {
                "text": "RAG 系统通过检索相关文档来增强 LLM 的回答能力...",
                "score": 0.95,
                "metadata": {
                    "source": "intro.md",
                    "kb_id": kb_id
                }
            },
            {
                "text": "向量检索是 RAG 中的核心组件...",
                "score": 0.85,
                "metadata": {
                    "source": "components.md",
                    "kb_id": kb_id
                }
            }
        ]
    
    def _rerank(
        self,
        query: str,
        chunks: List[Dict[str, Any]],
        top_k: int
    ) -> List[Dict[str, Any]]:
        """重排序"""
        # 在实际系统中，这里会使用更强大的模型重新计算相关性
        return sorted(
            chunks,
            key=lambda x: x["score"],
            reverse=True
        )[:top_k]

def demonstrate_advanced_search():
    """演示高级检索流程"""
    # 1. 创建配置
    config = SearchConfig(
        use_knowledge_graph=True,
        use_query_rewrite=True,
        top_k=2,
        rerank_top_k=4,
        min_score=0.6
    )
    
    # 2. 初始化检索器
    retriever = AdvancedRetrieval(config)
    
    # 3. 执行示例查询
    query = "RAG 系统如何处理文档？"
    kb_ids = [1, 2]  # 假设我们要在两个知识库中搜索
    
    print(f"\n执行查询: {query}")
    print("=" * 60)
    
    results = retriever.search(query, kb_ids)
    
    # 4. 展示结果
    print("\n1. 查询处理")
    print("-" * 30)
    print(f"原始查询: {results['original_query']}")
    if results['enhanced_query']:
        print(f"增强查询: {results['enhanced_query']}")
    
    if results['kg_context']:
        print("\n2. 知识图谱上下文")
        print("-" * 30)
        print(results['kg_context'])
    
    print("\n3. 检索结果")
    print("-" * 30)
    for i, chunk in enumerate(results['final_chunks'], 1):
        print(f"\n结果 {i}:")
        print(f"相关度: {chunk['score']:.2f}")
        print(f"来源: {chunk['metadata']['source']}")
        print(f"内容: {chunk['text'][:100]}...")

if __name__ == "__main__":
    print("🔍 AutoFlow 高级检索示例\n")
    demonstrate_advanced_search() 