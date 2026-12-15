# Especificación TAD — ListaSonora (Álvaro Rovira)

---

## TAD Cancion

### Descripción
Representa una canción del catálogo con identificador, título, artista y duración en segundos.

### Operaciones

| Operación | Signatura | Precondición | Postcondición |
|-----------|-----------|--------------|---------------|
| `crear(id, titulo, artista, duracion)` | String × String × String × ℤ⁺ → Cancion | `duracion > 0` | Devuelve una Cancion con los atributos dados |
| `obtener_id(c)` | Cancion → String | `c` es una Cancion válida | Devuelve el id de `c` |
| `obtener_titulo(c)` | Cancion → String | `c` es una Cancion válida | Devuelve el título de `c` |
| `obtener_artista(c)` | Cancion → String | `c` es una Cancion válida | Devuelve el artista de `c` |
| `obtener_duracion(c)` | Cancion → ℤ⁺ | `c` es una Cancion válida | Devuelve la duración en segundos |
| `formato_str(c)` | Cancion → String | `c` es una Cancion válida | Devuelve `"id titulo - artista (m:ss)"` o `"id titulo - artista (h:mm:ss)"` si duración ≥ 3600 s |

---

## TAD Pila

### Descripción
Estructura LIFO (Last In, First Out) de capacidad ilimitada implementada con nodos enlazados simples. No usa `list`, `deque` ni `dict`.

### Operaciones

| Operación | Signatura | Precondición | Postcondición |
|-----------|-----------|--------------|---------------|
| `crear()` | → Pila | — | Devuelve una pila vacía |
| `apilar(p, x)` | Pila × Elemento → Pila | — | Añade `x` en la cima; `len(p)` aumenta en 1 |
| `desapilar(p)` | Pila → Elemento | `¬ es_vacia(p)` | Extrae y devuelve la cima; `len(p)` disminuye en 1. Si la pila está vacía lanza `IndexError` |
| `cima(p)` | Pila → Elemento | `¬ es_vacia(p)` | Devuelve la cima sin modificar la pila. Si está vacía lanza `IndexError` |
| `es_vacia(p)` | Pila → Bool | — | Devuelve `True` ↔ la pila no contiene elementos |
| `len(p)` | Pila → ℤ≥0 | — | Devuelve el número de elementos |

### Invariante
El elemento devuelto por `desapilar` es siempre el último en ser apilado (LIFO).

---

## TAD Cola

### Descripción
Estructura FIFO (First In, First Out) de capacidad ilimitada implementada con nodos enlazados simples (punteros a frente y final). No usa `list`, `deque` ni `dict`.

### Operaciones

| Operación | Signatura | Precondición | Postcondición |
|-----------|-----------|--------------|---------------|
| `crear()` | → Cola | — | Devuelve una cola vacía |
| `encolar(q, x)` | Cola × Elemento → Cola | — | Añade `x` al final; `len(q)` aumenta en 1. Si la cola estaba vacía, frente y final apuntan al mismo nodo |
| `desencolar(q)` | Cola → Elemento | `¬ es_vacia(q)` | Extrae y devuelve el frente; `len(q)` disminuye en 1. Si queda vacía, frente y final pasan a `None`. Si está vacía lanza `IndexError` |
| `frente(q)` | Cola → Elemento | `¬ es_vacia(q)` | Devuelve el frente sin modificar la cola. Si está vacía lanza `IndexError` |
| `es_vacia(q)` | Cola → Bool | — | Devuelve `True` ↔ la cola no contiene elementos |
| `len(q)` | Cola → ℤ≥0 | — | Devuelve el número de elementos |

### Invariante
El elemento devuelto por `desencolar` es siempre el primero en ser encolado (FIFO).
