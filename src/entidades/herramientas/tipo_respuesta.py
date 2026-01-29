import json

class TipoRespuesta():
    def __init__(self, codigo, mensaje, estado):
        self.codigo = codigo
        self.mensaje = mensaje
        self.estado = estado

    def __repr__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)

    def to_dict(self):
        return {
            "Codigo": self.codigo,
            "Mensaje": self.mensaje,
            "Estado": self.estado,
        }