import tkinter as ttk

ventana = ttk.Tk()
ventana.title("Practica 02 Python")
ventana.geometry("520x480")
lbNombre = ttk.Label(ventana,text="Ingrese Nombre : ")
lbNombre.place(x=120,y=100)
tbNombre = ttk.Entry()
tbNombre.place(x=120,y=160, width=200)
btnAceptar = ttk.Button(text="Aceptar")
btnAceptar.place(x=150, y=200)
btnCancelar = ttk.Button(text="Cancelar")
btnCancelar.place(x=280, y=200)
ventana.mainloop()