from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/live-cricket-scores/175413/gg-vs-dcp-25th-match-international-league-t20-2026")
    page.wait_for_selector("div.px-4.py-2.justify-between.items-center")
    score = page.inner_text("div.px-4.py-2.justify-between.items-center")
    print(score)
    page.screenshot(path="score.png")
    browser.close()