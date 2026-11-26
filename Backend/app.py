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


if __name__ == '__main__':
    api.run(debug=True, port=5000)