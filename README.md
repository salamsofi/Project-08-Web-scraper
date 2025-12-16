# Hacker News Trending Tech Articles Email Bot

This project scrapes the latest articles from [Hacker News](https://news.ycombinator.com/news), finds the article with the **highest upvotes**, and automatically sends it to your email inbox using Gmail's SMTP server.

---

## 🚀 Features
- Scrapes Hacker News for trending articles
- Extracts article titles, links, and upvotes
- Finds the article with the **largest upvote count**
- Sends the top article details via email
- Uses Gmail SMTP with TLS encryption for secure email delivery

---

## 🛠️ Technologies Used
- **Python 3**
- **BeautifulSoup4** – for web scraping
- **Requests** – for fetching Hacker News HTML
- **smtplib** – for sending emails via Gmail SMTP

---

## 📂 Project Structure
```
main.py        # The main script
README.md      # Project documentation
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/salamsofi/hackernews-email-bot.git
cd hackernews-email-bot
```

### 2. Install Dependencies
```bash
pip install requests beautifulsoup4
```

### 3. Configure Gmail
- Enable **2-Step Verification** on your Gmail account
- Generate an **App Password** from [Google Account Security](https://myaccount.google.com/apppasswords)
- Copy the 16-character app password

### 4. Update Your Script
Replace with your Gmail and App Password:
```python
my_email = "your_email@gmail.com"
PASSWORD = "your_app_password"
```

Update the recipient email:
```python
to_addrs = "recipient@example.com"
```

### 5. Run the Script
```bash
python main.py
```

---

## 📧 Example Email Output
```
Subject: Today's Trending Tech Articles

Title: Ironclad - formally verified, real-time capable, Unix-like OS kernel
Link: https://ironclad-os.org/
Upvotes: 350
```

---

## 🔐 Security Notes
- **Never hardcode your real Gmail password** in the script.
- Always use **App Passwords** for Gmail.
- Consider using environment variables for storing sensitive credentials:
  ```python
  import os
  PASSWORD = os.environ.get("PASSWORD")
  ```

---

## 🤝 Contributing
Pull requests are welcome! If you’d like to add features (like sending top 3 articles, HTML email formatting, or scheduling with cron/Task Scheduler), feel free to fork and improve.

---

## 📜 License
This project is licensed under the MIT License.
```

---
