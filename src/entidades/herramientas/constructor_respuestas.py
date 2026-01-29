from entidades.catalogos.catalogo_respuestas import CatalogoRespuestas

class ConstructorRespuestas:

    @staticmethod
    def crear_respuesta(codigo, mensaje, estado, modelo=None):
        return {
            "Codigo": codigo,
            "Mensaje": mensaje,
            "Estado": estado,
            "Modelo": modelo if modelo else {},
        }

    @staticmethod
    def crear_respuesta_exitosa(modelo=None):
        return {
            "Codigo": CatalogoRespuestas.OK.codigo,
            "Mensaje": CatalogoRespuestas.OK.mensaje,
            "Estado": CatalogoRespuestas.OK.estado,
            "Modelo": modelo if modelo else {},
        }

    @staticmethod
    def crear_respuesta_erronea(e=None):
        return {
            "Codigo": CatalogoRespuestas.ERROR.codigo,
            "Mensaje": CatalogoRespuestas.ERROR.mensaje,
            "Estado": CatalogoRespuestas.ERROR.estado,
            "Modelo": { "Mensaje": str(e) } if e else {},
        }