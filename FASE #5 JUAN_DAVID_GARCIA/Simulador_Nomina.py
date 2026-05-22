import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# --------------------------------
# CLASE GESTION EMPLEADOS
# --------------------------------
class GestionEmpleados:
    def __init__(self, identificacion, nombre, genero, cargo, dias, valor_dia, fecha):
        self.identificacion = identificacion
        self.nombre = nombre
        self.genero = genero
        self.cargo = cargo
        self.dias = dias
        self.valor_dia = valor_dia
        self.fecha = fecha

    def calcular_nomina(self):
        return self.dias * self.valor_dia


# --------------------------------
# VALORES POR CARGO
# --------------------------------
valores_cargo = {
    "Servicios Generales": 40000,
    "Administrativo": 50000,
    "Electricista": 60000,
    "Mecánico": 80000,
    "Soldador": 90000
}

empleado_guardado = None


# --------------------------------
# VENTANA REGISTRO
# --------------------------------
def abrir_registro():
    global empleado_guardado

    ventana = tk.Tk()
    ventana.title("Registro de Empleados - Constructora Mejor")
    ventana.geometry("500x560")
    ventana.configure(bg="#f0f8ff")
    ventana.resizable(False, False)

    # ---- TÍTULO ----
    tk.Label(
        ventana,
        text="CONSTRUCTORA MEJOR",
        font=("Arial", 15, "bold"),
        bg="#003366",
        fg="white",
        width=40,
        pady=8
    ).pack(fill=tk.X)

    tk.Label(
        ventana,
        text="Registro de Empleado",
        font=("Arial", 12),
        bg="#f0f8ff"
    ).pack(pady=(10, 0))

    # ---- FRAME DATOS PERSONALES ----
    frame1 = ttk.LabelFrame(ventana, text=" Datos Personales ", padding=10)
    frame1.pack(fill=tk.X, padx=20, pady=10)

    ttk.Label(frame1, text="Identificación:").grid(row=0, column=0, sticky=tk.W, pady=4)
    entrada_id = ttk.Entry(frame1, width=25)
    entrada_id.grid(row=0, column=1, padx=10, pady=4)

    ttk.Label(frame1, text="Nombre Completo:").grid(row=1, column=0, sticky=tk.W, pady=4)
    entrada_nombre = ttk.Entry(frame1, width=25)
    entrada_nombre.grid(row=1, column=1, padx=10, pady=4)

    ttk.Label(frame1, text="Género:").grid(row=2, column=0, sticky=tk.W, pady=4)
    genero = tk.StringVar()
    frame_radio = ttk.Frame(frame1)
    frame_radio.grid(row=2, column=1, sticky=tk.W, padx=10)

    ttk.Radiobutton(frame_radio, text="Masculino", variable=genero, value="Masculino").pack(side=tk.LEFT)
    ttk.Radiobutton(frame_radio, text="Femenino", variable=genero, value="Femenino").pack(side=tk.LEFT, padx=10)

    # ---- FRAME DATOS LABORALES ----
    frame2 = ttk.LabelFrame(ventana, text=" Datos Laborales ", padding=10)
    frame2.pack(fill=tk.X, padx=20, pady=5)

    ttk.Label(frame2, text="Cargo:").grid(row=0, column=0, sticky=tk.W, pady=4)
    cargo = tk.StringVar()
    combo_cargo = ttk.Combobox(
        frame2,
        textvariable=cargo,
        values=list(valores_cargo.keys()),
        state="readonly",
        width=22
    )
    combo_cargo.grid(row=0, column=1, padx=10, pady=4)

    ttk.Label(frame2, text="Valor Día (Auto):").grid(row=1, column=0, sticky=tk.W, pady=4)
    entrada_valor = ttk.Entry(frame2, width=25, state="readonly")
    entrada_valor.grid(row=1, column=1, padx=10, pady=4)

    ttk.Label(frame2, text="Días Trabajados:").grid(row=2, column=0, sticky=tk.W, pady=4)
    entrada_dias = ttk.Entry(frame2, width=25)
    entrada_dias.grid(row=2, column=1, padx=10, pady=4)

    ttk.Label(frame2, text="Fecha Registro:").grid(row=3, column=0, sticky=tk.W, pady=4)
    fecha = datetime.now().strftime("%d/%m/%Y")
    ttk.Label(frame2, text=fecha, font=("Arial", 10, "bold")).grid(row=3, column=1, sticky=tk.W, padx=10)

    # Auto-completar valor día al seleccionar cargo
    def actualizar_valor(*args):
        if cargo.get() in valores_cargo:
            v = valores_cargo[cargo.get()]
            entrada_valor.config(state="normal")
            entrada_valor.delete(0, tk.END)
            entrada_valor.insert(0, f"$ {v:,}")
            entrada_valor.config(state="readonly")

    cargo.trace_add("write", actualizar_valor)

    # ---- FUNCIONES BOTONES ----
    def guardar():
        global empleado_guardado
        try:
            if not entrada_id.get().strip():
                raise ValueError("Identificación es obligatoria")

            if not entrada_nombre.get().strip():
                raise ValueError("Nombre es obligatorio")

            if not genero.get():
                raise ValueError("Seleccione un género")

            if not cargo.get():
                raise ValueError("Seleccione un cargo")

            dias = int(entrada_dias.get())
            if dias <= 0 or dias > 30:
                raise ValueError("Días trabajados: entre 1 y 30")

            empleado_guardado = GestionEmpleados(
                entrada_id.get().strip(),
                entrada_nombre.get().strip(),
                genero.get(),
                cargo.get(),
                dias,
                valores_cargo[cargo.get()],
                fecha
            )

            messagebox.showinfo("Éxito", "Registro guardado correctamente")

        except ValueError as e:
            messagebox.showerror("Error de validación", str(e))

    def mostrar_reporte():
        if empleado_guardado is None:
            messagebox.showwarning("Advertencia", "Primero guarde un registro")
            return

        total = empleado_guardado.calcular_nomina()

        reporte = tk.Toplevel(ventana)
        reporte.title("Reporte de Nómina")
        reporte.geometry("400x420")
        reporte.configure(bg="#f5f5f5")
        reporte.resizable(False, False)

        tk.Label(
            reporte,
            text="REPORTE DE NÓMINA",
            font=("Arial", 15, "bold"),
            bg="#003366",
            fg="white",
            width=35,
            pady=8
        ).pack(fill=tk.X)

        frame_rep = ttk.Frame(reporte, padding=20)
        frame_rep.pack(fill=tk.BOTH)

        datos = [
            ("Identificación:", empleado_guardado.identificacion),
            ("Nombre:", empleado_guardado.nombre),
            ("Género:", empleado_guardado.genero),
            ("Cargo:", empleado_guardado.cargo),
            ("Días Trabajados:", str(empleado_guardado.dias)),
            ("Valor Día:", f"$ {empleado_guardado.valor_dia:,}"),
            ("Fecha Registro:", empleado_guardado.fecha),
        ]

        for i, (etiqueta, valor) in enumerate(datos):
            ttk.Label(frame_rep, text=etiqueta, font=("Arial", 10, "bold")).grid(row=i, column=0, sticky=tk.W, pady=3)
            ttk.Label(frame_rep, text=valor, font=("Arial", 10)).grid(row=i, column=1, sticky=tk.W, padx=15, pady=3)

        tk.Label(
            reporte,
            text=f"TOTAL A PAGAR: $ {total:,}",
            font=("Arial", 14, "bold"),
            fg="green",
            bg="#f5f5f5"
        ).pack(pady=15)

        ttk.Button(reporte, text="Cerrar", command=reporte.destroy).pack(pady=5)

    def salir():
        if messagebox.askyesno("Salir", "¿Desea salir de la aplicación?"):
            ventana.destroy()

    # ---- FRAME BOTONES ----
    frame_btn = ttk.Frame(ventana)
    frame_btn.pack(pady=15)

    ttk.Button(frame_btn, text="Guardar Registro", command=guardar).grid(row=0, column=0, padx=8, ipadx=5)
    ttk.Button(frame_btn, text="Calcular Nómina / Reporte", command=mostrar_reporte).grid(row=0, column=1, padx=8, ipadx=5)
    ttk.Button(frame_btn, text="Salir", command=salir).grid(row=0, column=2, padx=8, ipadx=5)

    ventana.mainloop()


if __name__ == "__main__":
    abrir_registro()