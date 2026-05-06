from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///tutorial.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

#definir modelo
class User(db.Model):
    __tablename__ ="users"
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"<user(name='{self.name}', price='{self.price}', stock='{self.stock}')"

#Funcion para inicializar la base de datos
def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada sastifactoriamente")

# Operaciones CRUD
def insert_users():
    with app.app_context():
        # instanciacion de objetos de tipo User
        user1 = User(name="Bruno Diaz",price="200",stock="5")
        user2 = User(name="Vidal Quispe",price="600",stock="6")
        user3 = User(name="Pancho Perez",price="400",stock="9")

        # Adicion de objetos (registros en la tabla)
        db.session.add(user1)
        db.session.add(user2)
        db.session.add(user3)
        # Consolida los cambios en la base de datos 
        db.session.commit()
        print("Usuarios insertados")

# Consultas a la base de datos
def query_users():
    with app.app_context():
        # Consultar todos los registros de una tabla
        print("Listado de usuarios")
        users = User.query.all()
        for item in users:
            print(item)

        # Consultas que cumplan cierta condicion
        print("Listado de registros filtrados")
        filtrados =User.query.filter(User.id >= 2).all()
        for item in filtrados:
            print(item)

        # Cosulta de un solo usuario
        print("Obtener un solo registro")
        user = User.query.filter_by(id=1).first()
        if user:
            print(user)
        else :
            print("Usuario no encontrado")

def update_user():
    with app.app_context():
        print("\nActualizacion de un registro")
        user = User.query.filter_by(id=1).first()
        if user:
            user.name = "Pepe Trueno"
            user.price = "100"
            user.stock = "3"
            # Consolida los cambios en la base de datos 
            db.session.commit()
            print("Usuarios actualizado: ",user)
        else:
            print("Usuario no encontrado")

def delete_user():
    with app.app_context():
        print("\nEliminacion de registro")
        user = User.query.filter_by(id=3).first()
        if user:
            db.session.delete(user)
            # Consolita los cambios en la base de datos
            db.session.commit()
            print("Usuario eliminado correctamente")
        else:
            print("Usuarios no encontrado")

if __name__ == "__main__":
    init_db()
    insert_users()
    query_users()
    update_user()
    delete_user()