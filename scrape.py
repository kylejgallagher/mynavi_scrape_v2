import pandas as pd
from bs4 import BeautifulSoup
import requests


r = requests.get(f"https://tenshoku.mynavi.jp/shutoken/list/p13/kw%E8%8B%B1%E8%AA%9E/new/only/")
soup = BeautifulSoup(r.text, "html.parser")
company = soup.find_all(name="p", class_ ="main_title")
link = soup.find_all(name="a", class_="link entry_click entry3")

company_name = []
job_link = []
job_name = []

for n in company:
    c_name = n.getText()
    company_name.append(c_name)


for l in link:
    href = l.get("href")
    full_link = f"https://tenshoku.mynavi.jp/{href}"
    job_link.append(full_link)

for x in link:
    j_name = x.getText()
    job_name.append(j_name)

combine_lists = list(zip(company_name,job_name,job_link))

df = pd.DataFrame(combine_lists, columns=["Company", "Job Title","JD Link"])
print(df)
