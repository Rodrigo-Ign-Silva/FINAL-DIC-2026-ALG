# Examen — Biblioteca musical

**Cátedra:** 00184 — Algoritmos y Estructuras de Datos  
**Cuatrimestre:** C2 2026  
**Tema:** Biblioteca musical  
**Lenguaje:** Python 3  
**Puntaje:** 100 puntos

Cada ejercicio corresponde a una fila del mapa del dominio de la consigna (sección 2). Las excepciones no tienen ejercicio propio: se implementan en el ejercicio donde el dominio las necesita.

## Condiciones

- Un archivo por ejercicio: `ejercicio_01.py` … `ejercicio_10.py`. Los ejercicios posteriores pueden importar los anteriores.
- La pregunta teórica se responde en el mismo archivo, en un comentario que empiece con `# TEORIA`.
- Biblioteca estándar de Python. En búsqueda y ordenamiento no se aceptan `sorted`, `list.sort` ni `bisect`.
- `Pila` y `Cola` se apoyan en `ListaEnlazada`. Un `list` de Python como almacenamiento de esos TAD no cumple el ejercicio.
- Cada excepción propia hereda de `Exception`. El mensaje puede ser breve. No se usa `except:` sin tipo.
- Las clases de un ejercicio se reutilizan en los siguientes. No hace falta redefinirlas.

## Datos de este examen

Canciones:

| id | titulo | artista | album | genero | anio | duracion_seg |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | De Musica Ligera | Soda Stereo | Cancion Animal | Rock | 1990 | 213 |
| 12 | Jijiji | Patricio Rey y sus Redonditos de Ricota | Un Baion para el Ojo Idiota | Rock | 1988 | 316 |
| 13 | Ji Ji Ji | Patricio Rey y sus Redonditos de Ricota | En Directo | Rock | 1992 | 318 |
| 19 | Flaca | Andres Calamaro | Honestidad Brutal | Rock | 1999 | 263 |
| 31 | Blank Space | Taylor Swift | 1989 | Pop | 2014 | 231 |
| 51 | Billie Jean | Michael Jackson | Thriller | Pop | 1982 | 294 |
| 52 | Billie Jean (Remix) | Michael Jackson | Thriller 40 | Pop | 2022 | 292 |
| 61 | Gracias a la Vida | Violeta Parra | Las Ultimas Composiciones | Folklore | 1966 | 258 |
| 62 | De Musica Ligera (Unplugged) | Soda Stereo | Comfort y Musica Para Volar | Rock | 1996 | 221 |
| 70 | Billie Jean (Club Remix) | Michael Jackson | Examen | Pop | 2023 | 300 |

La fila 70 es de este examen.

Versiones (`cancion_id` es una versión de `version_de_id`; `tipo` es `cover`, `live` o `remix`):

| cancion_id | version_de_id | tipo |
| --- | --- | --- |
| 13 | 12 | live |
| 52 | 51 | remix |
| 62 | 1 | live |
| 70 | 52 | remix |

## Dónde va cada excepción

| Excepción | Ejercicio |
| --- | --- |
| `CancionNoEncontrada` | 2, 3 y 4 |
| `PilaVaciaError` | 5 |
| `ColaVaciaError` | 6 |
| `ArchivoInvalidoError` | 9 y 10 |

---

## Ejercicio 1 — Entidad del catálogo (8 pts)

Definir la clase `Cancion`.

Constructor, en este orden: `id`, `titulo`, `artista`, `album`, `genero`, `anio`, `duracion_seg`.

- `__str__` devuelve `"#1 De Musica Ligera — Soda Stereo (1990)"`.
- `__eq__` es verdadero cuando el otro objeto es una `Cancion` con el mismo `id`, aunque el resto de los atributos difiera.

### Pregunta teórica

¿Cuál atributo es la identidad de la canción y cuál es estado? ¿La identidad debería poder cambiar después de construido el objeto? Respondé sí o no, en una oración.

---

## Ejercicio 2 — Catálogo (8 pts)

Definir la clase `Biblioteca` y la excepción `CancionNoEncontrada`.

En este ejercicio el catálogo puede guardarse en un `list` de Python. A partir del ejercicio 4 la colección principal del dominio es una lista enlazada propia.

- `agregar(cancion)`: si el `id` ya estaba, reemplaza ese objeto.
- `obtener(id)`: devuelve la `Cancion`. Si no está, lanza `CancionNoEncontrada`.
- `listar()`: devuelve las canciones en el orden en que quedaron cargadas.
- `cantidad()`: devuelve cuántas hay.

