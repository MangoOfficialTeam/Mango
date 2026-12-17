# Diagramas de punteros — Cola (Álvaro Rovira)

---

## 1. Estado inicial: cola vacía

```
frente → None
final  → None
```

---

## 2. encolar(q, A) — cola vacía

Se crea un nuevo NodoSimple con dato=A. Como la cola estaba vacía,
frente y final apuntan al mismo nodo.

```
Antes:
  frente → None
  final  → None

Operación:
  nuevo = NodoSimple(A)
  frente = nuevo
  final  = nuevo

Después:
  frente ──┐
           ▼
         [ A | None ]
           ▲
  final  ──┘
```

---

## 3. encolar(q, B) — cola con un elemento

Se crea un NodoSimple con dato=B. El campo `sig` del nodo `final` anterior
(que apuntaba a None) pasa a apuntar al nuevo nodo. `final` avanza al nuevo nodo.

```
Antes:
  frente → [ A | None ]  ← final

Operación:
  nuevo = NodoSimple(B)
  final.sig = nuevo
  final = nuevo

Después:
  frente → [ A |  ───────→ [ B | None ]  ← final
```

---

## 4. encolar(q, C) — cola con varios elementos

```
Antes:
  frente → [ A | ──→ [ B | None ]  ← final

Después de encolar C:
  frente → [ A | ──→ [ B | ──→ [ C | None ]  ← final
```

---

## 5. desencolar(q) — cola con varios elementos

Se guarda el dato del nodo `frente`. `frente` avanza al siguiente nodo.
El nodo original queda sin referencias y es recogido por el GC.

```
Antes:
  frente → [ A | ──→ [ B | ──→ [ C | None ]  ← final

Operación:
  dato   = frente.dato   # → A
  frente = frente.sig    # avanza a B

Después:
  frente → [ B | ──→ [ C | None ]  ← final
  (nodo A ya no es referenciado)
```

---

## 6. desencolar(q) — cola con un único elemento

Cuando quedan solo queda un elemento y se desencola, tanto `frente`
como `final` deben pasar a None para indicar cola vacía.

```
Antes:
  frente ──┐
           ▼
         [ A | None ]
           ▲
  final  ──┘

Operación:
  dato   = frente.dato   # → A
  frente = frente.sig    # → None
  if frente is None:
      final = None       # cola vacía

Después:
  frente → None
  final  → None
```

---

# Plan de pruebas — resumen de los 14 casos

| Caso | Archivo | Qué se prueba |
|------|---------|---------------|
| 01 | comandos_01.txt | Anexo B completo (todos los comandos en secuencia) |
| 02 | comandos_02.txt | Todos los comandos sobre lista vacía (sin excepción) |
| 03 | comandos_03.txt | SIGUIENTE/ANTERIOR en extremos no apilan en historial (regla 3) |
| 04 | comandos_04.txt | ELIMINAR único elemento, primero y último de la lista |
| 05 | comandos_05.txt | DESHACER múltiple: orden LIFO (último eliminado se restaura primero) |
| 06 | comandos_06.txt | DESHACER con pila vacía; restauración tras lista vacía |
| 07 | comandos_07.txt | Canciones repetidas en la lista (mismo id varias veces) |
| 08 | comandos_08.txt | IR_A: primera aparición; id inexistente en lista |
| 09 | comandos_09.txt | PROCESAR cola vacía; PEDIR con id inválido |
| 10 | comandos_10.txt | PEDIR y PROCESAR en varias rondas con lista no vacía |
| 11 | comandos_11.txt | ORDENAR por los tres campos con MERGE e INSERCION; actual conservado |
| 12 | comandos_12.txt | INVERTIR doble (vuelve al orden original); actual conservado |
| 13 | comandos_13.txt | HISTORIAL con n mayor que el historial real; n=0 |
| 14 | comandos_14.txt | Comandos desconocidos y argumentos ausentes (nunca excepción) |
