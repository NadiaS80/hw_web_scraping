import requests
from fake_headers import Headers
import logging
import time
logging.basicConfig(level=logging.INFO)


class APISettings:

    url = 'https://habr.com/ru/all/'

    @staticmethod
    def api_call(url):
        try:
            logging.info(f'Подключаюсь к API сайта {url}')
            time.sleep(1)
            header = Headers(
                browser='chrome',
                os='mac',
                headers=True
                )
            headers = header.generate()
            responce = requests.get(url, headers=headers)
            if responce.status_code < 300 and responce.status_code > 199:
                return responce
            else:
                print(f'Ошибка подключения к API сайта {url}. Код ошибки: {responce.status_code}')
        except requests.exceptions.ConnectionError:
            print('Связь сети оборвалась!')