### Pregunta teórica

`obtener` lanza una excepción cuando el id no está, en lugar de devolver `None`. ¿Qué gana quien llama al método? Una oración.

---

## Ejercicio 3 — Relación recursiva (12 pts)

Definir `versiones_derivadas(cancion_id, biblioteca, versiones)`.

`versiones` es una lista de tuplas `(cancion_id, version_de_id, tipo)`. La función devuelve las versiones que descienden de `cancion_id`, sin incluirla, en profundidad: cada versión directa se agrega como `(id, tipo)` y enseguida se expanden las versiones de esa versión, antes de pasar a la hermana. El orden entre hermanas es el de la tabla.

Con los datos de este examen:

- `versiones_derivadas(51, ...)` devuelve `[(52, "remix"), (70, "remix")]`.
- `versiones_derivadas(1, ...)` devuelve `[(62, "live")]`.
- `versiones_derivadas(19, ...)` devuelve `[]`.

- Caso base: la canción no tiene versiones en la tabla. El resultado de ese llamado es `[]`.
- Si `cancion_id` no está en la biblioteca, o una versión de la tabla apunta a un id que no está en la biblioteca, lanza `CancionNoEncontrada`.

### Pregunta teórica

Escribí la traza de `versiones_derivadas(51)` con las filas `(52, 51, remix)` y `(70, 52, remix)`. Alcanza con el `cancion_id` de cada llamado y el orden en que entran, hasta el caso base.

---

## Ejercicio 4 — Colección lineal principal (14 pts)

Definir `Nodo`, `ListaEnlazada` y `Playlist`.

`Nodo` guarda `dato` y `siguiente`. `siguiente` arranca en `None`.

`ListaEnlazada` se implementa con nodos. No usa un `list` para guardar los datos.

- `esta_vacia()`, `tamanio()`
- `insertar_al_final(dato)`, `insertar_al_inicio(dato)`
- `quitar_primero()`: saca el primer nodo y devuelve su dato. Pila y cola se apoyan en este método.
- `eliminar(id)`: quita el primer nodo cuyo `dato.id` sea `id`. Si no está, no cambia la lista y devuelve `False`. Si lo quita, devuelve `True`.
- `buscar(id)`: devuelve el dato o `None`.
- `__iter__`: un `for` recorre los datos en orden. Vale un generador con `yield` o una clase con `__next__` y `StopIteration`.

`Playlist` guarda las canciones en una `ListaEnlazada`. La misma canción puede aparecer más de una vez.

- `agregar(cancion)`: la inserta al final.
- `quitar(id)`: saca la primera aparición. Si ese id no está en la playlist, lanza `CancionNoEncontrada`.
- `cantidad()`
- `__iter__` recorre la playlist usando el iterador de la lista enlazada.

### Pregunta teórica

Para borrar el último nodo hace falta conocer el penúltimo. En una lista enlazada simple, ¿dónde está guardada esa referencia? Una o dos oraciones.

---

## Ejercicio 5 — Pila (10 pts)

Definir `Pila` y `HistorialReproduccion`.

`Pila` se implementa sobre `ListaEnlazada`.

- `apilar(dato)`, `desapilar()`, `ver_tope()`, `esta_vacia()`
- `desapilar` y `ver_tope` sobre una pila vacía lanzan `PilaVaciaError`.

`HistorialReproduccion` usa una `Pila` de `Cancion`.

- `reproducir(cancion)`: apila la canción.
- `anterior()`: devuelve la última canción reproducida y la saca. Si no hay ninguna, lanza `PilaVaciaError`.
- `ultima()`: la devuelve sin sacarla. Si no hay, lanza `PilaVaciaError`.

### Pregunta teórica

Se apilan `"A"`, después `"B"`, después `"C"`. Se desapila una vez. ¿Qué queda en el tope? ¿Cómo se llama esta disciplina?

---

## Ejercicio 6 — Cola (10 pts)

Definir `Cola` y `ColaReproduccion`.

`Cola` se implementa sobre `ListaEnlazada`.

- `encolar(dato)`, `desencolar()`, `ver_frente()`, `esta_vacia()`
- `desencolar` y `ver_frente` sobre una cola vacía lanzan `ColaVaciaError`.

`ColaReproduccion` usa una `Cola` de `Cancion`. Es la cola “up next”.

