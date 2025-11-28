# D2R AI Assistant

一個基於 RAG (Retrieval-Augmented Generation) 的暗黑破壞神2資料查詢系統。

## 功能

- 從 https://d2r.world/zh-TW/ 自動抓取遊戲資料
- 使用向量資料庫儲存和檢索資料
- 支援自然語言查詢（例如："給我盔甲的符文合成列表"）
- 可選擇使用 OpenAI API 或本地 LLM (Ollama)

## 安裝

1. 創建虛擬環境：
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

2. 安裝依賴：
```bash
pip install -r requirements.txt
```

3. 設定環境變數：
```bash
cp .env.example .env
# 編輯 .env 檔案，填入你的 API 金鑰
```

## 使用方法

### 1. 抓取資料
```bash
python scraper.py
```

### 2. 建立向量資料庫
```bash
python build_vectordb.py
```

### 3. 查詢資料
```bash
python query.py "給我盔甲的符文合成列表"
```

或使用互動模式：
```bash
python interactive.py
```

## 專案結構

```
ai_model_d2r/
├── scraper.py          # 網頁爬蟲
├── data_processor.py   # 資料處理
├── build_vectordb.py   # 建立向量資料庫
├── query.py            # 查詢介面
├── interactive.py      # 互動式查詢
├── config.py           # 配置管理
└── requirements.txt    # 依賴套件
```

## 技術棧

- **爬蟲**: BeautifulSoup4
- **RAG框架**: LangChain
- **向量資料庫**: ChromaDB
- **嵌入模型**: Sentence Transformers
- **LLM**: OpenAI API 或 Ollama (本地)
