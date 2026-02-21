import json
import os
import pyotp
import time
from pathlib import Path

DATA_FILE = "data.json"

def load_data():
    """Load keys from the data file."""
    if not os.path.exists(DATA_FILE):
        return {"data": []}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {"data": []}

def save_data(data):
    """Save keys to the data file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def list_codes(data):
    """Display all stored 2FA codes."""
    if not data.get("data"):
        print("\n[!] 您尚未儲存任何金鑰。")
        return

    print("\n--- 目前的驗證碼 ---")
    for item in data["data"]:
        try:
            totp = pyotp.TOTP(item["key"])
            print(f"{item['name']}: {totp.now()}")
        except Exception as e:
            print(f"{item['name']}: [錯誤] 無法生成驗證碼 ({e})")
    print("-------------------\n")

def add_key(data):
    """Add a new key to the data."""
    key = input("請輸入您所獲得的金鑰 (Secret Key): ").strip().replace(" ", "")
    if not key:
        print("[!] 金鑰不能為空。")
        return

    name = input("請輸入這個金鑰的名稱 (例如: Google, GitHub): ").strip()
    if not name:
        name = "未命名"

    # 驗證金鑰是否有效
    try:
        pyotp.TOTP(key).now()
    except Exception:
        print("[!] 無效的金鑰格式，請重新確認。")
        return

    data["data"].append({"name": name, "key": key})
    save_data(data)
    print(f"[+] 已成功儲存 {name} 的金鑰。")

def main():
    data = load_data()
    
    while True:
        print("\n=== 2FA 驗證碼工具 ===")
        print("1. 查看所有驗證碼")
        print("2. 新增金鑰")
        print("3. 離開")
        
        choice = input("請選擇操作 (1/2/3): ").strip()

        if choice == "1":
            list_codes(data)
        elif choice == "2":
            add_key(data)
        elif choice == "3":
            print("再見！")
            break
        else:
            print("[!] 無效的選擇，請重新輸入。")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n程式已終止。")
    except Exception as e:
        print(f"\n[!] 發生非預期錯誤: {e}")
