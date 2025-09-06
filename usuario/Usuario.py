# usuario/Usuario.py
class Usuario:
    def __init__(self, nombre, apellidos, email, nickname, clave):
        self.nombre = nombre
        self.apellidos = apellidos
        self.email = email
        self.nickname = nickname
        self.clave = clave

    @staticmethod
    def guardarUsuario(nombre, apellidos, email, nickname, clave, usuarios):
        """Guarda un nuevo usuario en la lista de usuarios."""
        usuario = Usuario(nombre, apellidos, email, nickname, clave)
        usuarios.append(usuario)

    @staticmethod
    def validarUsuario(nickname, clave, usuarios):
    
        for usuario in usuarios:
            if usuario.nickname == nickname and usuario.clave == clave:
                return usuario
        return None
