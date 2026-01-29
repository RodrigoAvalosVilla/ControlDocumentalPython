import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime
import json
import os

class FiltroLog:
    def __init__(self):
        self.inicializa_log()

    def inicializa_log(self):
        with open('config.json', 'r') as archivo_config:
            config = json.load(archivo_config)

        fecha_actual = str(datetime.now().strftime('%Y%m%d'))
        ruta_log = config['appSettings']['rutaLog'] + f'\ApiLog{fecha_actual}.log'
        if not os.path.exists(os.path.dirname(ruta_log)):
            os.makedirs(os.path.dirname(ruta_log))

        logging.basicConfig(
            filename = ruta_log,
            level = logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        logging.getLogger('werkzeug').disabled = True

    def log_request(self, request):
        logging.info(f'Request:\t{request.method} {request.path} -> Body: {request.get_data()}')

    def log_response(self, request, response):
        logging.info(f'Response:\t{request.method} {request.path} -> Status: {response.status} | Body: {response.get_data()}')

    def log_error(self, request, e):
        logging.error(f'Error:\t{request.method} {request.path} -> {str(e)}')