# ListaSonora · Mango (álvaro/reproductor)

## Qué es esto
Trabajo final de PEL (Programación con Estructuras Lineales), 2º Ingeniería Informática, Universidad Europea.
Reproductor de música por consola para una cafetería. Se ejecuta como:
```bash
python main.py catalogo.csv comandos.txt
```

## Integrantes y reparto
- **Marcos de Aza Riesco** – ListaDoble, algoritmos de ordenación (inserción/merge) y recursividad (invertir, duración_total)
- **Álvaro Rovira de las Heras** (este repo) – Pila, Cola, Reproductor completo (15 comandos, 9 reglas), main.py, plan de pruebas
- **Ange Lucas Benoit (@dreyaaaaaaaaaaaaa)** – búsqueda binaria iterativa/recursiva sobre el catálogo

Repo del equipo: `MangoOfficialTeam/Mango`. Este directorio es el espacio de trabajo local de Álvaro.

## Entregas
| Entrega | Qué | Fecha |
|---|---|---|
| B3 | PDF diseño previo (≤5 páginas) | Semana del 1 dic (comprobar si ya se entregó) |
| B4 | ZIP código + pruebas + experimentos + informe.pdf | **Lunes 21 dic 2026, 23:59** |

## Estado actual (13 dic 2026)
- Proyecto recién creado localmente. Aún no conectado al repo del equipo.
- PR #1 de Marcos (`marcos/base-listasonora`) en GitHub: cancion.py, ListaDoble básica, algoritmos.py, reproductor.py esqueleto (solo AGREGAR/INSERTAR/MOSTRAR), main.py.
- Falta: Pila, Cola, los 15 comandos, pruebas, experimentos, informe.

## Mapa del código
```
main.py          – punto de entrada: carga catálogo, bucle de comandos
cancion.py       – clase Cancion (formatea m:ss y h:mm:ss)
estructuras.py   – Nodo, ListaDoble (Marcos), NodoSimple, Pila, Cola (Álvaro)
algoritmos.py    – búsquedas y ordenaciones sobre el catálogo (dreya)
reproductor.py   – clase Reproductor: estado + 15 comandos
pruebas/
  test_estructuras.py  – unittest de Pila y Cola (casos borde)
  test_algoritmos.py   – unittest de búsqueda y ordenación
  comandos_XX.txt      – ficheros del plan de pruebas (mín. 12)
  esperada_XX.txt      – salida esperada de cada caso
eficiencia/
  experimentos.py      – mediciones con time.perf_counter
  graficas/            – PNG generados por experimentos.py
datos/
  catalogo_anexoB.csv  – catálogo del Anexo B (test principal)
  comandos_anexoB.txt  – comandos del Anexo B
  esperada_anexoB.txt  – salida esperada del Anexo B
```

## Reglas técnicas (prohibiciones absolutas)
- Pila, Cola, ListaDoble: **nodos propios**. Prohibido list, deque, dict para guardar datos del problema.
- Prohibido sorted(), list.sort(), bisect, list.index(), operador `in` sobre el catálogo.
- Ordenar la lista: **reenlazando nodos** (nunca intercambiar datos ni volcar a array).
- Módulos permitidos: sys, time, random, csv, unittest, matplotlib (solo para gráficas).
- Cadenas comparadas con < y > (orden Unicode, sin normalizar).
- Duración guardada en segundos (entero), mostrada como m:ss o h:mm:ss.
- Posiciones mostradas al usuario empiezan en 1.

## Comandos de prueba y verificación
```bash
# Pasar el Anexo B y comparar
python main.py datos/catalogo_anexoB.csv datos/comandos_anexoB.txt | diff - datos/esperada_anexoB.txt && echo IGUAL

# Tests unitarios
python3 -m unittest discover -s pruebas

# Comprobar que no hay prohibiciones en el código
grep -rnE "sorted\(|\.sort\(|bisect|\.index\(|deque" --include=*.py .
```

## Trampas conocidas
- ELIMINAR: calcular posición 0-based ANTES de borrar, no después.
- DESHACER: posición guardada 0-based, mensaje en 1-based (pos + 1). No cambia actual salvo lista vacía.
- HISTORIAL n: usar pila auxiliar para no destruir la pila original.
- Regla 1: primera canción añadida = actual SIN apilarse en el historial.
- Regla 3: SIGUIENTE en la última / ANTERIOR en la primera no apilan nada.
- MOSTRAR: "* " delante de actual, "  " (dos espacios) delante del resto.
- ORDENAR/INVERTIR: la actual sigue siendo el mismo nodo (no cambiar self.actual).
- Cadenas Unicode: "Última estación" va después de "Río de invierno" porque ó y Ú están después de z.

## Pendiente
- [ ] Pila + Cola + tests (rama: alvaro/pila-cola)
- [ ] Reproductor completo 15 comandos (rama: alvaro/reproductor)
- [ ] Plan de pruebas ≥12 casos (rama: alvaro/plan-pruebas)
- [ ] TAD Pila/Cola/Cancion + diagramas para B3 (rama: alvaro/b3-tad)
- [ ] Conectar con rama de Marcos cuando fusionen PR #1
- [ ] Enchufar BUSCAR_ARTISTA, DURACION, ORDENAR, INVERTIR cuando lleguen ramas de compañeros
- [ ] Experimentos de eficiencia (G2)
- [ ] informe.pdf
