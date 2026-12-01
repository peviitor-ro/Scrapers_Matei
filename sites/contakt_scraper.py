# Company ---> contakt
# Link ------> https://www.contakt.ro/cariere

from urllib.parse import quote, urlparse, parse_qs
from __utils import (
    GetStaticSoup,
    get_county,
    get_job_type,
    Item,
    UpdateAPI,
)


def scraper():

    # scrape data from contakt scraper.

    soup = GetStaticSoup("https://www.contakt.ro/cariere")
    job_list = []

    for job in soup.find_all('div', class_='c-jobs-list__item-wrapper'):

        title_element = job.find('div', class_='c-jobs-list__title')
        location_element = job.find('div', class_='c-jobs-list__location')
        apply_container = job.find('div', class_='c-jobs-list collapse')
        apply_link = apply_container.find('a', href=True) if apply_container else None

        if not title_element or not location_element or not apply_link:
            continue

        location_text = location_element.get_text(' ', strip=True)
        if ',' in location_text:
            location = location_text.split(',', 1)[1].strip()
        else:
            location = location_text.strip()

        if 'sector' in location.lower():
            location = 'Bucuresti'
        elif location == 'Targu Mures':
            location = 'Targu-Mures'

        link = apply_link['href']
        if not link.startswith('mailto:'):
            continue

        email = link.split(':', 1)[1].split('?', 1)[0]
        query_params = parse_qs(urlparse(link).query)
        subject = query_params.get('subject', [None])[0] or title_element.get_text(' ', strip=True)
        new_link = f'mailto:{quote(email)}?subject={quote(subject)}'

        job_list.append(Item(
            job_title=title_element.get_text(' ', strip=True),
            job_link=new_link,
            company='contakt',
            country='Romania',
            county=get_county(location),
            city=location,
            remote='on-site',
        ).to_dict())

    return job_list


def main():

    company_name = "contakt"
    logo_link = "https://www.contakt.ro/media/settings/2023/02/27/logo-9450.svg"

    jobs = scraper()

    # uncomment if your scraper done
    UpdateAPI().update_jobs(company_name, jobs)
    UpdateAPI().update_logo(company_name, logo_link)


if __name__ == '__main__':
    main()
