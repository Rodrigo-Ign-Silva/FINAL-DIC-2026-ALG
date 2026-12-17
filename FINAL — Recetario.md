# Examen — Recetario

**Cátedra:** 00184 — Algoritmos y Estructuras de Datos  
**Cuatrimestre:** C2 2026  
**Tema:** Recetario  
**Lenguaje:** Python 3  
**Puntaje:** 100 puntos

Cada ejercicio corresponde a una fila del mapa del dominio de la consigna (sección 2). Las excepciones no tienen ejercicio propio: se implementan en el ejercicio donde el dominio las necesita.

## Condiciones

- Un archivo por ejercicio, en la carpeta `recetario/`: `ejercicio1.py` … `ejercicio10.py`. Los ejercicios posteriores pueden importar los anteriores.
- Las muestras están en `recetario/platos.csv` y `recetario/insumos.csv`.
- La pregunta teórica se responde en el mismo archivo, en un comentario que empiece con `# TEORIA`.
- Biblioteca estándar de Python. En búsqueda y ordenamiento no se aceptan `sorted`, `list.sort` ni `bisect`.
- `Pila` y `Cola` se apoyan en `ListaSimple`. Un `list` de Python como almacenamiento de esos TAD no cumple el ejercicio.
- Cada excepción propia hereda de `Exception`. El mensaje puede ser breve. No se usa `except:` sin tipo.
- Las clases de un ejercicio se reutilizan en los siguientes. No hace falta redefinirlas.

## Datos de este examen

Platos:

| codigo | nombre | minutos | nivel | tipo |
| --- | --- | --- | --- | --- |
| 4 | Guacamole | 10 | facil | salsa |
| 7 | Pico de gallo | 15 | facil | salsa |
| 11 | Arroz blanco | 20 | facil | base |
| 15 | Frijoles de olla | 50 | media | base |
| 18 | Tacos de pollo | 40 | media | plato |
| 22 | Enchiladas verdes | 55 | media | plato |
| 30 | Mole poblano | 120 | dificil | plato |

Bases (`plato_codigo` usa `base_codigo`):

| plato_codigo | base_codigo |
| --- | --- |
| 18 | 7 |
| 18 | 4 |
| 22 | 18 |
| 22 | 15 |
| 30 | 15 |
| 30 | 11 |

Insumos:

| plato_codigo | nombre | cantidad | unidad |
| --- | --- | --- | --- |
| 4 | palta | 2 | u |
| 4 | lima | 1 | u |
| 4 | cilantro | 10 | g |
| 7 | tomate | 2 | u |
| 7 | cebolla | 1 | u |
| 7 | cilantro | 5 | g |
| 11 | arroz | 200 | g |
| 11 | agua | 400 | ml |
| 15 | porotos | 250 | g |
| 15 | cebolla | 1 | u |
| 18 | tortilla | 4 | u |
| 18 | pollo | 300 | g |
| 22 | tortilla | 6 | u |
| 22 | salsa verde | 200 | ml |
| 30 | chocolate | 40 | g |
| 30 | chile | 3 | u |

El nivel se ordena `facil` < `media` < `dificil`. No es el orden alfabético.

Las comidas del plan son exactamente estas cadenas: `desayuno`, `almuerzo`, `merienda`, `cena`.

## Dónde va cada excepción

| Excepción | Ejercicio |
| --- | --- |
| `RecetaAusente` | 2 y 4 |
| `BaseAusente` | 3 |
| `InsumoVacio` | 3 |
| `PilaSinElementos` | 5 |
| `ColaSinElementos` | 6 |
| `ArchivoMalFormado` | 9 y 10 |

---

## Ejercicio 1 — Entidad del catálogo (8 pts)

Definir la clase `Plato` en `ejercicio1.py`.

Constructor, en este orden: `codigo`, `nombre`, `minutos`, `nivel`, `tipo`.

- `__str__` devuelve `"22 Enchiladas verdes | 55 min | media | plato"`.
- `__eq__` es verdadero cuando el otro objeto es un `Plato` con el mismo `codigo`, aunque el resto de los atributos difiera.

### Pregunta teórica

¿Cuál atributo es la identidad del plato y cuál es estado? ¿La identidad debería poder cambiar después de construido el objeto? Respondé sí o no, en una oración.

---

## Ejercicio 2 — Catálogo (8 pts)

Definir la clase `Cuaderno` y la excepción `RecetaAusente` en `ejercicio2.py`.

En este ejercicio el cuaderno puede guardarse en un `list` de Python. A partir del ejercicio 4 la colección principal del dominio es una lista enlazada propia.

- `anotar(plato)`: si el `codigo` ya estaba, reemplaza ese objeto.
- `abrir(codigo)`: devuelve el `Plato`. Si no está, lanza `RecetaAusente`.
- `hojas()`: devuelve los platos en el orden en que quedaron cargados.
- `cuantos()`: devuelve cuántos hay.

### Pregunta teórica

`abrir` lanza una excepción cuando el codigo no está, en lugar de devolver `None`. ¿Qué gana quien llama al método? Una oración.

---

## Ejercicio 3 — Relación recursiva (12 pts)

