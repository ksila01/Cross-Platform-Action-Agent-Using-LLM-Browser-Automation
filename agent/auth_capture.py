import argparse
from playwright.sync_api import sync_playwright

URLS = {
    'gmail': 'https://mail.google.com/',
    'outlook': 'https://outlook.office.com/mail/'
}

def main():
    ap = argparse.ArgumentParser(description='Capture Playwright storage_state after manual login')
    ap.add_argument('--provider', choices=['gmail','outlook'], required=True)
    ap.add_argument('--out', required=True, help='Output path for storage_state JSON')
    args = ap.parse_args()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto(URLS[args.provider])
        print("Please complete login in the opened browser window...")
        page.wait_for_load_state('networkidle')
        input("Press Enter here after you see the inbox loaded...")
        context.storage_state(path=args.out)
        print(f"Saved auth state to {args.out}")
        context.close()
        browser.close()

if __name__ == '__main__':
    main()
