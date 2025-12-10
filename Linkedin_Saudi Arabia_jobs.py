import requests
import os
from bs4 import BeautifulSoup as bs
import urllib.parse
import pandas as pd

jobs_name=["Data Analyst","Ai Developer","Odoo Developer"]
job_country="Saudi Arabia"
geo_id = "100459316"

for job_name in jobs_name:
    parse_job_name=urllib.parse.quote(job_name)
    
    url=f'https://www.linkedin.com/jobs/search?keywords={parse_job_name}&location={job_country}&geoId={geo_id}&trk=public_jobs_jobs-search-bar_search-submit&position=1&pageNum=0'
    Job_titles, companies,companies_link, locations, links, Experience_Needed,publish_time =[], [], [], [], [], [], []

    response=requests.get(url)
    soup=bs(response.content, 'html.parser')

    containers = soup.find_all("div", class_="base-card relative w-full hover:no-underline focus:no-underline base-card--link base-search-card base-search-card--link job-search-card")

    for container in containers:
        job_title = container.find("h3", class_="base-search-card__title")
        Job_titles.append(job_title.text.strip())

        company = container.find("h4", class_="base-search-card__subtitle")
        companies.append(company.text.strip())

        company_link=container.find("a", class_="hidden-nested-link")
        companies_link.append(company_link.get('href'))

        location = container.find("span", class_="job-search-card__location")
        locations.append(location.text.strip())

        time = container.find("time")
        publish_time.append(time.text.strip())


        link = container.find("a", class_="base-card__full-link")
        links.append(link.get('href'))

    df=pd.DataFrame({'Country':[job_country]*len(Job_titles),'Job':[job_name]*len(Job_titles),'Job Title':Job_titles,'Company':companies,'company link':companies_link,'Location':locations,'Publish Time':publish_time,'link':links})

    file_path=f"F:\DEPI\LinkedIn\{job_name}_jobs.csv"

    if not os.path.exists(file_path):
        df.to_csv(file_path,index=False,encoding='utf-8-sig')

    else:
        df_old=pd.read_csv(file_path,encoding='utf-8-sig')
        df_new=df[~df['link'].isin(df_old['link'])]

        if not df_new.empty:
            df_new.to_csv(file_path,index=False,encoding='utf-8-sig',mode='a',header=False)


