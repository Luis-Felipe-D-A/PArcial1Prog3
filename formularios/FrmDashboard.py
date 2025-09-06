import tkinter as tk

class FrmDashboard:
    def __init__(self, master, usuario):
        self.master = master
        self.usuario = usuario
        self.create_widgets()

    def create_widgets(self):
        self.welcome_label = tk.Label(self.master, text=f"Bienvenido, {self.usuario.nombre} {self.usuario.apellidos}")
        self.welcome_label.pack()

        self.image_label = tk.Label(self.master, text="Imagen por defecto")
        self.image_label.pack()

    def display(self):
        self.create_widgets()
        self.master.mainloop()
