import pymongo
from config import *
from flask import Flask,jsonify
from flask_cors import CORS

api= Flask(__name__)
cors=CORS()
miConexion = pymongo.MongoClient(URI)
baseDatos = miConexion["CURSOS_CTPI_2026_NICOLAS"]
aprendices=baseDatos["APRENDICES_RUIZ"]

@api.route('/api/cantidadAprendices')
def cantidadAprendices():
    cantidad= aprendices.count_documents({})
    return jsonify({"CantidadAprendices":cantidad})

@api.route('/api/cantidadPorNivel/<nivel>')
def cantidadPorNivel(nivel):
    cantidad= aprendices.count_documents({
        "NIVEL_DE_FORMACION":nivel
    })
    return jsonify({
        "Nivel de formacion": nivel,
        "Cantidad": cantidad
    })

@api.route('/api/programas/<nivel>')
def programasPorNivel(nivel):
    programas = aprendices.find({
        "NIVEL_DE_FORMACION":nivel
    }).distinct("PROGRAMA")
    return jsonify({
        "Nivel de formación":nivel,
        "Programas":programas
    })    

if __name__ == '__main__':
    api.run(debug=True, port=5000)