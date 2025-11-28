# 快速開始指南

## 步驟 1: 安裝依賴

```bash
# 建立虛擬環境（建議）
python -m venv venv

# 啟動虛擬環境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安裝依賴
pip install -r requirements.txt
```

## 步驟 2: 設定環境變數

```bash
# 複製環境變數範本
cp .env.example .env

# 編輯 .env 檔案
# 如果使用 OpenAI:
OPENAI_API_KEY=your_api_key_here
LLM_PROVIDER=openai

# 如果使用本地 Ollama:
LLM_PROVIDER=ollama
OLLAMA_MODEL=llama2
```

### 關於 LLM 選擇

**選項 1: OpenAI API（推薦新手）**
- 優點: 設定簡單，回答品質高
- 缺點: 需要付費 API key
- 取得 API Key: https://platform.openai.com/api-keys

**選項 2: Ollama（本地免費）**
- 優點: 完全免費，隱私性高
- 缺點: 需要較好的硬體，中文支援較弱
- 安裝 Ollama: https://ollama.ai/download
- 安裝完後執行: `ollama pull llama2`

## 步驟 3: 抓取資料

```bash
python scraper.py
```

**注意**: 目前 scraper.py 包含網站結構的範例代碼。你需要：
1. 訪問 https://d2r.world/zh-TW/
2. 使用瀏覽器開發者工具檢查網頁結構
3. 修改 `scraper.py` 中的 CSS 選擇器來匹配實際網站結構

或者，你可以先使用測試資料來體驗系統：
```bash
python create_sample_data.py
```

## 步驟 4: 建立向量資料庫

```bash
python build_vectordb.py
```

這個步驟會：
- 處理抓取的資料
- 生成向量嵌入（embeddings）
- 儲存到 ChromaDB 向量資料庫

首次執行時會下載嵌入模型（約 400MB），請耐心等待。

## 步驟 5: 開始查詢

### 方式 1: 命令列查詢

```bash
python query.py "給我盔甲的符文合成列表"
```

### 方式 2: 互動式查詢（推薦）

```bash
python interactive.py
```

然後輸入你的問題，例如：
- "給我盔甲的符文合成列表"
- "哪些符文之語適合近戰角色？"
- "顯示所有低等級可用的符文之語"

## 常見問題

### Q: 安裝依賴時出錯
A: 確保你的 Python 版本是 3.8 或以上。可以嘗試：
```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

### Q: 找不到向量資料庫
A: 請確保已執行 `build_vectordb.py`。檢查是否有 `chroma_db/` 目錄。

### Q: OpenAI API 錯誤
A: 檢查 `.env` 檔案中的 `OPENAI_API_KEY` 是否正確設定。

### Q: 記憶體不足
A: 嵌入模型和向量資料庫需要一定記憶體。可以：
- 減少批次大小（修改 `build_vectordb.py` 中的 `batch_size`）
- 使用較小的嵌入模型

## 下一步

### 改進爬蟲
`scraper.py` 需要根據實際網站結構調整。參考：
- 使用瀏覽器開發者工具（F12）檢查網頁元素
- 修改 `_parse_runeword()` 和 `_parse_rune()` 方法
- 測試爬蟲: `python scraper.py`

### 擴展資料類型
在 `scraper.py` 中添加更多資料類型：
- 物品（items）
- 裝備（equipment）
- 技能（skills）
- 怪物（monsters）

### 優化查詢
在 `query.py` 中調整：
- `k` 參數：控制檢索文檔數量
- prompt template：改進 AI 回答品質
- 添加過濾條件：只查詢特定類型的資料

## 專案結構

```
ai_model_d2r/
├── config.py              # 配置管理
├── scraper.py             # 網頁爬蟲
├── data_processor.py      # 資料處理
├── build_vectordb.py      # 建立向量資料庫
├── query.py               # 查詢介面
├── interactive.py         # 互動式查詢
├── create_sample_data.py  # 建立測試資料
├── requirements.txt       # 依賴套件
├── .env                   # 環境變數（需自行建立）
├── data/                  # 抓取的資料
└── chroma_db/             # 向量資料庫
```
