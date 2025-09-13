# Encuesta para recopilar ideas de proyecto  

Este proyecto implementa una clase llamada **Encuesta** en Python, que permite realizar encuestas a varios usuarios para recopilar ideas de proyectos y conocer si han trabajado con Python.  

## Descripción  
La clase **Encuesta** gestiona:  
- Una lista de preguntas.  
- Las respuestas de los encuestados.  
- Información personal básica (nombre y edad).  
- Resúmenes de resultados al finalizar.  

---

## Métodos implementados  

### Clase `Encuesta`
- **`__init__(preguntas, respuestas)`**  
  Inicializa la encuesta con las preguntas y un diccionario vacío de respuestas.  

- **`agregar_respuesta()`**  
  - Solicita al usuario: nombre, edad, idea de proyecto y experiencia con Python.  
  - Guarda la información en la lista de encuestados y en el diccionario de respuestas.  

- **`mostrar_resultados()`**  
  Muestra todas las respuestas ingresadas, incluyendo la idea de proyecto y si la persona maneja Python.  

- **`resumen()`**  
  Muestra un listado con el nombre y edad de cada persona encuestada.  

### Función `main()`  
- Define las preguntas de la encuesta.  
- Permite encuestar a **10 personas** (valor por defecto).  
- Llama a los métodos para mostrar las respuestas y el resumen final.

---
## Ejemplo de uso
### Ingreso de datos
<img width="645" height="685" alt="image" src="https://github.com/user-attachments/assets/f3c8d09a-c75c-4331-86ff-86ac61eb894c" />

### Mostrar resultados
<img width="556" height="690" alt="image" src="https://github.com/user-attachments/assets/810b2592-9eaa-49e6-92f9-24ffeef52f7b" />

### Resumen de encuestados
<img width="251" height="241" alt="image" src="https://github.com/user-attachments/assets/28e8a65e-09ea-494c-ba89-dbd31d9cbba4" />

## Autor
Miguel Silva

