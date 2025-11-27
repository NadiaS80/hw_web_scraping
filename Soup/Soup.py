from bs4 import BeautifulSoup
import logging
import time
from APISettings.APISettings import APISettings


logging.basicConfig(level=logging.INFO)


class Soup:
    """
    Soup provides HTML parsing utilities for extracting article previews
    and full article content from Habr pages using BeautifulSoup.
    """

    @staticmethod
    def recive_main_article_list(markup, html_class_name='tm-articles-list__item'):
        """
        Parse the main Habr page and extract all preview article blocks.

        Parameters:
            markup (str): Raw HTML markup from the main page.
            html_class_name (str): CSS class used to locate article preview containers.

        Returns:
            list[Tag]: A list of BeautifulSoup Tag objects representing articles.
        """
        logging.info('Просматриваю информацию на Habr')
        time.sleep(1)
        soup = BeautifulSoup(markup, 'html.parser')
        articles_header_text = soup.find_all(attrs={'class': html_class_name})
        return articles_header_text


    @staticmethod
    def recive_article_info(articles_header_text, KEYWORDS):
        """
        Extract detailed information from article previews, fetch full article text,
        filter them using provided keywords, and prepare structured article data.

        Parameters:
            articles_header_text (list[Tag]): List of article preview HTML blocks.
            KEYWORDS (list[str]): List of lowercase search keywords.

        Returns:
            list[dict]: A list of dictionaries containing article metadata:
                        - header: title of the article
                        - data: publication date text
                        - link: direct URL to the article
                        - article_text: cleaned full-text content of the article
        """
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
