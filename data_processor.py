"""Data processor for preparing scraped data for vector database."""

import json
from typing import List, Dict, Any
from pathlib import Path

from config import Config


class DataProcessor:
    """Process and prepare data for vector database."""

    def __init__(self, data_file: str = "d2r_data.json"):
        self.data_file = Config.DATA_DIR / data_file
        self.documents = []
        self.metadatas = []
        self.ids = []

    def load_data(self) -> Dict[str, Any]:
        """Load scraped data from JSON file."""
        if not self.data_file.exists():
            raise FileNotFoundError(
                f"資料檔案不存在: {self.data_file}\n"
                "請先執行 scraper.py 來抓取資料"
            )

        with open(self.data_file, 'r', encoding='utf-8') as f:
            return json.load(f)

    def process_runeword(self, runeword: Dict[str, Any], idx: int) -> tuple:
        """Process a runeword into document format."""
        # 創建易於檢索的文本描述
        runes_str = ", ".join(runeword.get('runes', []))
        properties_str = "\n".join(runeword.get('properties', []))

        document = f"""
符文之語: {runeword.get('name', '未知')}
類型: 符文之語
適用裝備: {runeword.get('item_type', '未知')}
需要符文: {runes_str}
等級需求: {runeword.get('level', '未知')}
屬性效果:
{properties_str}

完整描述:
{runeword.get('description', '')}
        """.strip()

        metadata = {
            'type': 'runeword',
            'name': runeword.get('name', ''),
            'item_type': runeword.get('item_type', ''),
            'runes': runes_str,
            'level': runeword.get('level', 0)
        }

        doc_id = f"runeword_{idx}"

        return document, metadata, doc_id

    def process_rune(self, rune: Dict[str, Any], idx: int) -> tuple:
        """Process a rune into document format."""
        properties_str = "\n".join(rune.get('properties', []))

        document = f"""
符文: {rune.get('name', '未知')}
類型: 符文
等級需求: {rune.get('level', '未知')}
屬性效果:
{properties_str}

完整描述:
{rune.get('description', '')}
        """.strip()

        metadata = {
            'type': 'rune',
            'name': rune.get('name', ''),
            'level': rune.get('level', 0)
        }

        doc_id = f"rune_{idx}"

        return document, metadata, doc_id

    def process_all(self) -> tuple[List[str], List[Dict], List[str]]:
        """Process all data into documents."""
        print("處理資料中...")

        data = self.load_data()

        # Process runewords
        runewords = data.get('runewords', [])
        for idx, runeword in enumerate(runewords):
            doc, meta, doc_id = self.process_runeword(runeword, idx)
            self.documents.append(doc)
            self.metadatas.append(meta)
            self.ids.append(doc_id)

        print(f"處理了 {len(runewords)} 個符文之語")

        # Process runes
        runes = data.get('runes', [])
        for idx, rune in enumerate(runes):
            doc, meta, doc_id = self.process_rune(rune, idx)
            self.documents.append(doc)
            self.metadatas.append(meta)
            self.ids.append(doc_id)

        print(f"處理了 {len(runes)} 個符文")

        # 可以添加更多資料類型處理

        total = len(self.documents)
        print(f"總共處理了 {total} 筆文檔")

        return self.documents, self.metadatas, self.ids


def main():
    """Test data processor."""
    processor = DataProcessor()
    docs, metas, ids = processor.process_all()

    print(f"\n範例文檔:")
    if docs:
        print(docs[0][:200] + "...")


if __name__ == "__main__":
    main()
