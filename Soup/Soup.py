from bs4 import BeautifulSoup
import logging
import time
from APISettings.APISettings import APISettings


logging.basicConfig(level=logging.INFO)


class Soup:

    @staticmethod
    def recive_main_article_list(markup, html_class_name='tm-articles-list__item'):
        logging.info('Просматриваю информацию на Habr')
        time.sleep(1)
        soup = BeautifulSoup(markup, 'html.parser')
        articles_header_text = soup.find_all(attrs={'class': html_class_name})
        return articles_header_text


    @staticmethod
    def recive_article_info(articles_header_text, KEYWORDS):
        logging.info('Листаю сайт')
        time.sleep(1)
        def full_article_text(url):
            markup = APISettings.api_call(url).text
            html_text = Soup.recive_main_article_list(markup, html_class_name='article-formatted-body article-formatted-body article-formatted-body_version-2')
            full_text = [e.get_text('\n') for e in html_text]
            return full_text
        articles_info = []
        for text in articles_header_text:
            header = text.find(attrs={'class': 'tm-title__link'})
            data = text.find(attrs={'class': 'tm-article-datetime-published tm-article-datetime-published_link'})
            link = text.find(attrs={'class': 'tm-title__link'})
            article_text = full_article_text(f'https://habr.com{link['href']}')
            info = {'header': header.text, 'data': data.text, 'link': f'https://habr.com{link['href']}', 'article_text': ' '.join(article_text)}
            if any(k in header.text.lower() or k in (' '.join(article_text)).lower() for k in KEYWORDS):
                articles_info.append(info)
        logging.info('Фильтрую статьи по заданным параметрам')
        time.sleep(2.5)
        return articles_info
