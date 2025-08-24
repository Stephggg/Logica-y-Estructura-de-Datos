import customtkinter as ctk
from tkinter import messagebox
import funciones
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class RedSocialApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Red Social Completa")
        self.geometry("950x750")
        self.usuario_actual = None
        self.frame_actual = None
        self.modo = "dark"

        self.categorias = [
            "musica", "libros", "videojuegos", "deportes", "peliculas",
            "arte", "ciencia", "historia", "tecnologia", "moda",
            "viajes", "comida", "animales", "naturaleza", "otros"
        ]

        self.topbar = ctk.CTkFrame(self, height=50, fg_color="#222831")
        self.topbar.pack(fill="x", side="top")
        self.titulo_label = ctk.CTkLabel(self.topbar, text="Red Social", font=ctk.CTkFont(size=28, weight="bold"))
        self.titulo_label.pack(side="left", padx=30, pady=10)

        self.init_login_frame()

    def toggle_modo(self):
        if self.modo == "dark":
            ctk.set_appearance_mode("light")
            self.modo_btn.configure(text="🌑 Modo Oscuro")
            self.modo = "light"
            self.topbar.configure(fg_color="#e0e0e0")
            self.titulo_label.configure(text_color="#222831")
        else:
            ctk.set_appearance_mode("dark")
            self.modo_btn.configure(text="🌙 Modo Claro")
            self.modo = "dark"
            self.topbar.configure(fg_color="#222831")
            self.titulo_label.configure(text_color="#fff")

    def limpiar_frame(self):
        if self.frame_actual:
            self.frame_actual.destroy()

    def init_login_frame(self):
        self.limpiar_frame()
        frame = ctk.CTkFrame(self, fg_color="#393e46")
        frame.pack(expand=True, fill="both", padx=120, pady=40)
        self.frame_actual = frame

        label = ctk.CTkLabel(frame, text="Iniciar Sesión", font=ctk.CTkFont(size=32, weight="bold"), text_color="#00adb5")
        label.pack(pady=30)

        self.login_user_entry = ctk.CTkEntry(frame, placeholder_text="Usuario", font=ctk.CTkFont(size=18), width=320)
        self.login_user_entry.pack(pady=12, ipadx=10, ipady=8)

        self.login_pass_entry = ctk.CTkEntry(frame, placeholder_text="Contraseña", show="*", font=ctk.CTkFont(size=18), width=320)
        self.login_pass_entry.pack(pady=12, ipadx=10, ipady=8)

        login_btn = ctk.CTkButton(frame, text="Iniciar Sesión", command=self.login, font=ctk.CTkFont(size=18), fg_color="#00adb5", hover_color="#007c80", width=200)
        login_btn.pack(pady=20)

        register_btn = ctk.CTkButton(frame, text="Crear Cuenta", command=self.init_register_frame, font=ctk.CTkFont(size=16), fg_color="#222831", hover_color="#393e46", width=160)
        register_btn.pack(pady=5)

    def login(self):
        user = self.login_user_entry.get().strip()
        password = self.login_pass_entry.get().strip()
        if not user or not password:
            messagebox.showerror("Error", "Ingrese usuario y contraseña.")
            return
        if funciones.autenticar_usuario(user, password):
            self.usuario_actual = user
            messagebox.showinfo("Bienvenido", f"Bienvenido {user}!")
            self.init_feed_frame()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos.")

    def init_register_frame(self):
        self.limpiar_frame()
        frame = ctk.CTkFrame(self, fg_color="#393e46")
        frame.pack(expand=True, fill="both", padx=80, pady=30)
        self.frame_actual = frame

        label = ctk.CTkLabel(frame, text="Registrar Usuario", font=ctk.CTkFont(size=32, weight="bold"), text_color="#00adb5")
        label.pack(pady=20)

        self.reg_user_entry = ctk.CTkEntry(frame, placeholder_text="Usuario", font=ctk.CTkFont(size=18), width=300)
        self.reg_user_entry.pack(pady=7, ipadx=10, ipady=7)

        self.reg_pass_entry = ctk.CTkEntry(frame, placeholder_text="Contraseña", show="*", font=ctk.CTkFont(size=18), width=300)
        self.reg_pass_entry.pack(pady=7, ipadx=10, ipady=7)

        self.reg_nombre_entry = ctk.CTkEntry(frame, placeholder_text="Nombre Completo", font=ctk.CTkFont(size=18), width=300)
        self.reg_nombre_entry.pack(pady=7, ipadx=10, ipady=7)

        self.reg_fecha_nac_entry = ctk.CTkEntry(frame, placeholder_text="Fecha de Nacimiento (DD-MM-YYYY)", font=ctk.CTkFont(size=18), width=300)
        self.reg_fecha_nac_entry.pack(pady=7, ipadx=10, ipady=7)

        intereses_label = ctk.CTkLabel(frame, text="Selecciona tus intereses y descríbelos:", font=ctk.CTkFont(size=18, weight="bold"), text_color="#00adb5")
        intereses_label.pack(pady=(18, 5))

        scroll_frame = ctk.CTkScrollableFrame(frame, width=700, height=220, fg_color="#222831")
        scroll_frame.pack(pady=5, padx=10, fill="x")

        self.interes_vars = {}
        self.interes_texts = {}
        for cat in self.categorias:
            row = ctk.CTkFrame(scroll_frame, fg_color="#393e46")
            row.pack(fill="x", pady=2, padx=5)
            var = ctk.BooleanVar()
            chk = ctk.CTkCheckBox(row, text=cat.capitalize(), variable=var, font=ctk.CTkFont(size=16))
            chk.pack(side="left", padx=5)
            txt = ctk.CTkEntry(row, placeholder_text=f"Describe tu interés en {cat}", width=350, font=ctk.CTkFont(size=15))
            txt.pack(side="left", padx=10)
            self.interes_vars[cat] = var
            self.interes_texts[cat] = txt

        priv_label = ctk.CTkLabel(frame, text="Opciones de privacidad:", font=ctk.CTkFont(size=18, weight="bold"), text_color="#00adb5")
        priv_label.pack(pady=(15, 5))
        priv_frame = ctk.CTkFrame(frame, fg_color="#222831")
        priv_frame.pack(pady=2)
        self.priv_nombre_var = ctk.BooleanVar(value=True)
        self.priv_edad_var = ctk.BooleanVar(value=True)
        priv_nombre_chk = ctk.CTkCheckBox(priv_frame, text="Mostrar nombre públicamente", variable=self.priv_nombre_var, font=ctk.CTkFont(size=15))
        priv_nombre_chk.pack(side="left", padx=10)
        priv_edad_chk = ctk.CTkCheckBox(priv_frame, text="Mostrar edad públicamente", variable=self.priv_edad_var, font=ctk.CTkFont(size=15))
        priv_edad_chk.pack(side="left", padx=10)

        reg_btn = ctk.CTkButton(frame, text="Registrar", command=self.registrar_usuario, font=ctk.CTkFont(size=18), fg_color="#00adb5", hover_color="#007c80", width=200)
        reg_btn.pack(pady=18)

        back_btn = ctk.CTkButton(frame, text="Volver al login", command=self.init_login_frame, font=ctk.CTkFont(size=16), fg_color="#222831", hover_color="#393e46", width=160)
        back_btn.pack(pady=5)

    def registrar_usuario(self):
        username = self.reg_user_entry.get().strip()
        password = self.reg_pass_entry.get().strip()
        nombre = self.reg_nombre_entry.get().strip()
        fecha_nac = self.reg_fecha_nac_entry.get().strip()

        if not username or not password or not nombre or not fecha_nac:
            messagebox.showerror("Error", "Complete todos los campos obligatorios.")
            return
        if len(username) < 3 or len(password) < 4:
            messagebox.showerror("Error", "Usuario o contraseña demasiado cortos.")
            return
        try:
            datetime.strptime(fecha_nac, "%d-%m-%Y")
        except:
            messagebox.showerror("Error", "Formato de fecha inválido. Use DD-MM-YYYY.")
            return

        intereses = {}
        for cat, var in self.interes_vars.items():
            if var.get():
                desc = self.interes_texts[cat].get().strip()
                if not desc:
                    messagebox.showerror("Error", f"Describe tu interés en {cat}.")
                    return
                intereses[cat] = desc

        if not intereses:
            messagebox.showerror("Error", "Selecciona al menos un interés y descríbelo.")
            return

        privacidad = {
            "nombre": self.priv_nombre_var.get(),
            "edad": self.priv_edad_var.get()
        }

        try:
            funciones.registrar_usuario(
                username, password,
                {"nombre": nombre, "fecha_nacimiento": fecha_nac},
                intereses, privacidad
            )
            messagebox.showinfo("Éxito", "Usuario registrado correctamente.")
            self.init_login_frame()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def init_feed_frame(self):
        self.limpiar_frame()
        frame = ctk.CTkFrame(self, fg_color="#393e46")
        frame.pack(expand=True, fill="both", padx=80, pady=30)
        self.frame_actual = frame

        label = ctk.CTkLabel(frame, text=f"¡Bienvenido, {self.usuario_actual}!", font=ctk.CTkFont(size=28, weight="bold"), text_color="#00adb5")
        label.pack(pady=20)

        btns_frame = ctk.CTkFrame(frame, fg_color="#222831")
        btns_frame.pack(pady=10)
        perfil_btn = ctk.CTkButton(btns_frame, text="Ver Perfil", command=self.init_profile_frame, font=ctk.CTkFont(size=16), fg_color="#00adb5", hover_color="#007c80", width=140)
        perfil_btn.pack(side="left", padx=10)
        amigos_btn = ctk.CTkButton(btns_frame, text="Amigos", command=self.init_friends_frame, font=ctk.CTkFont(size=16), fg_color="#00adb5", hover_color="#007c80", width=140)
        amigos_btn.pack(side="left", padx=10)
        logout_btn = ctk.CTkButton(btns_frame, text="Cerrar Sesión", command=self.logout, font=ctk.CTkFont(size=16), fg_color="#222831", hover_color="#393e46", width=140)
        logout_btn.pack(side="left", padx=10)

        rec_label = ctk.CTkLabel(frame, text="Personas que podrías conocer:", font=ctk.CTkFont(size=20, weight="bold"), text_color="#00adb5")
        rec_label.pack(pady=(30, 5))
        rec_frame = ctk.CTkFrame(frame, fg_color="#222831")
        rec_frame.pack(pady=5, padx=10, fill="x")
        recomendaciones = funciones.recomendar_amigos(self.usuario_actual, top_n=5)
        if recomendaciones:
            for user in recomendaciones:
                row = ctk.CTkFrame(rec_frame, fg_color="#393e46")
                row.pack(fill="x", pady=2)
                ctk.CTkLabel(row, text=user, width=120, font=ctk.CTkFont(size=16)).pack(side="left", padx=10)
                ctk.CTkButton(row, text="Enviar solicitud", width=120, font=ctk.CTkFont(size=15),
                              fg_color="#00adb5", hover_color="#007c80",
                              command=lambda u=user: self.enviar_solicitud(u)).pack(side="left", padx=10)
        else:
            ctk.CTkLabel(rec_frame, text="No hay recomendaciones por ahora.", font=ctk.CTkFont(size=15)).pack(pady=10)

    def enviar_solicitud(self, destino):
        if funciones.enviar_solicitud(self.usuario_actual, destino):
            messagebox.showinfo("Solicitud enviada", f"Solicitud enviada a {destino}.")
            self.init_feed_frame()
        else:
            messagebox.showerror("Error", "No se pudo enviar la solicitud.")

    def logout(self):
        self.usuario_actual = None
        self.init_login_frame()

    def init_profile_frame(self):
        self.limpiar_frame()
        frame = ctk.CTkFrame(self, fg_color="#393e46")
        frame.pack(expand=True, fill="both", padx=80, pady=30)
        self.frame_actual = frame

        usuario = funciones.obtener_usuario(self.usuario_actual)
        datos = usuario.datos_personales
        intereses = usuario.intereses

        label = ctk.CTkLabel(frame, text="Mi Perfil", font=ctk.CTkFont(size=28, weight="bold"), text_color="#00adb5")
        label.pack(pady=20)

        info = f"Usuario: {usuario.username}\n"
        if usuario.privacidad.get("nombre", True):
            info += f"Nombre: {datos.get('nombre','')}\n"
        if usuario.privacidad.get("edad", True):
            edad = usuario.calcular_edad()
            info += f"Edad: {edad}\n"
        info += f"Intereses:\n"
        for cat, desc in intereses.items():
            info += f"  - {cat.capitalize()}: {desc}\n"

        ctk.CTkLabel(frame, text=info, justify="left", font=ctk.CTkFont(size=17)).pack(pady=10)

        btns = ctk.CTkFrame(frame, fg_color="#393e46")
        btns.pack(pady=10)
        edit_btn = ctk.CTkButton(btns, text="Editar Perfil", command=self.init_edit_profile_frame, font=ctk.CTkFont(size=16), fg_color="#00adb5", hover_color="#007c80", width=140)
        edit_btn.pack(side="left", padx=10)
        back_btn = ctk.CTkButton(btns, text="Volver", command=self.init_feed_frame, font=ctk.CTkFont(size=16), fg_color="#222831", hover_color="#393e46", width=140)
        back_btn.pack(side="left", padx=10)

    def init_edit_profile_frame(self):
        self.limpiar_frame()
        frame = ctk.CTkFrame(self, fg_color="#393e46")
        frame.pack(expand=True, fill="both", padx=80, pady=30)
        self.frame_actual = frame

        usuario = funciones.obtener_usuario(self.usuario_actual)
        datos = usuario.datos_personales
        intereses = usuario.intereses

        label = ctk.CTkLabel(frame, text="Editar Perfil", font=ctk.CTkFont(size=28, weight="bold"), text_color="#00adb5")
        label.pack(pady=20)

        self.edit_nombre_entry = ctk.CTkEntry(frame, placeholder_text="Nombre Completo", font=ctk.CTkFont(size=18), width=300)
        self.edit_nombre_entry.insert(0, datos.get("nombre", ""))
        self.edit_nombre_entry.pack(pady=7, ipadx=10, ipady=7)

        self.edit_fecha_nac_entry = ctk.CTkEntry(frame, placeholder_text="Fecha de Nacimiento (DD-MM-YYYY)", font=ctk.CTkFont(size=18), width=300)
        self.edit_fecha_nac_entry.insert(0, datos.get("fecha_nacimiento", ""))
        self.edit_fecha_nac_entry.pack(pady=7, ipadx=10, ipady=7)

        intereses_label = ctk.CTkLabel(frame, text="Edita tus intereses y descripciones:", font=ctk.CTkFont(size=18, weight="bold"), text_color="#00adb5")
        intereses_label.pack(pady=(18, 5))

        scroll_frame = ctk.CTkScrollableFrame(frame, width=700, height=220, fg_color="#222831")
        scroll_frame.pack(pady=5, padx=10, fill="x")

        self.edit_interes_vars = {}
        self.edit_interes_texts = {}
        for cat in self.categorias:
            row = ctk.CTkFrame(scroll_frame, fg_color="#393e46")
            row.pack(fill="x", pady=2, padx=5)
            var = ctk.BooleanVar(value=cat in intereses)
            chk = ctk.CTkCheckBox(row, text=cat.capitalize(), variable=var, font=ctk.CTkFont(size=16))
            chk.pack(side="left", padx=5)
            txt = ctk.CTkEntry(row, placeholder_text=f"Describe tu interés en {cat}", width=350, font=ctk.CTkFont(size=15))
            if cat in intereses:
                txt.insert(0, intereses[cat])
            txt.pack(side="left", padx=10)
            self.edit_interes_vars[cat] = var
            self.edit_interes_texts[cat] = txt

        priv_label = ctk.CTkLabel(frame, text="Opciones de privacidad:", font=ctk.CTkFont(size=18, weight="bold"), text_color="#00adb5")
        priv_label.pack(pady=(15, 5))
        priv_frame = ctk.CTkFrame(frame, fg_color="#222831")
        priv_frame.pack(pady=2)
        self.edit_priv_nombre_var = ctk.BooleanVar(value=usuario.privacidad.get("nombre", True))
        self.edit_priv_edad_var = ctk.BooleanVar(value=usuario.privacidad.get("edad", True))
        priv_nombre_chk = ctk.CTkCheckBox(priv_frame, text="Mostrar nombre públicamente", variable=self.edit_priv_nombre_var, font=ctk.CTkFont(size=15))
        priv_nombre_chk.pack(side="left", padx=10)
        priv_edad_chk = ctk.CTkCheckBox(priv_frame, text="Mostrar edad públicamente", variable=self.edit_priv_edad_var, font=ctk.CTkFont(size=15))
        priv_edad_chk.pack(side="left", padx=10)

        btns = ctk.CTkFrame(frame, fg_color="#393e46")
        btns.pack(pady=18)
        save_btn = ctk.CTkButton(btns, text="Guardar Cambios", command=self.guardar_edicion_perfil, font=ctk.CTkFont(size=18), fg_color="#00adb5", hover_color="#007c80", width=200)
        save_btn.pack(side="left", padx=10)
        cancel_btn = ctk.CTkButton(btns, text="Cancelar", command=self.init_profile_frame, font=ctk.CTkFont(size=16), fg_color="#222831", hover_color="#393e46", width=140)
        cancel_btn.pack(side="left", padx=10)

    def guardar_edicion_perfil(self):
        nombre = self.edit_nombre_entry.get().strip()
        fecha_nac = self.edit_fecha_nac_entry.get().strip()
        if not nombre or not fecha_nac:
            messagebox.showerror("Error", "Complete todos los campos obligatorios.")
            return
        try:
            datetime.strptime(fecha_nac, "%d-%m-%Y")
        except:
            messagebox.showerror("Error", "Formato de fecha inválido. Use DD-MM-YYYY.")
            return

        intereses = {}
        for cat, var in self.edit_interes_vars.items():
            if var.get():
                desc = self.edit_interes_texts[cat].get().strip()
                if not desc:
                    messagebox.showerror("Error", f"Describe tu interés en {cat}.")
                    return
                intereses[cat] = desc

        if not intereses:
            messagebox.showerror("Error", "Selecciona al menos un interés y descríbelo.")
            return

        privacidad = {
            "nombre": self.edit_priv_nombre_var.get(),
            "edad": self.edit_priv_edad_var.get()
        }

        funciones.editar_perfil(
            self.usuario_actual,
            nombre,
            fecha_nac,
            intereses,
            privacidad
        )
        messagebox.showinfo("Éxito", "Perfil actualizado correctamente.")
        self.init_profile_frame()

    def init_navbar(self):
        # Elimina barra previa si existe
        if hasattr(self, "navbar"):
            self.navbar.destroy()
        self.navbar = ctk.CTkFrame(self, height=55, fg_color="#222831")
        self.navbar.pack(fill="x", side="top")
        # Botones de navegación
        btns = [
            ("Inicio", self.init_feed_frame),
            ("Buscar", self.init_search_frame),
            ("Solicitudes", self.init_requests_frame),
            ("Perfil", self.init_profile_frame),
            ("Amigos", self.init_friends_frame),
            ("Configuración", self.init_settings_frame)
        ]
        for text, cmd in btns:
            ctk.CTkButton(self.navbar, text=text, command=cmd, font=ctk.CTkFont(size=16), width=120, fg_color="#393e46", hover_color="#00adb5").pack(side="left", padx=6, pady=8)
        # Botón de modo claro/oscuro a la derecha
        self.modo_btn = ctk.CTkButton(self.navbar, text="🌙 Modo Claro", width=120, command=self.toggle_modo)
        self.modo_btn.pack(side="right", padx=20, pady=8)

    def init_search_frame(self):
        self.limpiar_frame()
        frame = ctk.CTkFrame(self, fg_color="#393e46")
        frame.pack(expand=True, fill="both", padx=80, pady=30)
        self.frame_actual = frame

        ctk.CTkLabel(frame, text="Buscar usuarios", font=ctk.CTkFont(size=28, weight="bold"), text_color="#00adb5").pack(pady=20)
        search_entry = ctk.CTkEntry(frame, placeholder_text="Nombre real o usuario", font=ctk.CTkFont(size=18), width=350)
        search_entry.pack(pady=10)
        order_var = ctk.StringVar(value="popularidad")
        ctk.CTkOptionMenu(frame, variable=order_var, values=["popularidad", "proximidad"]).pack(pady=5)

        results_frame = ctk.CTkFrame(frame, fg_color="#222831")
        results_frame.pack(fill="both", expand=True, pady=15)

        def do_search():
            query = search_entry.get().strip().lower()
            if not query:
                return
            # Buscar por nombre real o username
            resultados = []
            for user in funciones.listar_usuarios():
                u = funciones.obtener_usuario(user)
                nombre = u.datos_personales.get("nombre", "").lower()
                if query in nombre or query in user.lower():
                    resultados.append(u)
            # Ordenar
            if order_var.get() == "popularidad":
                resultados.sort(key=lambda u: len(funciones.lista_amigos(u.username)), reverse=True)
            # Limpiar resultados previos
            for widget in results_frame.winfo_children():
                widget.destroy()
            # Mostrar resultados
            for u in resultados:
                row = ctk.CTkFrame(results_frame, fg_color="#393e46")
                row.pack(fill="x", pady=2, padx=5)
                ctk.CTkLabel(row, text=f"{u.datos_personales.get('nombre','')} ({u.username})", font=ctk.CTkFont(size=16)).pack(side="left", padx=10)
                ctk.CTkButton(row, text="Ver perfil", command=lambda user=u.username: self.show_user_profile(user), width=120).pack(side="left", padx=10)
                if u.username != self.usuario_actual:
                    ctk.CTkButton(row, text="Solicitar amistad", command=lambda user=u.username: self.enviar_solicitud(user), width=140).pack(side="left", padx=10)

        ctk.CTkButton(frame, text="Buscar", command=do_search, font=ctk.CTkFont(size=16), fg_color="#00adb5", hover_color="#007c80", width=140).pack(pady=10)

    def show_user_profile(self, username):
        self.limpiar_frame()
        frame = ctk.CTkFrame(self, fg_color="#393e46")
        frame.pack(expand=True, fill="both", padx=80, pady=30)
        self.frame_actual = frame

        usuario = funciones.obtener_usuario(username)
        datos = usuario.datos_personales
        intereses = usuario.intereses

        ctk.CTkLabel(frame, text=f"Perfil de {usuario.username}", font=ctk.CTkFont(size=28, weight="bold"), text_color="#00adb5").pack(pady=20)
        info = ""
        if usuario.privacidad.get("nombre", True):
            info += f"Nombre: {datos.get('nombre','')}\n"
        if usuario.privacidad.get("edad", True):
            edad = usuario.calcular_edad()
            info += f"Edad: {edad}\n"
        info += f"Intereses:\n"
        for cat, desc in intereses.items():
            info += f"  - {cat.capitalize()}: {desc}\n"
        ctk.CTkLabel(frame, text=info, justify="left", font=ctk.CTkFont(size=17)).pack(pady=10)

        # Estado de amistad
        estado = "Sin relación"
        if username in funciones.lista_amigos(self.usuario_actual):
            estado = "Amigos"
        elif self.usuario_actual in usuario.solicitudes_recibidas:
            estado = "Solicitud enviada"
        elif username in funciones.obtener_usuario(self.usuario_actual).solicitudes_recibidas:
            estado = "Solicitud recibida"
        ctk.CTkLabel(frame, text=f"Estado: {estado}", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=5)

        # Botón de solicitud si corresponde
        if username != self.usuario_actual and estado == "Sin relación":
            ctk.CTkButton(frame, text="Enviar solicitud de amistad", command=lambda: self.enviar_solicitud(username), width=200).pack(pady=10)
        ctk.CTkButton(frame, text="Volver", command=self.init_search_frame, width=120).pack(pady=10)

    def init_requests_frame(self):
        self.limpiar_frame()
        frame = ctk.CTkFrame(self, fg_color="#393e46")
        frame.pack(expand=True, fill="both", padx=80, pady=30)
        self.frame_actual = frame

        ctk.CTkLabel(frame, text="Solicitudes de amistad", font=ctk.CTkFont(size=28, weight="bold"), text_color="#00adb5").pack(pady=20)
        usuario = funciones.obtener_usuario(self.usuario_actual)
        solicitudes = usuario.solicitudes_recibidas

        if not solicitudes:
            ctk.CTkLabel(frame, text="No tienes solicitudes pendientes.", font=ctk.CTkFont(size=16)).pack(pady=10)
        else:
            for remitente in solicitudes:
                row = ctk.CTkFrame(frame, fg_color="#393e46")
                row.pack(fill="x", pady=2, padx=5)
                ctk.CTkLabel(row, text=remitente, font=ctk.CTkFont(size=16)).pack(side="left", padx=10)
                ctk.CTkButton(row, text="Aceptar", command=lambda r=remitente: self.aceptar_solicitud(r), width=100, fg_color="#00adb5").pack(side="left", padx=5)
                ctk.CTkButton(row, text="Rechazar", command=lambda r=remitente: self.rechazar_solicitud(r), width=100, fg_color="#222831").pack(side="left", padx=5)

    def aceptar_solicitud(self, remitente):
        if funciones.aceptar_solicitud(remitente, self.usuario_actual):
            messagebox.showinfo("Solicitud aceptada", f"Ahora eres amigo de {remitente}.")
            self.init_requests_frame()
        else:
            messagebox.showerror("Error", "No se pudo aceptar la solicitud.")

    def rechazar_solicitud(self, remitente):
        if funciones.rechazar_solicitud(remitente, self.usuario_actual):
            messagebox.showinfo("Solicitud rechazada", f"Solicitud de {remitente} rechazada.")
            self.init_requests_frame()
        else:
            messagebox.showerror("Error", "No se pudo rechazar la solicitud.")

    def init_friends_frame(self):
        self.limpiar_frame()
        frame = ctk.CTkFrame(self, fg_color="#393e46")
        frame.pack(expand=True, fill="both", padx=80, pady=30)
        self.frame_actual = frame

        ctk.CTkLabel(frame, text="Amigos", font=ctk.CTkFont(size=28, weight="bold"), text_color="#00adb5").pack(pady=20)
        amigos = funciones.lista_amigos(self.usuario_actual)
        if amigos:
            for amigo in amigos:
                row = ctk.CTkFrame(frame, fg_color="#393e46")
                row.pack(fill="x", pady=2, padx=5)
                ctk.CTkLabel(row, text=amigo, font=ctk.CTkFont(size=16)).pack(side="left", padx=10)
                ctk.CTkButton(row, text="Ver perfil", command=lambda u=amigo: self.show_user_profile(u), width=120).pack(side="left", padx=10)
                ctk.CTkButton(row, text="Eliminar amigo", command=lambda u=amigo: self.eliminar_amigo(u), width=120, fg_color="#d32f2f").pack(side="left", padx=10)
        else:
            ctk.CTkLabel(frame, text="No tienes amigos aún.", font=ctk.CTkFont(size=15)).pack(pady=10)

    def eliminar_amigo(self, username):
        if messagebox.askyesno("Confirmar", f"¿Eliminar a {username} de tus amigos?"):
            funciones.eliminar_amigo(self.usuario_actual, username)
            messagebox.showinfo("Eliminado", f"{username} eliminado de tus amigos.")
            self.init_friends_frame()

    def init_settings_frame(self):
        self.limpiar_frame()
        frame = ctk.CTkFrame(self, fg_color="#393e46")
        frame.pack(expand=True, fill="both", padx=80, pady=30)
        self.frame_actual = frame
        ctk.CTkLabel(frame, text="Configuración", font=ctk.CTkFont(size=28, weight="bold"), text_color="#00adb5").pack(pady=20)
        ctk.CTkLabel(frame, text="Aquí puedes agregar opciones de configuración.", font=ctk.CTkFont(size=16)).pack(pady=10)


if __name__ == "__main__":
    app = RedSocialApp()
    app.mainloop()
