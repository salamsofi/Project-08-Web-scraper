from bs4 import BeautifulSoup
import requests
import smtplib

my_email = "salamsofi3451@gmail.com"
PASSWORD = "password"

response = requests.get("https://news.ycombinator.com/news")
yc_news_page = response.text

soup = BeautifulSoup(yc_news_page, "html.parser")
articles = soup.find_all(name="span", class_="titleline")

article_titles = []
article_links = []

for article in articles:
    title = article.a.getText()
    article_titles.append(title)
    link = article.a.get("href")
    article_links.append(link)

article_upvotes = [int(score.getText().split()[0]) for score in soup.find_all(name="span", class_="score")]

largest_upvote_article = max(article_upvotes)
largest_upvote_article_index = article_upvotes.index(largest_upvote_article)

print(f"Article Titles: {article_titles}")
print(f"Article Links: {article_links}")
print(f"Article Upvotes: {article_upvotes}")

print("Article with Largest upvote is: ")
print(f"Title: {article_titles[largest_upvote_article_index]}")
print(f"Links: {article_links[largest_upvote_article_index]}")
print(f"Upvotes: {largest_upvote_article}")

with smtplib.SMTP("smtp.gmail.com", 587) as connection:
    connection.starttls()
    connection.login(user=my_email, password= PASSWORD)
    connection.sendmail(
        from_addr=my_email,
        to_addrs="mdsalamsofi123@gmail.com",
        msg=f"Subject:Today's Trending Tech Articles\n\nTitle: {article_titles[largest_upvote_article_index]}\nLink: {article_links[largest_upvote_article_index]}\n Upvotes: {largest_upvote_article}"
    )

print("Email send successfully....!")