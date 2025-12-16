# from bs4 import BeautifulSoup

# with open("website.html") as file:
#     content = file.read()

# soup = BeautifulSoup(content, "html.parser")

# all_anchor_tags = soup.find_all(name="a")

# for tags in all_anchor_tags:
#     print(tags.getText())

# print(soup.title)
# print(soup.title.name)
# print(soup.title.string)

# print(soup.prettify())

# print(soup.p)

# all_anchor_tags = soup.find_all(name="a")
# print(all_anchor_tags)

# for tags in all_anchor_tags:
#     print(tags.getText())
#     print(tags.get("href"))
    

# heading = soup.find(name="h1", id="name")
# print(heading)
# print(heading.getText())

# section_heading = soup.find(name="h3",class_="heading")
# print(section_heading)
# print(section_heading.getText())

# company_url = soup.select_one(selector="p a ")
# print(company_url)

# name = soup.select_one("#name")
# print(name)

# headings = soup.select(".heading")
# print(headings)