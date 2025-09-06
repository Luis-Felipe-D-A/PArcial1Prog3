import tkinter as tk
from tkinter import messagebox
from usuario.Usuario import Usuario

class FrmRegUser(tk.Frame):  
    def __init__(self, master, show_login_callback, usuarios):
        super().__init__(master)  
        self.master = master
        self.show_login_callback = show_login_callback
        self.usuarios = usuarios
        self.create_widgets()

    def create_widgets(self):
        self.nombre_label = tk.Label(self, text="Nombre:")
        self.nombre_label.pack()
        self.nombre_entry = tk.Entry(self)
        self.nombre_entry.pack()

        self.apellidos_label = tk.Label(self, text="Apellidos:")
        self.apellidos_label.pack()
        self.apellidos_entry = tk.Entry(self)
        self.apellidos_entry.pack()

        self.email_label = tk.Label(self, text="Email:")
        self.email_label.pack()
        self.email_entry = tk.Entry(self)
        self.email_entry.pack()

        self.nickname_label = tk.Label(self, text="Nickname:")
        self.nickname_label.pack()
        self.nickname_entry = tk.Entry(self)
        self.nickname_entry.pack()

        self.clave_label = tk.Label(self, text="Clave:")
        self.clave_label.pack()
        self.clave_entry = tk.Entry(self, show="*")
        self.clave_entry.pack()

        self.registrar_button = tk.Button(self, text="Registrar", command=self.registrar_usuario)
        self.registrar_button.pack()

    def registrar_usuario(self):
        nombre = self.nombre_entry.get()
        apellidos = self.apellidos_entry.get()
        email = self.email_entry.get()
        nickname = self.nickname_entry.get()
        clave = self.clave_entry.get()
        Usuario.guardarUsuario(nombre, apellidos, email, nickname, clave, self.usuarios)
        messagebox.showinfo("Éxito", "Usuario registrado con éxito.")
        self.show_login_callback()


