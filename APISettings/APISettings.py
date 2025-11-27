import requests
from fake_headers import Headers
import logging
import time
logging.basicConfig(level=logging.INFO)


class APISettings:
    """
    APISettings is responsible for making HTTP requests to Habr.
    It generates fake browser headers, sends the request, and returns the response object.
    """

    url = 'https://habr.com/ru/all/'

    @staticmethod
    def api_call(url):
        """
        Send a GET request to the given URL using randomized browser headers.

        Parameters:
            url (str): The target URL for the request.

        Returns:
            Response: requests.Response object if the request was successful.

        Raises:
            requests.exceptions.ConnectionError: If the connection to the server is lost.
        """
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