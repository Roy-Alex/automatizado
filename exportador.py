import pandas as pd
from docx import Document
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

class Exportador:

    def txt(self, contenido):
        with open('outputs/resultado.txt', 'w', encoding='utf-8') as f:
            f.write(contenido)

    def word(self, contenido):
        doc = Document()
        doc.add_paragraph(contenido)
        doc.save('outputs/resultado.docx')

    def excel(self, contenido):
        df = pd.DataFrame({'Contenido': [contenido]})
        df.to_excel('outputs/resultado.xlsx', index=False)

    def pdf(self, contenido):
        doc = SimpleDocTemplate('outputs/resultado.pdf')
        styles = getSampleStyleSheet()
        story = [Paragraph(contenido, styles['Normal'])]
        doc.build(story)