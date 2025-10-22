## Cómo ejecutar el programa
```bash
pip install -r requirements.txt
python app.py
# GET http://localhost:5000/numero/5
```

## Si este microservicio necesitara comunicarse con otro servicio encargado de almacenar el historial de cálculos en una base de datos externa, se realizarían las siguientes modificaciones en el diseño:

1. El microservicio actual seguiría recibiendo el número por URL, calculando su factorial y generando la respuesta en formato JSON.
2. Después de obtener el resultado, enviaría los datos (número, factorial y etiqueta) a otro microservicio mediante una petición HTTP tipo **POST**.
3. El segundo servicio sería el encargado de recibir esos datos y almacenarlos en una base de datos, garantizando la persistencia del historial.

Para implementar esta comunicación, se puede usar la librería `requests` de Python.  

