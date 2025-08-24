import networkx as nx
import bcrypt
import json
import os
from datetime import datetime

class Usuario:
    def __init__(self, username, password, datos_personales, intereses, privacidad,
                 solicitudes_enviadas=None, solicitudes_recibidas=None, foto_path=None):
        self.username = username
        self.password_hash = self.hashear_contrasena(password) if isinstance(password, str) else password
        self.datos_personales = datos_personales
        self.intereses = intereses
        self.privacidad = privacidad
        self.solicitudes_enviadas = solicitudes_enviadas or []
        self.solicitudes_recibidas = solicitudes_recibidas or []
        self.foto_path = foto_path

    def hashear_contrasena(self, password):
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    def verificar_contrasena(self, password):
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash)

    def to_dict(self):
        return {
            "username": self.username,
            "password_hash": self.password_hash.decode('utf-8') if isinstance(self.password_hash, bytes) else self.password_hash,
            "datos_personales": self.datos_personales,
            "intereses": self.intereses,
            "privacidad": self.privacidad,
            "solicitudes_enviadas": self.solicitudes_enviadas,
            "solicitudes_recibidas": self.solicitudes_recibidas,
            "foto_path": self.foto_path
        }

    @staticmethod
    def from_dict(data):
        return Usuario(
            data["username"],
            data["password_hash"].encode('utf-8'),
            data["datos_personales"],
            data["intereses"],
            data["privacidad"],
            data.get("solicitudes_enviadas", []),
            data.get("solicitudes_recibidas", []),
            data.get("foto_path")
        )

    def calcular_edad(self):
        fecha_str = self.datos_personales.get("fecha_nacimiento")
        if not fecha_str:
            return "Desconocida"
        try:
            nacimiento = datetime.strptime(fecha_str, "%d-%m-%Y")
            hoy = datetime.today()
            edad = hoy.year - nacimiento.year - ((hoy.month, hoy.day) < (nacimiento.month, nacimiento.day))
            return edad
        except:
            return "Formato fecha inválido"

class RedSocial:
    def __init__(self):
        self.grafo = nx.Graph()
        self.cargar_datos()

    def guardar_datos(self):
        data = {}
        for node in self.grafo.nodes():
            usuario = self.grafo.nodes[node]['datos']
            data[node] = usuario.to_dict()
        edges = list(self.grafo.edges())
        with open('usuarios.json', 'w') as f:
            json.dump({"usuarios": data, "amistades": edges}, f, indent=4)

    def cargar_datos(self):
        if not os.path.exists('usuarios.json'):
            return
        with open('usuarios.json', 'r') as f:
            data = json.load(f)
        usuarios = data.get("usuarios", data)
        for username, datos in usuarios.items():
            usuario = Usuario.from_dict(datos)
            self.grafo.add_node(username, datos=usuario)
        for u1, u2 in data.get("amistades", []):
            if u1 in self.grafo and u2 in self.grafo:
                self.grafo.add_edge(u1, u2)
