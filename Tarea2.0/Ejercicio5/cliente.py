class Cliente:
    """Clase base para representar a un cliente regular"""
    def __init__(self, cliente_id, nombre, contacto):
        self.cliente_id = cliente_id
        self.nombre = nombre
        self.contacto = contacto


    def obtener_descuento(self):
        """Descuento para cliente regular (0%)"""
        return 0


    def tipo(self):
        """Tipo de cliente"""
        return "Regular"


class ClienteVIP(Cliente):
    """Clase para representar a un cliente VIP, hereda de Cliente"""
    def __init__(self, cliente_id, nombre, contacto, descuento):
        super().__init__(cliente_id, nombre, contacto)
        self.descuento_especial = descuento


    def obtener_descuento(self):
        """Descuento especial para cliente VIP"""
        return self.descuento_especial


    def tipo(self):
        return "VIP"


