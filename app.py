
from flask import Flask, jsonify, request
from inventario import Inventario

app = Flask(__name__)
inventario = Inventario()


@app.route("/")
def inicio():
    return """
    <h1>Sistema de Inventario</h1>
    <p>Aplicación web desarrollada con Python y Flask.</p>
    <p>Usa /productos para consultar los productos.</p>
    """


@app.route("/productos", methods=["GET"])
def listar_productos():
    return jsonify(inventario.productos)


@app.route("/productos", methods=["POST"])
def registrar_producto():
    datos = request.get_json()

    try:
        inventario.registrar_producto(
            datos["nombre"],
            datos["precio"],
            datos["cantidad"]
        )
        return jsonify({"mensaje": "Producto registrado correctamente"}), 201
    except (ValueError, KeyError) as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
