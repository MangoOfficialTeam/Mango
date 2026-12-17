# Mango · ListaSonora

Trabajo final de **Programación con Estructuras Lineales (PEL)** — 2.º Ingeniería Informática, Universidad Europea.

## Descripción

Reproductor de música por consola para una cafetería. Lee un catálogo CSV y un fichero de comandos, y ejecuta cada uno mostrando la salida esperada:

```
python main.py catalogo.csv comandos.txt
```

El catálogo se carga en un `list` de Python ordenado por `id` (con inserción propia). La lista de reproducción es una lista doblemente enlazada implementada a mano (`ListaDoble`). El historial y la pila de deshacer usan una `Pila` enlazada propia. Las peticiones del público usan una `Cola` enlazada propia.

## Equipo

| Nombre | GitHub |
|---|---|
| Marcos de Aza Riesco | [@marcosdeaza](https://github.com/marcosdeaza) |
| Álvaro Rovira Valero | [@Alvaro-Rovira](https://github.com/Alvaro-Rovira) |
| Ange Lucas Benoit | [@dreyaaaaaaaaaaaaa](https://github.com/dreyaaaaaaaaaaaaa) |
| Manuel Alcantud | [@Manu12124](https://github.com/Manu12124) |

## Estructura del proyecto

```
Mango/
├── main.py              # punto de entrada: lee catalogo.csv y comandos.txt
├── cancion.py           # clase Cancion
├── estructuras.py       # Nodo, ListaDoble, Pila, Cola
├── algoritmos.py        # búsquedas y ordenaciones sobre el catálogo
├── reproductor.py       # Reproductor: estado del programa y los 15 comandos
├── pruebas/
│   ├── test_estructuras.py
│   └── test_algoritmos.py
├── eficiencia/
│   └── experimentos.py
└── datos/
    ├── catalogo_rap.csv       # catálogo de prueba
    ├── catalogo_anexoB.csv    # catálogo del Anexo B del enunciado
    ├── comandos_anexoB.txt    # comandos del Anexo B
    └── esperada_anexoB.txt    # salida esperada del Anexo B
```

## Entregas

| Entrega | Fecha límite | Qué se entrega |
|---|---|---|
| B3 | semana del 1 dic 2026 | PDF de diseño previo (máx. 5 páginas) |
| B4 | 21 dic 2026, 23:59 | ZIP con código, pruebas e informe |

## Comprobar el Anexo B

```bash
python main.py datos/catalogo_anexoB.csv datos/comandos_anexoB.txt | diff - datos/esperada_anexoB.txt
```

Sin diferencias = salida correcta.

## Ejecutar los tests

```bash
python3 -m unittest discover -s pruebas
```