- `encolar(cancion)`
- `siguiente()`: devuelve la canción que entró primero y la saca. Si no hay ninguna, lanza `ColaVaciaError`.
- `proxima()`: la muestra sin sacarla. Si no hay ninguna, lanza `ColaVaciaError`.

### Pregunta teórica

Se encolan A, después B, después C. El primer `desencolar` devuelve A. ¿Por qué no devuelve C?

---

## Ejercicio 7 — Búsqueda (10 pts)

Definir `busqueda_lineal(canciones, campo, valor)` y `busqueda_binaria(canciones, campo, valor)`.

Reciben y devuelven objetos `Cancion`. No convierten el catálogo a diccionarios.

`busqueda_lineal` devuelve la lista de coincidencias, en el orden recibido. Si no hay ninguna, devuelve `[]`.

- `campo == "titulo"`: igualdad con `titulo`.
- `campo == "artista"`: igualdad con `artista`.
- `campo == "genero"`: igualdad con `genero`.

`busqueda_binaria` busca por igualdad y devuelve una `Cancion` o `None`. El llamado es válido cuando la lista ya está ordenada de menor a mayor por `campo`. Implementar la búsqueda a la mitad, con corte explícito. No recorrer toda la lista.

`campo` en la binaria es `"titulo"`.

### Pregunta teórica

La búsqueda binaria por título pide la lista ordenada por título. Si la lista está ordenada por año, ¿el resultado es confiable? Respondé sí o no, y por qué, en una oración.

---

## Ejercicio 8 — Ordenamiento (10 pts)

Definir `ordenar_seleccion(canciones, campo, descendente)` y `ordenar_insercion(canciones, campo, descendente)`.

Las dos modifican el orden de la lista y devuelven esa misma lista. `campo` es `"anio"`, `"duracion"` o `"titulo"`. Con `descendente=False` el orden es de menor a mayor. `titulo` se compara como cadena.

Tienen que poder usarse así:

- selección por `anio`, ascendente
- inserción por `duracion`, ascendente

### Pregunta teórica

De los dos algoritmos, ¿cuál es estable? Definí estable en una oración.

---

## Ejercicio 9 — Archivo de texto (9 pts)

Definir `guardar_csv(ruta, biblioteca)` y `cargar_csv(ruta)`.

El archivo es CSV con encabezado, codificación UTF-8 y separador coma. Columnas, en este orden: `id,titulo,artista,album,genero,anio,duracion_seg`.

- `guardar_csv` escribe todas las canciones de la biblioteca.
- `cargar_csv` devuelve una `Biblioteca` con objetos `Cancion`.
- Si el archivo no tiene encabezado, si una fila no tiene 7 columnas, o si un número no se puede convertir, lanza `ArchivoInvalidoError`.

La tabla de versiones no entra en este archivo.

### Pregunta teórica

Para leer el registro número 10 de este CSV, ¿hace falta leer los anteriores? Respondé sí o no, y decí si el acceso es secuencial o directo.

---

## Ejercicio 10 — Archivo binario (9 pts)

Definir `guardar_binario(ruta, biblioteca)`, `cargar_binario(ruta)` y `actualizar_registro(ruta, posicion, cancion)`.

Usar `struct` con formato estándar (`<`, sin padding). Las cadenas van en UTF-8, recortadas o rellenadas con `\0` al ancho del campo.

Encabezado, 9 bytes: `"<4scI"`

| Campo | Formato | Valor |
| --- | --- | --- |
| magia | `4s` | `b"AYED"` |
| tema | `c` | `b"M"` |
| cantidad | `I` | cantidad de canciones |

Registro, 98 bytes: `"<I40s32s16sHI"`

| Campo | Formato |
| --- | --- |
| id | `I` |
| titulo | `40s` |
| artista | `32s` |
| genero | `16s` |
| anio | `H` |
| duracion_seg | `I` |

`album` no se guarda en el binario de este examen. Al cargar, usar `album=""`.

`actualizar_registro` abre el archivo en lectura-escritura, se posiciona en el registro `posicion` (desde 0) y escribe solo ese registro. La cantidad del encabezado no cambia.

- Magia distinta de `b"AYED"`, archivo más corto que el encabezado, o `posicion` fuera de rango: `ArchivoInvalidoError`.

### Pregunta teórica

`actualizar_registro` cambia una canción sin reescribir el archivo entero. ¿Qué dato del layout permite calcular el byte donde empieza ese registro?
