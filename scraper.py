from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import pandas as pd
import time
import re

# ---- Setup Chrome ----
options = Options()
options.add_argument("--start-maximized")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

BASE_COMMUNITY = "https://airheads.hpe.com/community-home/digestviewer?CommunityKey=867d34a4-1e6a-4b9a-9349-df7b4c84b3cb&tab=digestviewer&pageindex={page}"

# ---- Helper: Clean content text ----
def clean_content(text):
    text = re.sub(r'^\d+\.', '', text)               # Remove leading numbers like "1."
    text = re.sub(r'Kudos.*?Reply', '', text)          # Remove Kudos...Reply noise
    text = re.sub(r'Reply Privately.*', '', text)      # Remove Reply Privately...
    text = re.sub(r'Posted\s+\w+.*?ago', '', text)     # Remove "Posted X days ago"
    text = re.sub(r'\s+', ' ', text)                   # Collapse whitespace
    return text.strip()

# ---- Helper: Clean title text ----
def clean_title(text):
    text = re.sub(r'Jump to.*', '', text)              # Remove "Jump toBest Answer"
    return text.strip()

# ========================================
# STEP 1: Collect all discussion links
# ========================================
print("=" * 50)
print("STEP 1: Collecting discussion links...")
print("=" * 50)

all_discussions = []

for page in range(1, 11):  # scrape up to 10 pages
    print(f"\nScraping page {page}...")
    driver.get(BASE_COMMUNITY.format(page=page))
    time.sleep(6)

    soup = BeautifulSoup(driver.page_source, "html.parser")
    found = 0

    for a in soup.find_all("a", href=True):
        text = a.get_text(strip=True)
        href = a["href"]
        if "airheads.hpe.com/discussion" in href and len(text) > 10:
            clean_url = href.split("#")[0]
            entry = {"title": clean_title(text), "link": clean_url}
            if entry not in all_discussions:
                all_discussions.append(entry)
                found += 1

    print(f"  Found {found} new discussions")
    if found == 0:
        print("  No more new discussions. Stopping pagination.")
        break

# Remove duplicates
df_links = pd.DataFrame(all_discussions).drop_duplicates(subset="link").reset_index(drop=True)
print(f"\n✅ Total unique discussions collected: {len(df_links)}")
df_links.to_csv("wireless_links.csv", index=False)
print("✅ Links saved to wireless_links.csv")

# ========================================
# STEP 2: Scrape content of each discussion
# ========================================
print("\n" + "=" * 50)
print("STEP 2: Scraping content of each discussion...")
print("=" * 50)

all_data = []

for i, row in df_links.iterrows():
    try:
        print(f"\n[{i+1}/{len(df_links)}] {row['title'][:55]}...")
        driver.get(row["link"])
        time.sleep(5)

        soup = BeautifulSoup(driver.page_source, "html.parser")

        # ---- Title ----
        title = row["title"]
        t = soup.find(class_="thread-title") or soup.find(class_="messagetitle")
        if t:
            title = clean_title(t.get_text(strip=True))

        # ---- Author ----
        author = "N/A"
        a_tag = soup.find(class_="owner-name")
        if a_tag:
            author = a_tag.get_text(strip=True)

        # ---- Date ----
        date = "N/A"
        d = soup.find(class_="meta-content-date")
        if d:
            date = d.get_text(strip=True).replace("Added", "").strip()

        # ---- Content ----
        content = "N/A"
        for cls in ["ContentItemHtml", "HtmlContent",
                    "DiscussionContentContainer", "Content"]:
            c = soup.find(class_=cls)
            if c:
                raw = c.get_text(strip=True)
                if len(raw) > 50:
                    content = clean_content(raw[:800])
                    break

        # ---- Replies ----
        reply_items = soup.find_all(class_="message-list-reply")
        replies = len(reply_items)

        # ---- Views ----
        views = "N/A"
        for tag in soup.find_all(["span", "div"]):
            text = tag.get_text(strip=True)
            if "view" in text.lower() and len(text) < 30 and any(c.isdigit() for c in text):
                views = text.strip()
                break

        # ---- Category/Tags ----
        category = "Wireless Access"

        print(f"  Author  : {author}")
        print(f"  Date    : {date}")
        print(f"  Replies : {replies}")
        print(f"  Content : {content[:80]}...")

        all_data.append({
            "title":           title,
            "author":          author,
            "date":            date,
            "replies":         replies,
            "views":           views,
            "category":        category,
            "content_preview": content,
            "link":            row["link"]
        })

        time.sleep(2)

    except Exception as e:
        print(f"  ❌ Error: {e}")
        continue

driver.quit()

# ========================================
# STEP 3: Save final data
# ========================================
print("\n" + "=" * 50)
print("STEP 3: Saving data...")
print("=" * 50)

df_final = pd.DataFrame(all_data)

# Convert replies to numeric
df_final["replies"] = pd.to_numeric(df_final["replies"], errors="coerce").fillna(0).astype(int)

# Clean date
df_final["date"] = df_final["date"].str.replace("Added", "").str.strip()

# Save
df_final.to_csv("wireless_full_data.csv", index=False)

print(f"\n✅ Total discussions scraped: {len(df_final)}")
print("\n--- Preview ---")
print(df_final[["title", "author", "date", "replies"]].to_string(index=False))
print("\n✅ Full data saved to wireless_full_data.csv!")
print("✅ Links saved to wireless_links.csv!")
print("\nOpen wireless_full_data.csv in VS Code to view all data!")