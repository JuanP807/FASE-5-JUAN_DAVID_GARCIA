import tkinter as tk
from tkinter import messagebox
import subprocess
import os
import sys

from main_form import MainForm
from VENTANA_PRINCIPAL import principal

class EvaluacionFinal:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Evaluación Final")
        self.root.geometry("500x350")
        self.root.configure(bg="#f0f0f0")

        tk.Label(
            self.root,
            text="APLICACIÓN: EVALUACIÓN FINAL",
            font=("Arial", 16, "bold"),
            bg="#f0f0f0"
        ).pack(pady=15)

        tk.Label(
            self.root,
            text="Estudiante: Juan David García Páez",
            font=("Arial", 12),
            bg="#f0f0f0"
        ).pack(pady=5)

        tk.Label(
            self.root,
            text="Ingrese la contraseña:",
            font=("Arial", 12),
            bg="#f0f0f0"
        ).pack(pady=10)

        self.entry_clave = tk.Entry(self.root, show="*", width=25, font=("Arial", 12))
        self.entry_clave.pack(pady=5)

        tk.Button(
            self.root,
            text="Ingresar",
            width=18,
            bg="#00eeff",
            font=("Arial", 11, "bold"),
            command=self.validar_clave
        ).pack(pady=20)

        tk.Button(
            self.root,
            text="Salir",
            width=18,
            bg="#f08080",
            font=("Arial", 11, "bold"),
            command=self.root.destroy
        ).pack()

        self.root.mainloop()

    def validar_clave(self):
        if self.entry_clave.get() == "8246":
            self.root.destroy()
            self.abrir_menu()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta")

    def abrir_menu(self):
        self.menu = tk.Tk()
        self.menu.title("Menú Principal")
        self.menu.geometry("450x320")
        self.menu.configure(bg="#f0f0f0")

        tk.Label(
            self.menu,
            text="MENÚ DE OPCIONES",
            font=("Arial", 16, "bold"),
            bg="#f0f0f0"
        ).pack(pady=15)

        tk.Button(
            self.menu,
            text="1. Aplicación Fase 2",
            width=28,
            command=self.abrir_fase2
        ).pack(pady=8)

        tk.Button(
            self.menu,
            text="2. Aplicación Fase 3",
            width=28,
            command=self.abrir_fase3
        ).pack(pady=8)

        tk.Button(
            self.menu,
            text="3. Aplicación Fase 4",
            width=28,
            command=self.abrir_fase4
        ).pack(pady=8)

        tk.Button(
            self.menu,
            text="4. Salir",
            width=28,
            bg="#f08080",
            command=self.menu.destroy
        ).pack(pady=15)

        self.menu.mainloop()

    def abrir_fase2(self):
        ruta_script = os.path.join(os.path.dirname(__file__), "Simulador_Nomina.py")
        subprocess.Popen([sys.executable, ruta_script])

    def abrir_fase3(self):
        MainForm()

    def abrir_fase4(self):
        principal()

if __name__ == "__main__":
    EvaluacionFinal()