# OmniRestore

Flask 文字編碼轉換工具。上傳舊文字檔後，嘗試辨識編碼並輸出 UTF-8 檔案。

## 處理流程

```text
上傳文字檔（最大 2 MiB）
  → chardet 提供候選編碼
  → 依序嘗試常見編碼
  → 轉成 UTF-8
  → 下載轉換後檔案
```

支援候選包含 UTF-8、Big5、GB18030、Shift-JIS 與 UTF-16。

## 技術架構

| 模組 | 技術 | 用途 |
|---|---|---|
| Web | Flask | 上傳、錯誤回覆與下載 |
| Detection | chardet | 提供候選編碼 |
| Decode | Python codecs | 逐一嘗試可解碼格式 |
| Filename | Werkzeug | 清理下載檔名 |

## 本機執行

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

開啟 `http://127.0.0.1:5000`。

## 測試

```bash
python -m unittest discover -s tests -v
```

## 限制

- 編碼偵測屬於 heuristic，短文字或混合編碼可能判斷錯誤。
- 只能轉換仍保有原始 bytes 的文字，無法補回已遺失內容。
- 檔案在單次 request 的記憶體內處理，不適合大型檔案。

