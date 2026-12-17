# Experimentos de eficiencia

Desde la raíz del proyecto ejecuta `python eficiencia/experimentos.py`. Se muestran comparaciones con 500, 1000, 2000, 4000 y 8000 canciones. Los datos se generan con una semilla fija. Los tiempos pueden variar según el equipo y otros procesos.

La búsqueda compara secuencial y binaria en el mismo catálogo ordenado y con los mismos 1000 identificadores, alternando existentes e inexistentes. Los identificadores se preparan antes de medir. Los resultados son tiempos medios por búsqueda.

La ordenación compara inserción y mergesort sobre listas enlazadas preparadas con entradas aleatorias, ordenadas y en orden inverso. La construcción de cada lista se realiza fuera de la medición. Cada algoritmo recibe una lista nueva.

La duración total compara la versión iterativa y la recursiva. Si la recursiva supera el límite de Python, el programa muestra `RecursionError` y continúa con el siguiente tamaño. El límite se consulta con `sys.getrecursionlimit()` y no se modifica.

Para regenerar las tres imágenes instala matplotlib en tu entorno y ejecuta `python eficiencia/generar_graficas.py`. Se guardan en `eficiencia/graficas`. Cada imagen muestra el tamaño en el eje horizontal y el tiempo en el vertical. Los puntos omitidos de la serie recursiva corresponden a tamaños que superan el límite de recursión.

Para ejecutar las pruebas usa `python -m unittest discover -s pruebas`.
