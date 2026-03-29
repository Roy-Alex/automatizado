import ollama

class IA:

    def generar(self, prompt):
        respuesta = ollama.chat(
            model='tinyllama',
            messages=[{'role': 'user', 'content': prompt}]
        )
        return respuesta['message']['content']

    def preguntar(self, contexto, pregunta):
        respuesta = ollama.chat(
            model='tinyllama',
            messages=[
                {
                    'role': 'system',
                    'content': 'Responde basado en el documento si existe, si no responde normalmente'
                },
                {
                    'role': 'user',
                    'content': f'Documento:\n{contexto}\n\nPregunta: {pregunta}'
                }
            ]
        )
        return respuesta['message']['content']