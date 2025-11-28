"""Web scraper for D2R website."""

import json
import time
from typing import List, Dict, Any
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

from config import Config


class D2RScraper:
    """Scraper for D2R website data."""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.data = {
            'runewords': [],
            'runes': [],
            'items': []
        }

    def scrape_runewords(self) -> List[Dict[str, Any]]:
        """Scrape runeword information."""
        print("抓取符文之語資料...")

        try:
            response = self.session.get(Config.D2R_RUNEWORDS_URL, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'lxml')

            runewords = []

            # 這裡需要根據實際網站結構調整選擇器
            # 以下是示例代碼，需要實際檢查網站DOM結構
            runeword_items = soup.select('.runeword-item') or soup.select('tr.runeword')

            for item in tqdm(runeword_items, desc="處理符文之語"):
                try:
                    runeword = self._parse_runeword(item)
                    if runeword:
                        runewords.append(runeword)
                except Exception as e:
                    print(f"解析符文之語時發生錯誤: {e}")
                    continue

            self.data['runewords'] = runewords
            print(f"成功抓取 {len(runewords)} 個符文之語")
            return runewords

        except Exception as e:
            print(f"抓取符文之語失敗: {e}")
            return []

    def _parse_runeword(self, item) -> Dict[str, Any]:
        """Parse individual runeword item."""
        # 這裡需要根據實際網站結構實現
        # 以下是示例結構
        return {
            'name': item.select_one('.name')?.text.strip() if item.select_one('.name') else '',
            'runes': [],  # 需要的符文列表
            'item_type': '',  # 適用裝備類型
            'level': 0,  # 等級需求
            'properties': [],  # 屬性列表
            'description': item.get_text(strip=True)
        }

    def scrape_runes(self) -> List[Dict[str, Any]]:
        """Scrape rune information."""
        print("抓取符文資料...")

        try:
            response = self.session.get(Config.D2R_RUNES_URL, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'lxml')

            runes = []
            rune_items = soup.select('.rune-item') or soup.select('tr.rune')

            for item in tqdm(rune_items, desc="處理符文"):
                try:
                    rune = self._parse_rune(item)
                    if rune:
                        runes.append(rune)
                except Exception as e:
                    print(f"解析符文時發生錯誤: {e}")
                    continue

            self.data['runes'] = runes
            print(f"成功抓取 {len(runes)} 個符文")
            return runes

        except Exception as e:
            print(f"抓取符文失敗: {e}")
            return []

    def _parse_rune(self, item) -> Dict[str, Any]:
        """Parse individual rune item."""
        return {
            'name': item.select_one('.name')?.text.strip() if item.select_one('.name') else '',
            'level': 0,
            'properties': [],
            'description': item.get_text(strip=True)
        }

    def save_data(self, filename: str = "d2r_data.json"):
        """Save scraped data to JSON file."""
        filepath = Config.DATA_DIR / filename

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

        print(f"資料已儲存至: {filepath}")

    def scrape_all(self):
        """Scrape all data from D2R website."""
        print("開始抓取 D2R 資料...")

        self.scrape_runewords()
        time.sleep(1)  # 避免請求過快

        self.scrape_runes()
        time.sleep(1)

        # 可以添加更多資料類型
        # self.scrape_items()

        self.save_data()

        total_items = sum(len(v) for v in self.data.values() if isinstance(v, list))
        print(f"\n抓取完成！總共 {total_items} 筆資料")


def main():
    """Main function to run the scraper."""
    scraper = D2RScraper()
    scraper.scrape_all()


if __name__ == "__main__":
    main()
