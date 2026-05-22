import tkinter as tk
from tkinter import ttk, messagebox
from estructuras_datos import Pila, Cola, Lista
from afiliado import Afiliado

class MainForm:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Caja Compensdote - Control de Afiliados")
        self.root.geometry("1100x650")
        self.root.resizable(False, False)

        self.pila = Pila()
        self.cola = Cola()
        self.lista = Lista()

        self.modalidad_var = tk.StringVar(value="Empleado")

        self.crear_interfaz()
        self.root.mainloop()

    def crear_interfaz(self):
        titulo = tk.Label(
            self.root,
            text="Caja Compensdote - Control de Afiliados",
            font=("Arial", 16, "bold")
        )
        titulo.pack(pady=10)

        frame_form = tk.Frame(self.root)
        frame_form.pack(pady=10)

        tk.Label(frame_form, text="Ver estructura:", width=18, anchor="w").grid(row=0, column=0, padx=5, pady=5)
        self.combo_estructura = ttk.Combobox(
            frame_form,
            values=["Pila", "Cola", "Lista"],
            state="readonly",
            width=27
        )
        self.combo_estructura.grid(row=0, column=1, padx=5, pady=5)
        self.combo_estructura.bind("<<ComboboxSelected>>", lambda e: self.actualizar_treeview())

        tk.Label(frame_form, text="Tipo identificación:", width=18, anchor="w").grid(row=1, column=0, padx=5, pady=5)
        self.tipo_id = ttk.Combobox(
            frame_form,
            values=["CC", "CE", "NUIP", "PAS"],
            state="readonly",
            width=27
        )
        self.tipo_id.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="Número identificación:", width=18, anchor="w").grid(row=2, column=0, padx=5, pady=5)
        self.num_id = tk.Entry(frame_form, width=30)
        self.num_id.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="Nombre completo:", width=18, anchor="w").grid(row=3, column=0, padx=5, pady=5)
        self.nombre = tk.Entry(frame_form, width=30)
        self.nombre.grid(row=3, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="Ingresos actuales:", width=18, anchor="w").grid(row=4, column=0, padx=5, pady=5)
        self.ingresos = tk.Entry(frame_form, width=30)
        self.ingresos.grid(row=4, column=1, padx=5, pady=5)
        self.ingresos.bind("<KeyRelease>", lambda e: self.calcular_tarifa())

        tk.Label(frame_form, text="Servicio deseado:", width=18, anchor="w").grid(row=5, column=0, padx=5, pady=5)
        self.servicio = ttk.Combobox(
            frame_form,
            values=[
                "Subsidio de desempleo",
                "Ingreso a parque",
                "Curso de formación",
                "Paquete de viaje",
                "Medicina preventiva"
            ],
            state="readonly",
            width=27
        )
        self.servicio.grid(row=5, column=1, padx=5, pady=5)
        self.servicio.bind("<<ComboboxSelected>>", lambda e: self.calcular_tarifa())

        tk.Label(frame_form, text="Modalidad empleo:", width=18, anchor="w").grid(row=6, column=0, padx=5, pady=5)

        frame_radio = tk.Frame(frame_form)
        frame_radio.grid(row=6, column=1, padx=5, pady=5, sticky="w")

        tk.Radiobutton(
            frame_radio,
            text="Empleado",
            variable=self.modalidad_var,
            value="Empleado",
            command=self.calcular_tarifa
        ).pack(side=tk.LEFT)

        tk.Radiobutton(
            frame_radio,
            text="Independiente",
            variable=self.modalidad_var,
            value="Independiente",
            command=self.calcular_tarifa
        ).pack(side=tk.LEFT, padx=10)

        tk.Label(frame_form, text="Tarifa afiliación:", width=18, anchor="w").grid(row=7, column=0, padx=5, pady=5)
        self.tarifa = tk.Entry(frame_form, width=30, state="readonly")
        self.tarifa.grid(row=7, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="Fecha afiliación:", width=18, anchor="w").grid(row=8, column=0, padx=5, pady=5)
        self.fecha = tk.Entry(frame_form, width=30)
        self.fecha.grid(row=8, column=1, padx=5, pady=5)
        self.fecha.insert(0, "16/04/2026")

        tk.Label(frame_form, text="Reporte:", width=18, anchor="w").grid(row=9, column=0, padx=5, pady=5)
        self.reporte = tk.Entry(frame_form, width=50, state="readonly")
        self.reporte.grid(row=9, column=1, columnspan=2, padx=5, pady=5)

        frame_botones = tk.Frame(self.root)
        frame_botones.pack(pady=10)

        tk.Button(frame_botones, text="Registrar", width=12, command=self.registrar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Reporte", width=12, command=self.generar_reporte).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Eliminar", width=12, command=self.eliminar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.limpiar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Salir", width=12, command=self.root.quit).pack(side=tk.LEFT, padx=5)

        frame_tabla = tk.Frame(self.root)
        frame_tabla.pack(pady=15)

        columnas = ("tipo_id", "num_id", "nombre", "ingresos", "servicio", "modalidad", "tarifa", "fecha")
        self.tree = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=12)

        self.tree.heading("tipo_id", text="Tipo ID")
        self.tree.heading("num_id", text="N° ID")
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("ingresos", text="Ingresos")
        self.tree.heading("servicio", text="Servicio")
        self.tree.heading("modalidad", text="Modalidad")
        self.tree.heading("tarifa", text="Tarifa")
        self.tree.heading("fecha", text="Fecha")

        self.tree.column("tipo_id", width=70)
        self.tree.column("num_id", width=100)
        self.tree.column("nombre", width=180)
        self.tree.column("ingresos", width=100)
        self.tree.column("servicio", width=170)
        self.tree.column("modalidad", width=100)
        self.tree.column("tarifa", width=100)
        self.tree.column("fecha", width=90)

        self.tree.pack()

    def calcular_tarifa(self):
        try:
            ingresos = float(self.ingresos.get())
            modalidad = self.modalidad_var.get()
            servicio = self.servicio.get()

            tarifa = 0

            if modalidad == "Empleado":
                if 1000000 <= ingresos <= 2000000:
                    tarifa = 45000
                elif ingresos <= 3000000:
                    tarifa = 60000
                elif ingresos <= 4000000:
                    tarifa = 75000
                elif ingresos <= 5000000:
                    tarifa = 90000
                else:
                    tarifa = 150000

            elif modalidad == "Independiente":
                if 1000000 <= ingresos <= 2000000:
                    tarifa = 10000
                elif ingresos <= 3000000:
                    tarifa = 20000
                elif ingresos <= 4000000:
                    tarifa = 30000
                elif ingresos <= 5000000:
                    tarifa = 40000
                else:
                    tarifa = 80000

            if servicio == "Ingreso a parque":
                tarifa += 2500
            elif servicio == "Curso de formación":
                tarifa += 7500
            elif servicio == "Paquete de viaje":
                tarifa += 10000
            elif servicio == "Medicina preventiva":
                tarifa += ingresos * 0.10

            self.tarifa.config(state="normal")
            self.tarifa.delete(0, tk.END)
            self.tarifa.insert(0, str(int(tarifa)))
            self.tarifa.config(state="readonly")

        except ValueError:
            self.tarifa.config(state="normal")
            self.tarifa.delete(0, tk.END)
            self.tarifa.config(state="readonly")

    def validar_campos(self):
        if self.combo_estructura.get() == "":
            messagebox.showerror("Error", "Debe seleccionar una estructura")
            return False

        if self.tipo_id.get() == "":
            messagebox.showerror("Error", "Debe seleccionar el tipo de identificación")
            return False

        if self.num_id.get().strip() == "":
            messagebox.showerror("Error", "Debe ingresar el número de identificación")
            return False

        if not self.num_id.get().isdigit():
            messagebox.showerror("Error", "El número de identificación debe contener solo números")
            return False

        if self.nombre.get().strip() == "":
            messagebox.showerror("Error", "Debe ingresar el nombre")
            return False

        nombre_limpio = self.nombre.get().replace(" ", "")
        if not nombre_limpio.isalpha():
            messagebox.showerror("Error", "El nombre debe contener solo letras")
            return False

        if self.ingresos.get().strip() == "":
            messagebox.showerror("Error", "Debe ingresar los ingresos")
            return False

        try:
            float(self.ingresos.get())
        except ValueError:
            messagebox.showerror("Error", "Los ingresos deben ser numéricos")
            return False

        if self.servicio.get() == "":
            messagebox.showerror("Error", "Debe seleccionar el servicio deseado")
            return False

        if self.tarifa.get().strip() == "":
            messagebox.showerror("Error", "Debe calcularse la tarifa")
            return False

        if self.fecha.get().strip() == "":
            messagebox.showerror("Error", "Debe ingresar la fecha de afiliación")
            return False

        return True

    def registrar(self):
        if not self.validar_campos():
            return

        afiliado = Afiliado(
            self.tipo_id.get(),
            self.num_id.get(),
            self.nombre.get(),
            self.ingresos.get(),
            self.servicio.get(),
            self.modalidad_var.get(),
            self.tarifa.get(),
            self.fecha.get()
        )

        estructura = self.combo_estructura.get()

        if estructura == "Pila":
            self.pila.apilar(afiliado)
        elif estructura == "Cola":
            self.cola.encolar(afiliado)
        elif estructura == "Lista":
            self.lista.agregar(afiliado)

        self.actualizar_treeview()
        messagebox.showinfo("Éxito", "Afiliado registrado correctamente")
        self.limpiar_campos()

    def obtener_datos_estructura(self):
        estructura = self.combo_estructura.get()

        if estructura == "Pila":
            return self.pila.datos
        elif estructura == "Cola":
            return self.cola.datos
        elif estructura == "Lista":
            return self.lista.datos
        else:
            return []

    def actualizar_treeview(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        datos = self.obtener_datos_estructura()

        for afiliado in datos:
            self.tree.insert("", tk.END, values=(
                afiliado.tipo_identificacion,
                afiliado.numero_identificacion,
                afiliado.nombre,
                afiliado.ingresos,
                afiliado.servicio_deseado,
                afiliado.modalidad_empleo,
                afiliado.tarifa_afiliacion,
                afiliado.fecha_afiliacion
            ))

    def generar_reporte(self):
        estructura = self.combo_estructura.get()

        if estructura == "Pila":
            valor = self.pila.suma_tarifas()
            texto = f"Suma de tarifas en la pila: {valor}"
        elif estructura == "Cola":
            valor = self.cola.cantidad()
            texto = f"Cantidad de registros en la cola: {valor}"
        elif estructura == "Lista":
            valor = self.lista.promedio_ingresos()
            texto = f"Promedio de ingresos en la lista: {valor:.2f}"
        else:
            texto = "Seleccione una estructura"

        self.reporte.config(state="normal")
        self.reporte.delete(0, tk.END)
        self.reporte.insert(0, texto)
        self.reporte.config(state="readonly")

    def eliminar(self):
        estructura = self.combo_estructura.get()

        if estructura == "":
            messagebox.showerror("Error", "Seleccione una estructura")
            return

        confirmar = messagebox.askyesno("Confirmar", "¿Desea eliminar el registro?")
        if not confirmar:
            return

        eliminado = None

        if estructura == "Pila":
            eliminado = self.pila.desapilar()

        elif estructura == "Cola":
            eliminado = self.cola.desencolar()

        elif estructura == "Lista":
            num_id = self.num_id.get().strip()
            if num_id == "":
                messagebox.showerror("Error", "Para lista debe digitar primero el número de identificación")
                return
            eliminado = self.lista.eliminar_por_id(num_id)

        if eliminado:
            messagebox.showinfo("Éxito", "Registro eliminado correctamente")
        else:
            messagebox.showwarning("Advertencia", "No se encontró un registro para eliminar")

        self.actualizar_treeview()

    def limpiar_campos(self):
        self.tipo_id.set("")
        self.num_id.delete(0, tk.END)
        self.nombre.delete(0, tk.END)
        self.ingresos.delete(0, tk.END)
        self.servicio.set("")
        self.modalidad_var.set("Empleado")

        self.tarifa.config(state="normal")
        self.tarifa.delete(0, tk.END)
        self.tarifa.config(state="readonly")

        self.fecha.delete(0, tk.END)
        self.fecha.insert(0, "16/04/2026")

    def limpiar(self):
        self.limpiar_campos()

        self.reporte.config(state="normal")
        self.reporte.delete(0, tk.END)
        self.reporte.config(state="readonly")


if __name__ == "__main__":
    MainForm()

    #FIN..............