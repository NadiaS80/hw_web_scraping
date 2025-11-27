import json
import logging
import time

logging.basicConfig(level=logging.INFO)

def put_info_into_file(info, file_name=r'habr_paje.json'):
    with open(file_name, 'w', encoding='utf-8') as f:
        logging.info(f'Записываю информацию в файл {f.name}')
        time.sleep(1)
        json.dump(info, f, ensure_ascii=False, indent=4)