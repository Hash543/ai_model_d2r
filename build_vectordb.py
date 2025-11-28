"""Build vector database from processed data."""

import chromadb
from chromadb.config import Settings
from langchain_community.embeddings import HuggingFaceEmbeddings
from tqdm import tqdm

from config import Config
from data_processor import DataProcessor


class VectorDBBuilder:
    """Build and manage vector database."""

    def __init__(self):
        """Initialize vector database builder."""
        print("初始化向量資料庫...")

        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(
            path=Config.CHROMA_DIR,
            settings=Settings(
                anonymized_telemetry=False,
                allow_reset=True
            )
        )

        # Initialize embedding model
        print(f"載入嵌入模型: {Config.EMBEDDING_MODEL}")
        self.embeddings = HuggingFaceEmbeddings(
            model_name=Config.EMBEDDING_MODEL,
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )

        # Get or create collection
        self.collection = None

    def create_collection(self, reset: bool = False):
        """Create or get collection."""
        if reset:
            try:
                self.client.delete_collection(Config.COLLECTION_NAME)
                print(f"已刪除舊的集合: {Config.COLLECTION_NAME}")
            except:
                pass

        self.collection = self.client.get_or_create_collection(
            name=Config.COLLECTION_NAME,
            metadata={"description": "D2R game knowledge base"}
        )

        print(f"集合已準備: {Config.COLLECTION_NAME}")

    def add_documents(self, documents: list, metadatas: list, ids: list, batch_size: int = 50):
        """Add documents to the vector database."""
        if not self.collection:
            raise RuntimeError("Collection not created. Call create_collection() first.")

        print(f"\n開始將 {len(documents)} 筆文檔加入向量資料庫...")

        # Process in batches to avoid memory issues
        for i in tqdm(range(0, len(documents), batch_size), desc="處理批次"):
            batch_docs = documents[i:i + batch_size]
            batch_metas = metadatas[i:i + batch_size]
            batch_ids = ids[i:i + batch_size]

            # Generate embeddings
            batch_embeddings = self.embeddings.embed_documents(batch_docs)

            # Add to collection
            self.collection.add(
                documents=batch_docs,
                metadatas=batch_metas,
                ids=batch_ids,
                embeddings=batch_embeddings
            )

        print(f"\n成功添加 {len(documents)} 筆文檔到向量資料庫")

    def get_collection_info(self):
        """Get information about the collection."""
        if not self.collection:
            print("Collection not created yet.")
            return

        count = self.collection.count()
        print(f"\n向量資料庫資訊:")
        print(f"集合名稱: {Config.COLLECTION_NAME}")
        print(f"文檔數量: {count}")
        print(f"儲存路徑: {Config.CHROMA_DIR}")

    def test_query(self, query: str = "盔甲符文"):
        """Test the vector database with a sample query."""
        if not self.collection:
            print("Collection not created yet.")
            return

        print(f"\n測試查詢: '{query}'")

        # Generate query embedding
        query_embedding = self.embeddings.embed_query(query)

        # Search
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=3
        )

        print("\n查詢結果:")
        for i, (doc, meta) in enumerate(zip(results['documents'][0], results['metadatas'][0]), 1):
            print(f"\n--- 結果 {i} ---")
            print(f"類型: {meta.get('type', 'unknown')}")
            print(f"名稱: {meta.get('name', 'unknown')}")
            print(f"內容預覽: {doc[:150]}...")


def main():
    """Main function to build vector database."""
    try:
        # Initialize builder
        builder = VectorDBBuilder()

        # Create collection (set reset=True to rebuild from scratch)
        builder.create_collection(reset=True)

        # Process data
        processor = DataProcessor()
        documents, metadatas, ids = processor.process_all()

        if not documents:
            print("\n警告: 沒有找到要處理的文檔")
            print("請確認:")
            print("1. 已執行 scraper.py 抓取資料")
            print("2. data/d2r_data.json 檔案存在且包含資料")
            return

        # Add documents to vector database
        builder.add_documents(documents, metadatas, ids)

        # Show collection info
        builder.get_collection_info()

        # Test query
        builder.test_query("盔甲符文")

        print("\n向量資料庫建立完成！")

    except FileNotFoundError as e:
        print(f"\n錯誤: {e}")
        print("\n請先執行以下步驟:")
        print("1. python scraper.py  # 抓取資料")
        print("2. python build_vectordb.py  # 建立向量資料庫")

    except Exception as e:
        print(f"\n發生錯誤: {e}")
        raise


if __name__ == "__main__":
    main()
