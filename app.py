#!/usr/bin/env python3
"""
Simple Bank AI App
"""

import os

def main():
    print("🏦 Bank AI Yordamchisi")
    print("Veb interfeys ishga tushirish:")
    print("streamlit run ui.py")
    
    if not os.path.exists("bank.db"):
        print("⚠️ Ma'lumotlar bazasi yo'q!")
        print("Avval ishga tushiring: python create_db.py")

if __name__ == "__main__":
    main()