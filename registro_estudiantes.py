import tkinter as tk
from tkinter import ttk, messagebox


class SistemaEstudiantes:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión e Inscripción de Estudiantes")
        self.root.geometry("580x480")
        self.root.resizable(False, False)

        # Lista para almacenar registros
        self.estudiantes = []

        # Configuración de columnas principales para centrar y dar margen
        self.root.columnconfigure(0, weight=1)
        self.root.columnconfigure(1, weight=2)

        self.crear_widgets()

    def crear_widgets(self):
        # --- TÍTULO ---
        lbl_titulo = tk.Label(
            self.root,
            text="Formulario de Inscripción Universitaria",
            font=("Arial", 14, "bold"),
            fg="#2c3e50",
        )
        lbl_titulo.grid(row=0, column=0, columnspan=2, pady=(15, 15))

        # --- CAMPOS DE TEXTO (Entry) ---
        tk.Label(self.root, text="Nombre:", font=("Arial", 10, "bold")).grid(
            row=1, column=0, sticky="e", padx=10, pady=5
        )
        self.entry_nombre = tk.Entry(self.root, width=30)
        self.entry_nombre.grid(row=1, column=1, sticky="w", padx=10, pady=5)

        tk.Label(self.root, text="Apellido:", font=("Arial", 10, "bold")).grid(
            row=2, column=0, sticky="e", padx=10, pady=5
        )
        self.entry_apellido = tk.Entry(self.root, width=30)
        self.entry_apellido.grid(row=2, column=1, sticky="w", padx=10, pady=5)

        # --- 1. COMBOBOX (Selección de Carrera) ---
        tk.Label(self.root, text="Carrera:", font=("Arial", 10, "bold")).grid(
            row=3, column=0, sticky="e", padx=10, pady=5
        )
        carreras = ("Ingeniería de Software", "Contabilidad", "Derecho")
        self.combo_carrera = ttk.Combobox(
            self.root, values=carreras, state="readonly", width=27
        )
        self.combo_carrera.current(0)  # Selecciona la primera por defecto
        self.combo_carrera.grid(row=3, column=1, sticky="w", padx=10, pady=5)

        # --- 2. RADIOBUTTON (Selección única: Modalidad) ---
        tk.Label(self.root, text="Modalidad:", font=("Arial", 10, "bold")).grid(
            row=4, column=0, sticky="e", padx=10, pady=5
        )
        frame_radio = tk.Frame(self.root)
        frame_radio.grid(row=4, column=1, sticky="w", padx=10, pady=5)

        self.var_modalidad = tk.StringVar(value="Presencial")
        tk.Radiobutton(
            frame_radio,
            text="Presencial",
            variable=self.var_modalidad,
            value="Presencial",
        ).grid(row=0, column=0, padx=(0, 10))
        tk.Radiobutton(
            frame_radio,
            text="Virtual",
            variable=self.var_modalidad,
            value="Virtual",
        ).grid(row=0, column=1)

        # --- 3. CHECKBUTTON (Selección múltiple: Documentos/Servicios) ---
        tk.Label(
            self.root, text="Requisitos entregados:", font=("Arial", 10, "bold")
        ).grid(row=5, column=0, sticky="ne", padx=10, pady=5)
        frame_check = tk.Frame(self.root)
        frame_check.grid(row=5, column=1, sticky="w", padx=10, pady=5)

        self.chk_record = tk.BooleanVar()
        self.chk_acta = tk.BooleanVar()
        self.chk_beca = tk.BooleanVar()

        tk.Checkbutton(
            frame_check, text="Récord de notas", variable=self.chk_record
        ).grid(row=0, column=0, sticky="w")
        tk.Checkbutton(
            frame_check, text="Acta de nacimiento", variable=self.chk_acta
        ).grid(row=1, column=0, sticky="w")
        tk.Checkbutton(
            frame_check, text="Solicita Beca", variable=self.chk_beca
        ).grid(row=2, column=0, sticky="w")

        # --- BOTONES DE ACCIÓN ---
        frame_botones = tk.Frame(self.root)
        frame_botones.grid(row=6, column=0, columnspan=2, pady=15)

        btn_registrar = tk.Button(
            frame_botones,
            text="Registrar Estudiante",
            bg="#27ae60",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.registrar_estudiante,
        )
        btn_registrar.grid(row=0, column=0, padx=10)

        btn_ver = tk.Button(
            frame_botones,
            text="Ver Detalles",
            bg="#2980b9",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.ver_detalles,
        )
        btn_ver.grid(row=0, column=1, padx=10)

        # --- 4. LISTBOX (Lista de estudiantes registrados) ---
        tk.Label(
            self.root, text="Estudiantes Registrados:", font=("Arial", 10, "bold")
        ).grid(row=7, column=0, columnspan=2, sticky="w", padx=25)

        self.listbox_estudiantes = tk.Listbox(self.root, width=65, height=6)
        self.listbox_estudiantes.grid(
            row=8, column=0, columnspan=2, padx=25, pady=(5, 15)
        )

    # --- FUNCIONALIDADES Y 5. MESSAGEBOX ---
    def registrar_estudiante(self):
        nombre = self.entry_nombre.get().strip()
        apellido = self.entry_apellido.get().strip()
        carrera = self.combo_carrera.get()
        modalidad = self.var_modalidad.get()

        # Validación con Messagebox de Advertencia
        if not nombre or not apellido:
            messagebox.showwarning(
                "Campos incompletos",
                "Por favor, ingrese el nombre y el apellido del estudiante.",
            )
            return

        # Validar documentos marcados en Checkbuttons
        docs = []
        if self.chk_record.get():
            docs.append("Récord")
        if self.chk_acta.get():
            docs.append("Acta")
        if self.chk_beca.get():
            docs.append("Con Beca")
        estado_docs = ", ".join(docs) if docs else "Sin documentos"

        # Guardar datos y actualizar Listbox
        registro = {
            "nombre": nombre,
            "apellido": apellido,
            "carrera": carrera,
            "modalidad": modalidad,
            "extras": estado_docs,
        }
        self.estudiantes.append(registro)
        self.listbox_estudiantes.insert(
            tk.END, f"{nombre} {apellido} - {carrera} ({modalidad})"
        )

        # Limpiar campos
        self.entry_nombre.delete(0, tk.END)
        self.entry_apellido.delete(0, tk.END)
        self.chk_record.set(False)
        self.chk_acta.set(False)
        self.chk_beca.set(False)

        # Confirmación con Messagebox de Información
        messagebox.showinfo(
            "Registro Exitoso",
            f"El estudiante {nombre} {apellido} ha sido inscrito correctamente.",
        )

    def ver_detalles(self):
        seleccion = self.listbox_estudiantes.curselection()

        if not seleccion:
            messagebox.showerror(
                "Error de selección",
                "Seleccione un estudiante de la lista para ver sus detalles.",
            )
            return

        indice = seleccion[0]
        est = self.estudiantes[indice]

        info = (
            f"Estudiante: {est['nombre']} {est['apellido']}\n"
            f"Carrera: {est['carrera']}\n"
            f"Modalidad: {est['modalidad']}\n"
            f"Documentos/Estado: {est['extras']}"
        )
        messagebox.showinfo("Ficha del Estudiante", info)


if __name__ == "__main__":
    ventana = tk.Tk()
    app = SistemaEstudiantes(ventana)
    ventana.mainloop()
