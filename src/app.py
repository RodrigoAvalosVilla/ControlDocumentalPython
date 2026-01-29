from flask import Flask, request, render_template, Blueprint
from flask_cors import CORS
from entidades.herramientas.constructor_respuestas import ConstructorRespuestas
from rutas.api import api_bp

# Configuración de Flask
app = Flask(__name__)
CORS(app)

# Rutas API
app.register_blueprint(api_bp)

@app.route('/')
def index():
    return render_template('home.html')

@app.route('/gerencia/<int:id_gerencia>')
def render_gerencia(id_gerencia):
    gerencias = obtener_gerencias()
    item_gerencia = next((ger for ger in gerencias if ger['id_gerencia'] == id_gerencia), None)
    if item_gerencia is None:
        return render_template('404.html')
    # Obtener departamentos
    departamentos = obtener_departamentos(item_gerencia['id_gerencia'])
    return render_template('gerencia.html', gerencia=item_gerencia, gerencia_departamentos=departamentos)

@app.context_processor
def context_processor():
    return dict(gerencias=obtener_gerencias())

def obtener_gerencias():
    return [
        {'nombre_gerencia': 'Gerencia 1', 'id_gerencia': 1},
        {'nombre_gerencia': 'Gerencia 2', 'id_gerencia': 2},
        {'nombre_gerencia': 'Gerencia 3', 'id_gerencia': 3},
        {'nombre_gerencia': 'Gerencia 4', 'id_gerencia': 4},
        {'nombre_gerencia': 'Gerencia 5', 'id_gerencia': 5},
    ]

def obtener_departamentos(id_gerencia):
    departamentos = [
        {'nombre_departamento': 'Departamento 1', 'id_departamento': 1, 'id_gerencia': 1},
        {'nombre_departamento': 'Departamento 2', 'id_departamento': 2, 'id_gerencia': 1},
        {'nombre_departamento': 'Departamento 1', 'id_departamento': 3, 'id_gerencia': 2},
        {'nombre_departamento': 'Departamento 1', 'id_departamento': 4, 'id_gerencia': 3},
    ]
    gerencia_departamentos = []
    for dep in departamentos:
        if dep['id_gerencia'] == id_gerencia:
            gerencia_departamentos.append(dep)
    if gerencia_departamentos is None or len(gerencia_departamentos) == 0:
        return render_template('404.html'), 404
    return gerencia_departamentos

@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run()
