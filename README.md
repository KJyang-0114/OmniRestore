# OmniRestore

**為遇到舊文字檔編碼問題的人，這個 Flask 小工具嘗試辨識 bytes 編碼，並下載 UTF-8 版本。**

> Small text-encoding recovery prototype for converting common legacy encodings to UTF-8.

## 流程

```text
上傳文字檔（最大 2 MiB）
        ↓
chardet 提示候選編碼
        ↓
依序嘗試 UTF-8 / Big5 / GB18030 / Shift-JIS / UTF-16
        ↓
輸出 UTF-8 文字檔
```

## 技術決策與限制

- `chardet` 提供 heuristic，不把偵測結果描述成保證正確。
- 使用 `secure_filename` 處理下載檔名，並限制 request 大小。
- 所有處理都在單次 request 記憶體內完成；沒有資料庫與外部 AI API。
- 這是文字編碼轉換器，不會理解語意，也無法修復已遺失 bytes 的內容。
- 狀態：可執行學習原型；尚未商業化。

## 執行與驗證

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v
python app.py
```

開啟 `http://127.0.0.1:5000`。
