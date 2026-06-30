from flask import Flask, jsonify, request

app = Flask(__name__)

libros = {
    101: {
        "id": 101, "titulo": "Clean Code", "autor": "Robert C. Martin", "disponible": True},
    102: {
        "id": 101, "titulo": "Clean Code", "autor": "Robert C. Martin", "disponible": True},
    103: {
        "id": 101, "titulo": "Clean Code", "autor": "Robert C. Martin", "disponible": False}
}
@app.get("/")
def inicio():
    return jsonify(
        {
            "mensaje": "API REST de Biblioteca Universitaria",
            "version": "1.0",
            "endpoints": [
                "GET /libros", # Muestra todos los libros
                "GET /libros/<id>", # Información de UN libro
                "POST /libros", # Agregar un nuevo libro
                "PUT /libros/<id>", # Modificar el estado de disponibilidad
                "DELETE /libros/<id>" # Borrar un libro
            ]
        }
    )

if __name__ == '__main__':
    app.run(debug=True)