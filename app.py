from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'peliculas.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Pelicula(db.Model):
    __tablename__ = 'peliculas'

    id          = db.Column(db.Integer, primary_key=True, autoincrement=True)
    titulo      = db.Column(db.String(200), nullable=False)
    genero      = db.Column(db.String(100), nullable=False)
    calificacion = db.Column(db.Float, nullable=False)

    def to_dict(self):
        return {
            'id':           self.id,
            'titulo':       self.titulo,
            'genero':       self.genero,
            'calificacion': self.calificacion
        }


@app.route('/peliculas', methods=['GET'])
def get_peliculas():
    peliculas = Pelicula.query.all()
    return jsonify([p.to_dict() for p in peliculas]), 200


@app.route('/peliculas/<int:id>', methods=['GET'])
def get_pelicula(id):
    pelicula = Pelicula.query.get(id)
    if not pelicula:
        return jsonify({'error': 'Película no encontrada'}), 404
    return jsonify(pelicula.to_dict()), 200


@app.route('/peliculas', methods=['POST'])
def create_pelicula():
    data = request.get_json()

    if not data:
        return jsonify({'error': 'No se enviaron datos JSON'}), 400

    titulo       = data.get('titulo')
    genero       = data.get('genero')
    calificacion = data.get('calificacion')

    if not titulo or not genero or calificacion is None:
        return jsonify({'error': 'Faltan campos: titulo, genero, calificacion'}), 400

    if not isinstance(calificacion, (int, float)) or not (0 <= calificacion <= 10):
        return jsonify({'error': 'La calificacion debe ser un número entre 0 y 10'}), 400

    nueva = Pelicula(titulo=titulo, genero=genero, calificacion=calificacion)
    db.session.add(nueva)
    db.session.commit()

    return jsonify(nueva.to_dict()), 201


@app.route('/peliculas/<int:id>', methods=['PUT'])
def update_pelicula(id):
    pelicula = Pelicula.query.get(id)
    if not pelicula:
        return jsonify({'error': 'Película no encontrada'}), 404

    data = request.get_json()
    if not data:
        return jsonify({'error': 'No se enviaron datos JSON'}), 400

    titulo       = data.get('titulo')
    genero       = data.get('genero')
    calificacion = data.get('calificacion')

    if not titulo or not genero or calificacion is None:
        return jsonify({'error': 'Faltan campos: titulo, genero, calificacion'}), 400

    if not isinstance(calificacion, (int, float)) or not (0 <= calificacion <= 10):
        return jsonify({'error': 'La calificacion debe ser un número entre 0 y 10'}), 400

    pelicula.titulo       = titulo
    pelicula.genero       = genero
    pelicula.calificacion = calificacion
    db.session.commit()

    return jsonify(pelicula.to_dict()), 200


@app.route('/peliculas/<int:id>', methods=['PATCH'])
def patch_pelicula(id):
    pelicula = Pelicula.query.get(id)
    if not pelicula:
        return jsonify({'error': 'Película no encontrada'}), 404

    data = request.get_json()
    if not data:
        return jsonify({'error': 'No se enviaron datos JSON'}), 400

    if 'titulo' in data:
        pelicula.titulo = data['titulo']
    if 'genero' in data:
        pelicula.genero = data['genero']
    if 'calificacion' in data:
        cal = data['calificacion']
        if not isinstance(cal, (int, float)) or not (0 <= cal <= 10):
            return jsonify({'error': 'La calificacion debe ser un número entre 0 y 10'}), 400
        pelicula.calificacion = cal

    db.session.commit()
    return jsonify(pelicula.to_dict()), 200


@app.route('/peliculas/<int:id>', methods=['DELETE'])
def delete_pelicula(id):
    pelicula = Pelicula.query.get(id)
    if not pelicula:
        return jsonify({'error': 'Película no encontrada'}), 404

    db.session.delete(pelicula)
    db.session.commit()
    return jsonify({'mensaje': f'Película con id {id} eliminada correctamente'}), 200


if __name__ == '__main__':
    with app.app_context():
        db.create_all()  
        print("✅ Base de datos lista.")
    app.run(debug=True, port=5000)
