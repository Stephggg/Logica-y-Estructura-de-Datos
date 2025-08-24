from modelos import RedSocial, Usuario

red = RedSocial()

def registrar_usuario(username, password, datos_personales, intereses, privacidad):
    if username in red.grafo:
        raise ValueError("El usuario ya existe.")
    usuario = Usuario(username, password, datos_personales, intereses, privacidad)
    red.grafo.add_node(username, datos=usuario)
    red.guardar_datos()

def autenticar_usuario(username, password):
    if username not in red.grafo:
        return False
    usuario = red.grafo.nodes[username]['datos']
    return usuario.verificar_contrasena(password)

def obtener_usuario(username):
    if username not in red.grafo:
        return None
    return red.grafo.nodes[username]['datos']

def listar_usuarios():
    return list(red.grafo.nodes())

def recomendar_amigos(username, top_n=5):
    usuario = obtener_usuario(username)
    if usuario is None:
        return []
    similitudes = []
    for other_username in red.grafo.nodes():
        if other_username == username or red.grafo.has_edge(username, other_username):
            continue
        other_user = obtener_usuario(other_username)
        score = calcular_similitud(usuario, other_user)
        similitudes.append((other_username, score))
    similitudes.sort(key=lambda x: x[1], reverse=True)
    return [user for user, _ in similitudes[:top_n]]

def calcular_similitud(u1, u2):
    intereses_u1 = set(u1.intereses.keys())
    intereses_u2 = set(u2.intereses.keys())
    interseccion = intereses_u1.intersection(intereses_u2)
    if not interseccion:
        return 0.0
    score = 0
    for interes in interseccion:
        if u1.intereses[interes].lower() == u2.intereses[interes].lower():
            score += 2
        else:
            score += 1
    return score / (len(intereses_u1.union(intereses_u2)))

def enviar_solicitud(remitente, destino):
    if remitente == destino:
        return False
    if remitente not in red.grafo or destino not in red.grafo:
        return False
    user_rem = obtener_usuario(remitente)
    user_dest = obtener_usuario(destino)
    if destino in user_rem.solicitudes_enviadas or remitente in user_dest.solicitudes_recibidas:
        return False
    if red.grafo.has_edge(remitente, destino):
        return False
    user_rem.solicitudes_enviadas.append(destino)
    user_dest.solicitudes_recibidas.append(remitente)
    red.guardar_datos()
    return True

def aceptar_solicitud(remitente, destino):
    if remitente not in red.grafo or destino not in red.grafo:
        return False
    user_rem = obtener_usuario(remitente)
    user_dest = obtener_usuario(destino)
    if remitente not in user_dest.solicitudes_recibidas:
        return False
    user_dest.solicitudes_recibidas.remove(remitente)
    user_rem.solicitudes_enviadas.remove(destino)
    red.grafo.add_edge(remitente, destino)
    red.guardar_datos()
    return True

def rechazar_solicitud(remitente, destino):
    if remitente not in red.grafo or destino not in red.grafo:
        return False
    user_rem = obtener_usuario(remitente)
    user_dest = obtener_usuario(destino)
    if remitente not in user_dest.solicitudes_recibidas:
        return False
    user_dest.solicitudes_recibidas.remove(remitente)
    user_rem.solicitudes_enviadas.remove(destino)
    red.guardar_datos()
    return True

def editar_perfil(username, nombre, fecha_nacimiento, intereses, privacidad):
    usuario = obtener_usuario(username)
    usuario.datos_personales["nombre"] = nombre
    usuario.datos_personales["fecha_nacimiento"] = fecha_nacimiento
    usuario.intereses = intereses
    usuario.privacidad = privacidad
    red.guardar_datos()

def lista_amigos(username):
    if username not in red.grafo:
        return []
    return list(red.grafo.neighbors(username))

def eliminar_amigo(usuario1, usuario2):
    if red.grafo.has_edge(usuario1, usuario2):
        red.grafo.remove_edge(usuario1, usuario2)
        red.guardar_datos()
