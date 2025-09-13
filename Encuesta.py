#Autor: Miguel Silva
#Creacion de encuesta para recopilar ideas de proyecto

class Encuesta:
    def __init__(self, preguntas, respuestas):
        self.preguntas=list(preguntas)
        self.respuestas=dict(respuestas)
        self.datos_personas=[]
    
    def agregar_respuesta(self):
        datos_persona=[]
        nombre=input(f"{self.preguntas[0]}: ")
        edad=int(input(f"{self.preguntas[1]}: "))
        datos_persona.append(nombre)
        datos_persona.append(edad)

        respuestas_persona=[]
        pregunta_1=input(f"{self.preguntas[2]}: ")
        respuestas_persona.append(pregunta_1)
        pregunta_2=input(f"{self.preguntas[3]}: ")
        respuestas_persona.append(pregunta_2)

        self.datos_personas.append(datos_persona)
        self.respuestas[nombre]=respuestas_persona
    
    def mostrar_resultados(self):
        for nombre, respuestas in self.respuestas.items():
            print(f"--------{nombre}--------\nIdea de proyecto: {respuestas[0]}\nManeja Python: {respuestas[1]}\n---------------------------")
    
    def resumen(self):
        print("\n--------Encuestados--------")
        for datos in self.datos_personas:
            print(f"{datos[0]}/{datos[1]}")
        print("---------------------------")


def main():
    cantidad_encuestados=10
    preguntas=["¿Cuál es tu nombre?", "¿Cuántos años tienes?","¿Qué idea de proyecto tienes?", "¿Has manejado Python antes? (Si/No)"]
    respuestas={}
    encuesta=Encuesta(preguntas, respuestas)
    for _ in range(cantidad_encuestados):
        encuesta.agregar_respuesta()
    encuesta.mostrar_resultados() #Mostrar las respuestas
    encuesta.resumen() #Muestra los encuestados

if __name__=="__main__":
    main()