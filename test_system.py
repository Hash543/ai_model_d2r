"""Test script to verify the D2R RAG system setup."""

import sys
from pathlib import Path


def check_dependencies():
    """Check if all required dependencies are installed."""
    print("檢查依賴套件...")

    required_packages = [
        'requests',
        'bs4',
        'chromadb',
        'langchain',
        'sentence_transformers',
        'dotenv'
    ]

    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} (未安裝)")
            missing.append(package)

    if missing:
        print(f"\n缺少套件: {', '.join(missing)}")
        print("請執行: pip install -r requirements.txt")
        return False

    print("✓ 所有依賴套件已安裝\n")
    return True


def check_config():
    """Check if configuration is valid."""
    print("檢查配置...")

    try:
        from config import Config

        # Check directories
        if Config.DATA_DIR.exists():
            print(f"  ✓ 資料目錄: {Config.DATA_DIR}")
        else:
            print(f"  ! 資料目錄將被建立: {Config.DATA_DIR}")

        # Check .env file
        if Path('.env').exists():
            print("  ✓ .env 檔案存在")

            # Check API key if using OpenAI
            if Config.LLM_PROVIDER == "openai":
                if Config.OPENAI_API_KEY and Config.OPENAI_API_KEY != "your_api_key_here":
                    print(f"  ✓ OpenAI API Key 已設定")
                else:
                    print("  ! OpenAI API Key 未設定或使用預設值")
                    print("    請在 .env 檔案中設定正確的 OPENAI_API_KEY")
                    return False
            else:
                print(f"  ✓ LLM Provider: {Config.LLM_PROVIDER}")

        else:
            print("  ✗ .env 檔案不存在")
            print("    請複製 .env.example 為 .env 並設定相關參數")
            return False

        print("✓ 配置檢查完成\n")
        return True

    except Exception as e:
        print(f"  ✗ 配置錯誤: {e}\n")
        return False


def check_data():
    """Check if data files exist."""
    print("檢查資料檔案...")

    from config import Config

    data_file = Config.DATA_DIR / "d2r_data.json"

    if data_file.exists():
        import json
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        runewords_count = len(data.get('runewords', []))
        runes_count = len(data.get('runes', []))

        print(f"  ✓ 資料檔案存在: {data_file}")
        print(f"    - 符文之語: {runewords_count} 個")
        print(f"    - 符文: {runes_count} 個")

        if runewords_count == 0 and runes_count == 0:
            print("  ! 資料檔案是空的")
            print("    請執行: python scraper.py 或 python create_sample_data.py")
            return False

        print("✓ 資料檔案檢查完成\n")
        return True

    else:
        print(f"  ✗ 資料檔案不存在: {data_file}")
        print("    請執行以下其中一個命令:")
        print("    - python create_sample_data.py  (建立測試資料)")
        print("    - python scraper.py  (抓取真實資料)")
        return False


def check_vectordb():
    """Check if vector database exists."""
    print("檢查向量資料庫...")

    from config import Config

    chroma_dir = Path(Config.CHROMA_DIR)

    if chroma_dir.exists() and list(chroma_dir.glob('*')):
        print(f"  ✓ 向量資料庫目錄存在: {chroma_dir}")

        try:
            import chromadb
            from chromadb.config import Settings

            client = chromadb.PersistentClient(
                path=Config.CHROMA_DIR,
                settings=Settings(anonymized_telemetry=False)
            )

            try:
                collection = client.get_collection(Config.COLLECTION_NAME)
                count = collection.count()
                print(f"  ✓ 集合存在: {Config.COLLECTION_NAME}")
                print(f"    - 文檔數量: {count}")

                if count == 0:
                    print("  ! 向量資料庫是空的")
                    print("    請執行: python build_vectordb.py")
                    return False

                print("✓ 向量資料庫檢查完成\n")
                return True

            except:
                print(f"  ✗ 集合不存在: {Config.COLLECTION_NAME}")
                print("    請執行: python build_vectordb.py")
                return False

        except Exception as e:
            print(f"  ✗ 無法連接向量資料庫: {e}")
            return False

    else:
        print(f"  ✗ 向量資料庫不存在: {chroma_dir}")
        print("    請執行: python build_vectordb.py")
        return False


def run_test_query():
    """Run a test query."""
    print("執行測試查詢...")

    try:
        from query import D2RQuerySystem

        query_system = D2RQuerySystem()
        test_question = "精神符文之語需要哪些符文？"

        print(f"\n測試問題: {test_question}")
        print("-" * 60)

        response = query_system.query(test_question, k=3, show_sources=False)

        print("回答:")
        print(response)
        print("-" * 60)

        print("\n✓ 測試查詢成功！\n")
        return True

    except Exception as e:
        print(f"  ✗ 測試查詢失敗: {e}\n")
        return False


def main():
    """Run all tests."""
    print("="*60)
    print("  D2R AI Assistant - 系統測試")
    print("="*60)
    print()

    tests = [
        ("依賴套件", check_dependencies),
        ("配置檔案", check_config),
        ("資料檔案", check_data),
        ("向量資料庫", check_vectordb),
    ]

    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"✗ {name} 測試時發生錯誤: {e}\n")
            results.append((name, False))

    # Summary
    print("="*60)
    print("測試結果摘要:")
    print("="*60)

    all_passed = True
    for name, result in results:
        status = "✓ 通過" if result else "✗ 失敗"
        print(f"{status} - {name}")
        if not result:
            all_passed = False

    print("="*60)

    if all_passed:
        print("\n🎉 所有測試通過！系統已就緒。\n")
        print("執行測試查詢...")
        run_test_query()
        print("\n你現在可以:")
        print("  - python interactive.py  (啟動互動式查詢)")
        print("  - python query.py \"你的問題\"  (命令列查詢)")
        return 0
    else:
        print("\n❌ 部分測試失敗，請根據上述提示修正問題。\n")
        print("建議步驟:")
        print("  1. pip install -r requirements.txt")
        print("  2. cp .env.example .env  (然後編輯設定)")
        print("  3. python create_sample_data.py")
        print("  4. python build_vectordb.py")
        print("  5. python test_system.py  (重新測試)")
        return 1


if __name__ == "__main__":
    sys.exit(main())
