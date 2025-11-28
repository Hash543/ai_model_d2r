"""Interactive query interface for D2R RAG system."""

from query import D2RQuerySystem


def print_banner():
    """Print welcome banner."""
    print("=" * 60)
    print("  暗黑破壞神2 AI 助手")
    print("  輸入你的問題，輸入 'quit' 或 'exit' 離開")
    print("=" * 60)
    print()


def main():
    """Run interactive query session."""
    print_banner()

    try:
        # Initialize query system
        query_system = D2RQuerySystem()

        while True:
            # Get user input
            print("\n" + "-" * 60)
            question = input("\n請輸入你的問題: ").strip()

            if not question:
                continue

            if question.lower() in ['quit', 'exit', '離開', '退出']:
                print("\n再見！")
                break

            # Query
            try:
                response = query_system.query(question, show_sources=False)
                print(f"\n回答:\n{response}")
            except Exception as e:
                print(f"\n查詢時發生錯誤: {e}")

    except KeyboardInterrupt:
        print("\n\n再見！")
    except Exception as e:
        print(f"\n初始化錯誤: {e}")
        print("\n請確認:")
        print("1. 已執行 scraper.py 抓取資料")
        print("2. 已執行 build_vectordb.py 建立向量資料庫")
        print("3. .env 檔案中的設定正確")


if __name__ == "__main__":
    main()
