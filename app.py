## @file app.py
#  @brief Aplicación Flask de ejemplo para la guía 3.4.2 "Actividad Documentación".
#  @details Proyecto de demostración para la asignatura OCY1102 (Ciberseguridad en
#           desarrollo), Experiencia de Aprendizaje 3: Buenas prácticas en el
#           desarrollo de software. Toda la documentación técnica se genera
#           automáticamente con Doxygen a partir de estos comentarios.
#  @author Martina Norambuena
#  @date Noviembre 2026
#  @version 1.0

## @mainpage Documentación y Trazabilidad - OCY1102 (Guía 3.4.2)
#  @section intro Introducción
#  Este sitio se genera automáticamente con Doxygen a partir de los comentarios
#  del código en cada ejecución del pipeline de Jenkins.
#  @section autor Estudiante
#  Martina Norambuena - Ciberseguridad en desarrollo (EA 3).
#  @section flujo Pipeline de documentación
#  Build → Test → Generate Documentation → Version Control → Deploy.

from flask import Flask, jsonify, request


## @brief Crea y configura la aplicación Flask.
#  @details Registra las rutas "/" y "/saludo" y devuelve la instancia lista
#           para ejecutar o para usar con el cliente de pruebas de Flask.
#  @return Instancia configurada de Flask.
def crear_app():
    aplicacion = Flask(__name__)

    @aplicacion.route("/")
    ## @brief Página de inicio del servicio.
    #  @return Documento HTML con el nombre del servicio y los enlaces disponibles.
    def index():
        return (
            "<h1>Servicio de Documentación y Trazabilidad</h1>"
            "<p>Proyecto de ejemplo para la guía 3.4.2 - OCY1102.</p>"
            "<ul><li><a href='/saludo?nombre=Martina'>/saludo?nombre=Martina</a></li>"
            "<li><a href='/health'>/health</a></li></ul>"
        )

    @aplicacion.route("/saludo")
    ## @brief Endpoint REST que devuelve un saludo personalizado.
    #  @details Lee el parámetro "nombre" de la query string. Si no viene,
    #           utiliza "Mundo" como valor por defecto.
    #  @return Respuesta JSON con el campo "mensaje" y el nombre recibido.
    def saludo():
        nombre = request.args.get("nombre", "Mundo") or "Mundo"
        return jsonify({"mensaje": generar_saludo(nombre), "nombre": nombre})

    @aplicacion.route("/health")
    ## @brief Endpoint de verificación de estado del servicio.
    #  @return JSON con el estado "ok" y la versión de la aplicación.
    def health():
        return jsonify({"status": "ok", "version": "1.0"})

    return aplicacion


## @brief Construye el mensaje de saludo a partir de un nombre.
#  @param nombre Nombre de la persona a saludar (cadena de texto).
#  @return Cadena con el mensaje formateado, por ejemplo "Hola, Martina!".
def generar_saludo(nombre):
    return "Hola, {}!".format(nombre.strip().title())


app = crear_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
