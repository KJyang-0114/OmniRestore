# 🌀 OmniRestore (Garble-Fixer)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/framework-Flask-lightgrey.svg)](https://flask.palletsprojects.com/)

**OmniRestore** is a lightweight, web-based tool designed to rescue your text files from the "Garbled Text Hell" (Mojibake). Whether it's a legacy BIG5, GBK, or Shift-JIS encoding issue, OmniRestore detects and converts it back to clean, readable UTF-8.

[中文說明](#-中文說明) | [Features](#-features) | [Quick Start](#-quick-start)

---

## ✨ Features
- **Auto-Detection**: Powered by `chardet` to accurately identify source encoding.
- **Web UI**: Clean and intuitive interface for file uploading and instant preview.
- **Universal Support**: Handles common encoding conflicts (UTF-8, GBK, BIG5, Latin-1, etc.).
- **Lightweight**: Zero database required, easy to deploy on Heroku/Vercel/Local.

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/OmniRestore.git
cd OmniRestore
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the application
```bash
python app.py
```
Visit `http://127.0.0.1:5000` in your browser.

---

## 🏮 中文說明
**OmniRestore** 是一個輕量級的網頁工具，專門解決惱人的「亂碼」問題（Mojibake）。
- **自動偵測**：自動識別上傳檔案的原始編碼。
- **即時修復**：支援常見的編碼轉換，如從簡體/繁體中文舊系統轉向通用 UTF-8。
- **簡單易用**：一鍵上傳，直接下載修復後的檔案。

---

## 🛠️ Tech Stack
- **Backend**: Python / Flask
- **Detection**: Chardet
- **Frontend**: HTML5 / CSS3 / Vanilla JS

## 📜 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
