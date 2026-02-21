# 2FA Verification Tool (Simple TOTP Tool)

這是一個簡單且實用的命令行二階段驗證 (2FA) 工具，能夠幫你儲存金鑰 (Secret Keys) 並隨時生成對應的 6 位數驗證碼 (TOTP)，就像 Google Authenticator 一樣。

## ✨ 特色 (Features)

- **輕量化 (Lightweight)**：僅使用極少的資源，無需安裝龐大的應用程式。
- **本地儲存 (Local Storage)**：所有金鑰都儲存在你電腦的本地 `data.json` 檔案中。
- **簡單直覺 (Easy to Use)**：提供簡單的選單界面，讓你輕鬆管理並查看驗證碼。
- **多平台支援 (Cross-Platform)**：只要能執行 Python 的環境都能運行。

## 🚀 快速開始 (Quick Start)

### 1. 安裝需求 (Prerequisites)

確保你已經安裝了 Python (3.10 或以上版本)。

### 2. 下載並安裝依賴 (Installation)

首先，複製此專案到你的電腦上：

```bash
git clone https://github.com/YourUsername/2FA.git
cd 2FA
```

安裝所需的 Python 套件：

```bash
pip install -r requirements.txt
```

如果你使用 `uv`：

```bash
uv sync
```

### 3. 執行程式 (Usage)

執行主程式：

```bash
python main.py
```

接下來跟隨螢幕上的指示操作即可：
- **查看驗證碼**：即時生成目前所有已儲存金鑰的 2FA 驗證碼。
- **新增金鑰**：輸入服務名稱（如 Google, GitHub）和金鑰字串。

## 📁 檔案結構 (Project Structure)

- `main.py`: 核心程式碼。
- `data.json`: 用於儲存金鑰的資料庫 (自動生成)。
- `requirements.txt`: 專案依賴。

## ⚠️ 安全性提醒 (Security Note)

**請注意！** 此工具目前將金鑰以 **純文字 (Plain Text)** 格式儲存在 `data.json` 中。
- **請確保你的電腦本身有良好的存取權限控管。**
- **不要將包含你的金鑰的 `data.json` 上傳到任何公共平台 (如 GitHub)。**
- 本專案預設已將 `data.json` 加入 `.gitignore` (如果尚未加入，請手動加入)。

## 📝 授權 (License)

本專案採用 [MIT License](LICENSE)。你可以自由使用、修改並散佈此專案。
