# 🛜 HPE Airheads Forum Scraper

> A Python web scraper that extracts discussions from the **HPE Airheads Wireless Access Community Forum** and performs data analysis on the results.

---

## 📸 Output Preview

![Analysis Chart](output/wireless_analysis.png)

---

## 📋 Table of Contents

- [About](#about)
- [Features](#features)
- [Project Structure](#project-structure)
- [Tech Stack](#tech-stack)
- [Setup & Installation](#setup--installation)
- [Usage](#usage)
- [Output](#output)
- [Sample Data](#sample-data)
- [Improvements](#improvements)

---

## About

This project scrapes the [HPE Airheads Wireless Access Community](https://airheads.hpe.com/community-home?CommunityKey=867d34a4-1e6a-4b9a-9349-df7b4c84b3cb) forum to collect discussion data for data science analysis.

Since HPE's forum loads content dynamically via JavaScript, this scraper uses **Selenium with Chrome** to render the page before extracting data — unlike basic `requests` scrapers that only see static HTML.

---

## ✨ Features

- ✅ Scrapes discussion **titles, authors, dates, reply counts**
- ✅ Handles **JavaScript-rendered** pages using Selenium
- ✅ Auto-installs **ChromeDriver** via webdriver-manager
- ✅ Cleans noisy text with **regex**
- ✅ Saves data to **CSV**
- ✅ Generates **4 analysis charts** with matplotlib
- ✅ Handles pagination automatically
- ✅ Polite scraping with time delays

---

## 📁 Project Structure

```
AirheadsScraper/
│
├── scraper.py            # Main scraper — collects & saves forum data
├── analyze.py            # Data analysis & chart generation
├── requirements.txt      # Python dependencies
├── .gitignore            # Files to exclude from Git
│
├── data/
│   ├── wireless_full_data.csv   # Full scraped dataset
│   └── wireless_links.csv       # All collected discussion URLs
│
└── output/
    └── wireless_analysis.png    # Generated analysis charts
```

---

## 🛠 Tech Stack

| Tool | Purpose |
|---|---|
| `Python 3.13` | Core language |
| `Selenium` | Browser automation for JS-rendered pages |
| `BeautifulSoup4` | HTML parsing |
| `Pandas` | Data manipulation & CSV export |
| `Matplotlib` | Data visualization & charts |
| `webdriver-manager` | Auto ChromeDriver management |
| `Regex (re)` | Text cleaning |

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/AirheadsScraper.git
cd AirheadsScraper
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Make sure Google Chrome is installed
Download from: https://www.google.com/chrome/

> ChromeDriver is installed **automatically** by `webdriver-manager` — no manual setup needed!

---

## 🚀 Usage

### Step 1 — Run the scraper
```bash
python scraper.py
```

This will:
- Open Chrome browser automatically
- Scrape up to 10 pages of discussions
- Save results to `data/wireless_full_data.csv`
- Save all links to `data/wireless_links.csv`

### Step 2 — Run the analysis
```bash
python analyze.py
```

This will:
- Load the scraped CSV
- Print stats to terminal
- Save charts to `output/wireless_analysis.png`

---

## 📊 Output

### CSV Columns — `wireless_full_data.csv`

| Column | Description |
|---|---|
| `title` | Discussion title |
| `author` | Username of the post author |
| `date` | Date the discussion was posted |
| `replies` | Number of replies |
| `views` | Number of views |
| `category` | Forum category (Wireless Access) |
| `content_preview` | First 600 chars of post content |
| `link` | Direct URL to the discussion |

### Analysis Charts — `wireless_analysis.png`

- 📊 Most Active Authors
- 📈 Distribution of Replies
- 📅 Discussions by Year
- 🏆 Top 5 Discussions by Replies

---

## 🗂 Sample Data

| Title | Author | Date | Replies |
|---|---|---|---|
| Ekahau Import in Aruba Central .esx | jordontin | Dec 23, 2014 | 11 |
| Aruba 3810 public key install | kenny13 | Mar 15, 2013 | 5 |
| change DNS server for central AP | drheams | May 23, 2012 | 4 |
| New Central - Changing AP Name | romualpiecyk | Nov 03, 2020 | 3 |
| emergency broadcast alert message | abertay | Nov 09, 2022 | 2 |

---

## 🔮 Improvements

Planned future improvements:

- [ ] Scrape full post body content (currently partial due to JS loading)
- [ ] Support scraping multiple forum topics (Wired Access, Security, etc.)
- [ ] Add NLP / keyword analysis on discussion content
- [ ] Export to Excel with formatting
- [ ] Add word cloud visualization
- [ ] Schedule automated scraping with cron/Task Scheduler

---

## ⚠️ Disclaimer

This project is for **educational and data science learning purposes only**.
Please respect [HPE's Terms of Service](https://www.hpe.com/us/en/about/legal/terms-of-use.html) and use responsibly.
Always add delays between requests to avoid overloading servers.

---

## 👤 Author

**Raghu**
- Built as part of a data science web scraping learning project
- Tools: Python, Selenium, BeautifulSoup, Pandas

---

⭐ If you found this useful, give it a star!
