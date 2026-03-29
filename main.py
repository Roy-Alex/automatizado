import customtkinter as ctk
from tkinter import filedialog

from lector import Lector
from ia import IA
from gestor import Gestor
from exportador import Exportador

ctk.set_appearance_mode('dark')

class App:
    def __init__(self, root):
        self.root = root
        self.root.title('Asistente Automatizado')
        self.root.geometry('1000x650')

        self.lector = Lector()
        self.ia = IA()
        self.gestor = Gestor()
        self.exportador = Exportador()

        self.textos = []

        #Cargar archivos
        self.sidebar = ctk.CTkFrame(root, width=200)
        self.sidebar.pack(side='left', fill='y')

        ctk.CTkLabel(self.sidebar, text='Archivos').pack(pady=10)

        self.lista = ctk.CTkTextbox(self.sidebar, width=180, height=400)
        self.lista.pack(pady=5)

        ctk.CTkButton(self.sidebar, text='Cargar archivo', command=self.cargar).pack(pady=10)

        #Panel principal
        self.main = ctk.CTkFrame(root)
        self.main.pack(side='right', fill='both', expand=True)

        #Resultado
        self.resultado = ctk.CTkTextbox(self.main, height=250)
        self.resultado.pack(pady=10, padx=10, fill='both')

        #Ingreso de datos o información
        ctk.CTkLabel(self.main, text='Datos / Información').pack()
        self.input_datos = ctk.CTkTextbox(self.main, height=100)
        self.input_datos.pack(padx=10, pady=5, fill='x')

        #Ingreso de pregunta
        ctk.CTkLabel(self.main, text='Pregunta').pack()
        self.input_pregunta = ctk.CTkEntry(self.main)
        self.input_pregunta.pack(padx=10, pady=5, fill='x')

        #Botones
        frame_btn = ctk.CTkFrame(self.main)
        frame_btn.pack(pady=10)

        ctk.CTkButton(frame_btn, text='Completar', command=self.completar).grid(row=0, column=0, padx=5)
        ctk.CTkButton(frame_btn, text='Generar', command=self.generar).grid(row=0, column=1, padx=5)
        ctk.CTkButton(frame_btn, text='Preguntar', command=self.preguntar).grid(row=0, column=2, padx=5)

        #Exportar
        frame_export = ctk.CTkFrame(self.main)
        frame_export.pack(pady=10)

        ctk.CTkLabel(frame_export, text='Exportar').grid(row=0, column=0, columnspan=4)

        ctk.CTkButton(frame_export, text='PDF', command=self.export_pdf).grid(row=1, column=0, padx=5)
        ctk.CTkButton(frame_export, text='Word', command=self.export_word).grid(row=1, column=1, padx=5)
        ctk.CTkButton(frame_export, text='Excel', command=self.export_excel).grid(row=1, column=2, padx=5)
        ctk.CTkButton(frame_export, text='TXT', command=self.export_txt).grid(row=1, column=3, padx=5)

    #Cargar
    def cargar(self):
        ruta = filedialog.askopenfilename()
        if ruta:
            texto = self.lector.leer(ruta)
            self.textos.append(texto)
            self.lista.insert('end', ruta + '\n')

    #Completar
    def completar(self):
        if not self.textos:
            self.resultado.insert('end', 'Carga documento\n')
            return

        datos = self.input_datos.get('1.0', 'end')
        plantilla = self.gestor.unir(self.textos)[:3000]

        prompt = f'Completa el documento con estos datos:\n{plantilla}\nDatos:\n{datos}'

        res = self.ia.generar(prompt)
        self.resultado.insert('end', '\n COMPLETADO:\n' + res + '\n')

    #Generar
    def generar(self):
        datos = self.input_datos.get('1.0', 'end')

        prompt = f'Crea un documento con esta información:\n{datos}'

        res = self.ia.generar(prompt)
        self.resultado.insert('end', '\n NUEVO:\n' + res + '\n')

    #Preguntar
    def preguntar(self):
        pregunta = self.input_pregunta.get()
        contexto = self.gestor.unir(self.textos)[:3000] if self.textos else ''

        res = self.ia.preguntar(contexto, pregunta)
        self.resultado.insert('end', f'\n PREGUNTA {pregunta}\n RESPUESTA {res}\n')

    #Exportar
    def obtener_contenido(self):
        return self.resultado.get('1.0', 'end')

    def export_pdf(self):
        self.exportador.pdf(self.obtener_contenido())

    def export_word(self):
        self.exportador.word(self.obtener_contenido())

    def export_excel(self):
        self.exportador.excel(self.obtener_contenido())

    def export_txt(self):
        self.exportador.txt(self.obtener_contenido())


if __name__ == '__main__':
    root = ctk.CTk()
    app = App(root)
    root.mainloop()