Definir `componentes(codigo, cuaderno, bases, insumos)` en `ejercicio3.py`.

- `bases` es una lista de pares `(plato_codigo, base_codigo)`.
- `insumos` es una lista de tuplas `(plato_codigo, nombre, cantidad, unidad)`.
- La función devuelve una lista de tuplas `(nombre, cantidad, unidad)`.

Orden: primero cada base, en el orden de la tabla, con el mismo criterio y agotando esa base antes de la hermana; después, los insumos propios del plato, en el orden de la tabla.

Con los datos de este examen, `componentes(22, ...)` devuelve:

1. `("tomate", 2, "u")`
2. `("cebolla", 1, "u")`
3. `("cilantro", 5, "g")`
4. `("palta", 2, "u")`
5. `("lima", 1, "u")`
6. `("cilantro", 10, "g")`
7. `("tortilla", 4, "u")`
8. `("pollo", 300, "g")`
9. `("porotos", 250, "g")`
10. `("cebolla", 1, "u")`
11. `("tortilla", 6, "u")`
12. `("salsa verde", 200, "ml")`

`componentes(4, ...)` devuelve `[("palta", 2, "u"), ("lima", 1, "u"), ("cilantro", 10, "g")]`.

- Caso base: el plato no tiene bases. Se devuelven solo sus insumos (puede ser una lista vacía).
- Si `codigo` no está en el cuaderno, lanza `RecetaAusente`.
- Si un `base_codigo` no está en el cuaderno, lanza `BaseAusente`.
- Si una fila de insumos de un plato que se está expandiendo tiene el nombre vacío, lanza `InsumoVacio`.

### Pregunta teórica

Escribí la traza de `componentes(22)` con los datos del enunciado. Alcanza con el `codigo` de cada llamado y el orden en que entran, hasta el caso base.

---

## Ejercicio 4 — Colección lineal principal (14 pts)

Definir `Nodo`, `ListaSimple` y `PlanSemanal` en `ejercicio4.py`.

`Nodo` guarda `valor` y `proximo`. `proximo` arranca en `None`.

`ListaSimple` se implementa con nodos. No usa un `list` para guardar los valores.

- `vacia()`, `largo()`
- `poner_al_final(valor)`, `poner_al_inicio(valor)`
- `sacar_cabeza()`: saca el primer nodo y devuelve su valor. Pila y cola se apoyan en este método.
- `quitar_si(condicion)`: `condicion` es una función de un argumento. Quita el primer nodo cuyo valor la cumple. Si ninguno la cumple, no cambia la lista y devuelve `False`. Si lo quita, devuelve `True`.
- `__iter__`: un `for` recorre los valores en orden. Vale un generador con `yield` o una clase con `__next__` y `StopIteration`.

`PlanSemanal` guarda pares `(comida, plato)` en una `ListaSimple`.

- `asignar(comida, plato)`: si esa comida ya tenía un plato, reemplaza el plato y el par queda en el mismo lugar. Si `comida` no es una de las cuatro cadenas, lanza `ValueError`.
- `liberar(comida)`: saca el plato de esa comida. Si esa comida no tiene plato, lanza `RecetaAusente`.
- `plato_de(comida)`: devuelve el `Plato`. Si la comida no tiene, lanza `RecetaAusente`.
- `__iter__` recorre los pares `(comida, plato)` en el orden en que se asignaron, usando el iterador de la lista.

### Pregunta teórica

Para borrar el último nodo hace falta conocer el penúltimo. En esta lista simple, ¿en qué atributo del nodo anterior está esa referencia, y cómo se llega hasta él? Una o dos oraciones.

---

## Ejercicio 5 — Pila (10 pts)

Definir `Pila` y `BitacoraCocina` en `ejercicio5.py`.

`Pila` se implementa sobre `ListaSimple`.

- `empujar(dato)`, `sacar()`, `mirar()`, `sin_elementos()`
- `sacar` y `mirar` sobre una pila vacía lanzan `PilaSinElementos`.

`BitacoraCocina` usa una `Pila` de `Plato`.

- `preparar(plato)`: empujan el plato.
- `retroceder()`: devuelve el último plato preparado y lo saca. Si no hay ninguno, lanza `PilaSinElementos`.
- `vigente()`: devuelve el último sin sacarlo. Si no hay, lanza `PilaSinElementos`.

### Pregunta teórica

Se empujan `"Sopa"`, después `"Guiso"`, después `"Postre"`. Se saca una vez. ¿Qué queda en el tope? ¿Cómo se llama esta disciplina?

---

## Ejercicio 6 — Cola (10 pts)

Definir `Cola` y `TurnosCocina` en `ejercicio6.py`.

`Cola` se implementa sobre `ListaSimple`.

- `entrar(dato)`, `salir()`, `ver_primero()`, `sin_elementos()`
- `salir` y `ver_primero` sobre una cola vacía lanzan `ColaSinElementos`.

`TurnosCocina` usa una `Cola` de `Plato`.

- `agendar(plato)`
- `despachar()`: devuelve el plato que entró primero y lo saca. Si no hay ninguno, lanza `ColaSinElementos`.
- `en_frente()`: lo muestra sin sacarlo. Si no hay ninguno, lanza `ColaSinElementos`.

