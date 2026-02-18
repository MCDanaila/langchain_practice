import os
import sys
from dotenv import load_dotenv

def check_setup():
    print("Checking setup...")
    
    # Check .env
    if not os.path.exists(".env"):
        print("FAIL: .env file not found.")
        return
    
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        print("FAIL: OPENAI_API_KEY not found in .env.")
    else:
        print("PASS: OPENAI_API_KEY found.")

    # Check imports
    try:
        import langchain
        import langchain_openai
        import langchain_community
        import langchain_chroma
        import pypdf
        import bs4
        print("PASS: All required packages imported successfully.")
    except ImportError as e:
        print(f"FAIL: ImportError - {e}")
        print("Please run: pip install -r requirements.txt")

if __name__ == "__main__":
    check_setup()
