import tkinter as tk
from tkinter import messagebox
from usuario.Usuario import Usuario
from formularios.FrmDashboard import FrmDashboard

class FrmLogin(tk.Frame):  # Asegúrate de heredar de tk.Frame
    def __init__(self, master, show_register_callback, usuarios):
        super().__init__(master)  # Llamamos al constructor de la clase base (tk.Frame)
        self.master = master
        self.show_register_callback = show_register_callback
        self.usuarios = usuarios
        self.create_widgets()

    def create_widgets(self):
        self.nickname_label = tk.Label(self, text="Nickname:")
        self.nickname_label.pack()
        self.nickname_entry = tk.Entry(self)
        self.nickname_entry.pack()

        self.clave_label = tk.Label(self, text="Clave:")
        self.clave_label.pack()
        self.clave_entry = tk.Entry(self, show="*")
        self.clave_entry.pack()

        self.ingresar_button = tk.Button(self, text="Ingresar", command=self.ingresar_usuario)
        self.ingresar_button.pack()

        self.registrar_button = tk.Button(self, text="Registrar", command=self.show_register_callback)
        self.registrar_button.pack()

    def ingresar_usuario(self):
        nickname = self.nickname_entry.get()
        clave = self.clave_entry.get()
        usuario = Usuario.validarUsuario(nickname, clave, self.usuarios)
        if usuario:
            messagebox.showinfo("Bienvenido", f"Bienvenido {usuario.nombre} {usuario.apellidos}")
            self.show_dashboard(usuario)
        else:
            messagebox.showerror("Error", "Usuario o clave incorrectos.")

    def show_dashboard(self, usuario):
        self.master.pack_forget()
        FrmDashboard(self.master, usuario).display()

    def show_dashboard(self, usuario):
        self.master.pack_forget()
        FrmDashboard(self.master, usuario).display()

