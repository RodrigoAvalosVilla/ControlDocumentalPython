Buenas amigo, antes de empezar necesitamos tener instalado algunas cosas:

1. Python (Versión 3 en adelante)
   1. Puedes entrar al enlace: https://www.python.org/downloads/ para descargarlo
2. Librerias externas
   1. Posicionate en la raiz del proyecto (fuera de la carpeta /src>) y ejecuta: `pip install -r requirements.txt`

Una vez teniendo todo podemos ejecutar nuestro ambiente de desarrollo (dev). Solo recuerda configurar el archivo *config.json* para que puedas guardar los Logs del servicio en donde los requieras.

Para ejecutar nuestro ambiente de desarrollo posicionate en la carpeta 'src' (\proyecto\src) y ejecutamos el comando `python app.py`. Con esto tendremos la dirección `127.0.0.1:5000` a la escucha de peticiones

Es muy probable que necesites más librerias para tu proyecto por lo que si las instalas **NO OLVIDES GUARDARLAS EN EL 'requirements.txt'**