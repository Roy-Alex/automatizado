from PyPDF2 import PdfReader
import pandas as pd

class Lector:
    def leer(self, ruta):
        try:
            if ruta.endswith(''.pdf):
                reader = PdfReader(ruta)
                return ''.join(p.extract_text() or '' for p in reader.pages)

            elif ruta.endswith('.txt'):
                return open(ruta, encoding='utf-8').read()

            elif ruta.endswith('.csv'):
                return pd.read_csv(ruta).to_string()

            return 'Formato no soportado'
        except:
            return 'Error al leer archivo'