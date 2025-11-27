from APISettings.APISettings import APISettings
from FileWork.put_info_into_file import put_info_into_file
from Soup.Soup import Soup


KEYWORDS = ['дизайн', 'фото', 'web', 'python']

if __name__ == '__main__':
    """
    Main script that orchestrates the scraping process:
    1. Fetch main page HTML.
    2. Extract article previews.
    3. Fetch full articles and filter them using KEYWORDS.
    4. Save the result into a JSON file.
    5. Print matched articles to console.
    """
    try:
        markup = APISettings.api_call(APISettings.url).text
        articles_header_text = Soup.recive_main_article_list(markup)
        not_pretty_list = Soup.recive_article_info(articles_header_text, KEYWORDS)
        put_info_into_file(not_pretty_list)
        print('Well done')
        for info in not_pretty_list:
            print()
            print('=*=' * 40)
            print()
            print(f'Заголовок статьи:\n{info['header']}')
            print()
            print(f'Опубликована: {info['data']}')
            print()
            print(f'Ссылка на статью: {info['link']}')
    except Exception as e:
        print(f'Ошибка!\n{e}')