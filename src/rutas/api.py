from flask import Blueprint, jsonify, request
from filtros.filtro_log import FiltroLog
from entidades.herramientas.constructor_respuestas import ConstructorRespuestas

# Log
filter_log = FiltroLog()

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/valida_get', methods=['GET'])
def valida_get():
    res = ConstructorRespuestas.crear_respuesta_exitosa()
    return jsonify(res), res['Codigo']

@api_bp.route('/valida_post', methods=['POST'])
def valida_post():
    res = ConstructorRespuestas.crear_respuesta_exitosa(request.get_json())
    return jsonify(res), res['Codigo']

@api_bp.before_request
def log_request_info():
    filter_log.log_request(request)

@api_bp.after_request
def log_response_info(response):
    filter_log.log_response(request, response)
    return response

@api_bp.errorhandler(Exception)
def handler_exception(e):
    filter_log.log_error(request, e)
    return ConstructorRespuestas.crear_respuesta_erronea(e), 500