import pymongo
from config import *
from flask import Flask,jsonify
from flask_cors import CORS

api= Flask(__name__)
api.json.ensure_ascii = False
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

@api.route('/api/certificados')
def certificadosAdso():
    cerficados= aprendices.find({
        "PROGRAMA":"ANALISIS Y DESARROLLO DE SOFTWARE.","ESTADO_APRENDIZ":"Certificado"},
        {"_id":0,"FICHA":1,"NOMBRE":1,"PRIMER_APELLIDO":1,"SEGUNDO_APELLIDO":1}
        )
    return jsonify({
        "Programa":"ANALISIS Y DESARROLLO DE SOFTWARE.",
        "Aprendices_Certificados":list(cerficados)
    })

@api.route('/api/porCertificar/<ficha>/<limite>')
def porCertificar(ficha,limite):
    porcertificar= aprendices.find({
        "FICHA":int(ficha),"ESTADO_APRENDIZ":"Por certificar"},
        {"_id":0,"FICHA":1,"NOMBRE":1,"PRIMER_APELLIDO":1,"SEGUNDO_APELLIDO":1,"PROGRAMA":1}
        ).limit(int(limite))
    return jsonify({
        "Aprendices por Certificar":list(porcertificar)
    })

@api.route('/api/fichaTerminada/<programa>')
def fichaTerminada(programa):
    porUnificacion=aprendices.find({"ESTADO_FICHA":"Terminada por unificación","PROGRAMA":programa},
        {"_id":0,"FICHA":1,"NUMERO_DOCUMENTO":1,"NOMBRE":1,"PRIMER_APELLIDO":1,"SEGUNDO_APELLIDO":1})
    return jsonify({
        "Datos de aprendices":list(porUnificacion)
    })

@api.route('/api/listadoAprendices/<programa>')
def listadoAprendicesPorPrograma(programa):
    listado=aprendices.find({"PROGRAMA":programa},
        {"_id":0,"PROGRAMA":1,"FICHA":1,"NOMBRE":1,"PRIMER_APELLIDO":1,"SEGUNDO_APELLIDO":1})
    return jsonify({
        "Listado de Aprendices":list(listado)
    })

@api.route('/api/cantidadAprendicesPorPrograma/<programa>')
def cantidadAprendicesPorPrograma(programa):
    conteo=aprendices.count_documents({"PROGRAMA":programa,"ESTADO_APRENDIZ":"Certificado"})
    return jsonify({
        "Programa":programa,
        "Cantidad de aprendices:":conteo
    })

@api.route('/api/listadoAprendices/<ficha>/<estado>')
def listadoAprendicesPorFicha(ficha, estado):
    lista=aprendices.find({"FICHA":int(ficha),"ESTADO_APRENDIZ":estado},
        {"_id":0,"FICHA":1,"NOMBRE":1,"PRIMER_APELLIDO":1,"SEGUNDO_APELLIDO":1,"PROGRAMA":1})
    return jsonify({
        "Aprendices":list(lista)
    })

@api.route('/api/programas/<modalida>')
def programasPorModalidad(modalidad):
    programas=aprendices.find({"NIVEL_DE_FORMACION":modalidad}).distinct("PROGRAMA")
    return jsonify({
        "Programas":list(programas)
    })

if __name__ == '__main__':
    api.run(debug=True, port=5000)