### Pregunta teórica

Se hacen entrar `"Horno"`, después `"Olla"`, después `"Sarten"`. El primer `salir` devuelve `"Horno"`. ¿Por qué no devuelve `"Sarten"`?

---

## Ejercicio 7 — Búsqueda (10 pts)

Definir `filtrar_platos(platos, insumos, campo, valor)` y `buscar_por_minutos(platos, minutos)` en `ejercicio7.py`.

Reciben y devuelven objetos `Plato`. No convierten el cuaderno a diccionarios.

`insumos` es la lista de tuplas `(plato_codigo, nombre, cantidad, unidad)`.

`filtrar_platos` devuelve la lista de coincidencias, en el orden de `platos`. Si no hay ninguna, devuelve `[]`.

- `campo == "nombre"`: igualdad con `nombre`.
- `campo == "tipo"`: igualdad con `tipo`.
- `campo == "insumo"`: el plato tiene una fila de insumos con ese `nombre`.

`buscar_por_minutos` busca por igualdad de `minutos` y devuelve un `Plato` o `None`. El llamado es válido cuando `platos` ya está ordenada de menor a mayor por `minutos`. Implementar la búsqueda a la mitad, con corte explícito. No recorrer toda la lista.

### Pregunta teórica

La búsqueda por minutos pide la lista ordenada por minutos. Si la lista está ordenada por nombre, ¿el resultado es confiable? Respondé sí o no, y por qué, en una oración.

---

## Ejercicio 8 — Ordenamiento (10 pts)

Definir `por_seleccion(platos, campo, descendente)` y `por_insercion(platos, campo, descendente)` en `ejercicio8.py`.

Las dos modifican el orden de la lista y devuelven esa misma lista. `campo` es `"minutos"` o `"nivel"`. Con `descendente=False` el orden es de menor a mayor. `minutos` se compara como entero. Para nivel el orden es `facil` < `media` < `dificil`, no el alfabético.

Tienen que poder usarse así:

- selección por `nivel`, descendente
- inserción por `minutos`, descendente

### Pregunta teórica

De los dos algoritmos, ¿cuál es estable? Si dos platos son nivel `facil`, ¿ese algoritmo los deja en el orden original? Definí estable en una oración.

---

## Ejercicio 9 — Archivo de texto (9 pts)

Definir estas cuatro funciones en `ejercicio9.py`:

- `exportar_platos(ruta, cuaderno)`
- `importar_platos(ruta)` → `Cuaderno`
- `exportar_insumos(ruta, insumos)`
- `importar_insumos(ruta)` → lista de tuplas `(codigo, nombre, cantidad, unidad)`

CSV con encabezado, UTF-8, separador coma. El orden de las columnas no es el del constructor ni el de la tupla en memoria.

Platos: `nombre,codigo,tipo,nivel,minutos`. Muestra: `recetario/platos.csv`.

Insumos: `unidad,cantidad,nombre,codigo`. Muestra: `recetario/insumos.csv`. `importar_insumos` igual arma las tuplas como `(codigo, nombre, cantidad, unidad)`.

Si un archivo no tiene encabezado, si una fila no tiene la cantidad de columnas de su tabla, o si un número no se puede convertir, lanza `ArchivoMalFormado`.

### Pregunta teórica

Para leer el registro número 3 de `platos.csv`, ¿hace falta leer los anteriores? Respondé sí o no, y decí si el acceso es secuencial o directo.

---

## Ejercicio 10 — Archivo binario (9 pts)

Definir `guardar_binario(ruta, cuaderno)`, `cargar_binario(ruta)` y `actualizar_minutos(ruta, posicion, minutos)` en `ejercicio10.py`.

Usar `struct` con formato estándar (`<`, sin padding). Las cadenas van en UTF-8, recortadas o rellenadas con `\0` al ancho del campo.

Encabezado, 11 bytes: `"<4sBHI"`

| Campo | Formato | Valor |
| --- | --- | --- |
| magia | `4s` | `b"COCI"` |
| version | `B` | `1` |
| reserva | `H` | `0` |
| cantidad | `I` | cantidad de platos |

Registro, 38 bytes: `"<H10s24sH"`

| Campo | Formato |
| --- | --- |
| codigo | `H` |
| nivel | `10s` |
| nombre | `24s` |
| minutos | `H` |

`tipo` no se guarda en el binario de este examen. Al cargar, usar `tipo=""`. Los insumos no entran en este binario.

`actualizar_minutos` abre el archivo en lectura-escritura, se posiciona en el campo `minutos` del registro `posicion` (desde 0) y escribe solo ese `H`. No reescribe el resto del registro. La cantidad del encabezado no cambia.

- Magia distinta de `b"COCI"`, archivo más corto que el encabezado, o `posicion` fuera de rango: `ArchivoMalFormado`.

### Pregunta teórica

`actualizar_minutos` cambia los minutos de un plato sin reescribir el registro entero. ¿Qué datos del layout permiten calcular el byte donde empieza el campo minutos?
