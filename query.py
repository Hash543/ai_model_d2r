"""Query interface for the D2R RAG system."""

import sys
import chromadb
from chromadb.config import Settings
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.runnable import RunnablePassthrough
from langchain.schema.output_parser import StrOutputParser

from config import Config


class D2RQuerySystem:
    """RAG query system for D2R knowledge base."""

    def __init__(self):
        """Initialize the query system."""
        Config.validate()

        print("初始化查詢系統...")

        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(
            path=Config.CHROMA_DIR,
            settings=Settings(anonymized_telemetry=False)
        )

        # Get collection
        try:
            self.collection = self.client.get_collection(Config.COLLECTION_NAME)
            count = self.collection.count()
            print(f"已載入向量資料庫，共 {count} 筆文檔")
        except Exception as e:
            raise RuntimeError(
                f"無法載入向量資料庫: {e}\n"
                "請先執行 build_vectordb.py 建立向量資料庫"
            )

        # Initialize embedding model
        self.embeddings = HuggingFaceEmbeddings(
            model_name=Config.EMBEDDING_MODEL,
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )

        # Initialize LLM
        if Config.LLM_PROVIDER == "openai":
            self.llm = ChatOpenAI(
                model="gpt-3.5-turbo",
                temperature=0,
                openai_api_key=Config.OPENAI_API_KEY
            )
        else:
            # For Ollama or other providers
            from langchain_community.llms import Ollama
            self.llm = Ollama(
                base_url=Config.OLLAMA_BASE_URL,
                model=Config.OLLAMA_MODEL
            )

        # Create prompt template
        self.prompt = ChatPromptTemplate.from_template("""
你是一個暗黑破壞神2的專家助手。請根據以下檢索到的資料來回答使用者的問題。

檢索到的相關資料:
{context}

使用者問題: {question}

請用繁體中文回答，並且:
1. 直接回答問題，提供清晰的資訊
2. 如果資料中有具體的數值、名稱或列表，請詳細列出
3. 保持回答簡潔明瞭
4. 如果檢索到的資料不足以回答問題，請誠實說明

回答:
""")

        print("查詢系統已就緒！\n")

    def retrieve(self, query: str, k: int = 5) -> list:
        """Retrieve relevant documents."""
        # Generate query embedding
        query_embedding = self.embeddings.embed_query(query)

        # Search in vector database
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=k
        )

        return results['documents'][0] if results['documents'] else []

    def query(self, question: str, k: int = 5, show_sources: bool = False) -> str:
        """Query the RAG system."""
        print(f"查詢: {question}\n")

        # Retrieve relevant documents
        docs = self.retrieve(question, k=k)

        if not docs:
            return "抱歉，在資料庫中找不到相關資料。"

        if show_sources:
            print("檢索到的相關資料:")
            for i, doc in enumerate(docs, 1):
                print(f"\n--- 來源 {i} ---")
                print(doc[:200] + "..." if len(doc) > 200 else doc)
            print("\n" + "="*50 + "\n")

        # Combine documents
        context = "\n\n---\n\n".join(docs)

        # Create RAG chain
        chain = (
            {
                "context": lambda x: context,
                "question": RunnablePassthrough()
            }
            | self.prompt
            | self.llm
            | StrOutputParser()
        )

        # Get response
        response = chain.invoke(question)

        return response


def main():
    """Main function for command-line query."""
    if len(sys.argv) < 2:
        print("使用方法: python query.py \"你的問題\"")
        print("範例: python query.py \"給我盔甲的符文合成列表\"")
        sys.exit(1)

    question = " ".join(sys.argv[1:])

    try:
        # Initialize query system
        query_system = D2RQuerySystem()

        # Query
        response = query_system.query(question, show_sources=True)

        print("回答:")
        print(response)

    except Exception as e:
        print(f"錯誤: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
