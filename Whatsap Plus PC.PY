import tkinter as tk
import random
import time

def fake_virus_with_password():
    root = tk.Tk()
    root.attributes("-fullscreen", True)
    root.configure(bg="black")
    
    # Mensajes falsos de "virus" (divertidos)
    messages = [
        "¡Virus detectado! Tu PC ahora tiene peces mutantes.",
        "Calculando el precio del rescate... (3 bitcoins)",
        "Borrando archivos... (mentira, solo limpiando cache)",
        "Tus memes están siendo secuestrados...",
        "ERROR 404: Sentido del humor no encontrado.",
        "Inyectando código de 'baile del pez' en tu sistema...",
        "El sistema operativo ha decidido tomarse unas vacaciones.",
        "Preparando tu PC para una vida como tostadora inteligente.",
        "Detectado: Exceso de procrastinación. Iniciando modo trabajo forzado...",
        "Tu fondo de pantalla ha sido reemplazado por una foto de mi creador sonriendo.",
	    "Ya te cargo el PAYASO. :) ",
	    "Ya te cargo el PAYASO. :) ",
	    "Ya te cargo el PAYASO. :) ",
	    "Ya te cargo el PAYASO. :) ",
	    "Ya te cargo el PAYASO. :) ",
	    "Ya te cargo el PAYASO. :) ",
	    "Ya te cargo el PAYASO. :) ",
	    "Ya te cargo el PAYASO. :) ",
	    "Ya te cargo el PAYASO. :) ",
	    "Ya te cargo el PAYASO. :) ",
	    "Ya te cargo el PAYASO. :) "

    ]
    
    # Lista de colores "de error"
    error_colors = ["red", "darkred", "orange", "yellow", "cyan"]

    main_label = tk.Label(
        root,
        text="",
        font=("Arial", 28, "bold"),
        fg="lime",
        bg="black"
    )
    main_label.pack(expand=True)
    
    # Simular "progreso de infección" (falso)
    progress = 0
    while progress <= 100:
        main_label.config(text=f"{random.choice(messages)}\n\nProgreso: {progress}%")
        main_label.config(fg=random.choice(error_colors))
        root.update()
        time.sleep(0.28)
        progress += random.randint(1, 4)
    
    # --- Parte de la contraseña ---
    # Limpiar pantalla y preparar la interfaz para la contraseña
    main_label.config(
        text="¡ADVERTENCIA DE SEGURIDAD CRÍTICA!\n\nPara desbloquear su sistema, introduzca la contraseña de emergencia:",
        fg="red",
        font=("Arial", 26, "bold")
    )

    password_entry = tk.Entry(root, show="*", width=30, font=("Arial", 20), bg="darkgrey", fg="black", insertbackground="white")
    password_entry.pack(pady=20)
    password_entry.focus_set() # Pone el foco en el campo de entrada

    feedback_label = tk.Label(root, text="", font=("Arial", 16), fg="orange", bg="black")
    feedback_label.pack(pady=10)

    def check_password(event=None): # event=None permite llamarla desde el botón y desde Enter
        if password_entry.get() == "123456789":
            reveal_prank()
        else:
            feedback_label.config(text="Contraseña incorrecta. Inténtelo de nuevo. ¡El tiempo se agota!", fg="yellow")
            password_entry.delete(0, tk.END) # Limpia el campo de entrada

    submit_button = tk.Button(root, text="Desbloquear", command=check_password, font=("Arial", 18), bg="blue", fg="white")
    submit_button.pack(pady=10)

    # Permite presionar Enter para enviar la contraseña
    root.bind("<Return>", check_password)

    # --- Función para revelar la broma final ---
    def reveal_prank():
        password_entry.destroy()
        submit_button.destroy()
        feedback_label.destroy()
        
        main_label.config(
            text="¡CAISTE EN LA BROMA! 😄\U0001F480\n\n(Pulsa ESC para salir)",
            fg="lime",
            font=("Arial", 36, "bold")
        )
        # Añadimos un bind de ESC para salir una vez se revela la broma
        root.bind("<Escape>", lambda e: root.destroy())

    # Aseguramos que el ESC no funcione hasta que se revele la broma (opcional, pero mejora la experiencia)
    root.unbind("<Escape>") 
    
    root.mainloop()

fake_virus_with_password()