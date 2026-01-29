from entidades.herramientas.tipo_respuesta import TipoRespuesta

class CatalogoRespuestas:
    OK = TipoRespuesta(200, "Operación correcta", True)
    ERROR = TipoRespuesta(500, "Error interno del servidor", False)