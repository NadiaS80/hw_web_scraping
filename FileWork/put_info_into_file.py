import json
import logging
import time

logging.basicConfig(level=logging.INFO)

def put_info_into_file(info, file_name=r'habr_paje.json'):
    """
    Save structured article information into a JSON file.

    Parameters:
        info (list[dict]): List of article dictionaries to save.
        file_name (str): Output file path where the JSON will be stored.

    Behavior:
        Creates or overwrites the specified file using UTF-8 encoding.
    """
    with open(file_name, 'w', encoding='utf-8') as f:
        logging.info(f'Записываю информацию в файл {f.name}')
        time.sleep(1)
        json.dump(info, f, ensure_ascii=False, indent=4)