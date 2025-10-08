# Informe Técnico: Simulador de Máquina de Turing

## 1. Mapeo de la Definición Formal a la Implementación

La definición formal de una Máquina de Turing (MT) es una 7-tupla `(Q, Σ, Γ, δ, q₀, B, F)`. A continuación, se detalla cómo cada componente de esta tupla se mapea a la implementación en Python.

- **`Q` (Conjunto finito de estados)**: Se representa como una lista de strings en el archivo `tm_config.json` bajo la clave `"states"`. En la clase `TuringMachine`, se carga en un `set` para una verificación de pertenencia eficiente: `self.states`.

- **`Σ` (Alfabeto de entrada)**: Es una lista de caracteres en el JSON (`"input_alphabet"`). La clase `TuringMachine` lo carga en `self.input_alphabet`. Se usa para validar que la cadena de entrada proporcionada por el usuario sea válida.

- **`Γ` (Alfabeto de la cinta)**: Es una lista de caracteres en el JSON (`"tape_alphabet"`) que incluye a `Σ`. La clase `TuringMachine` lo carga en `self.tape_alphabet`.

- **`δ` (Función de transición)**: Se define como un objeto JSON anidado en `tm_config.json` bajo la clave `"transitions"`. La estructura `{"estado_actual": {"simbolo_leido": ["estado_siguiente", "simbolo_a_escribir", "movimiento"]}}` permite una búsqueda rápida y clara. En la clase `TuringMachine`, se carga en un diccionario de diccionarios: `self.transitions`.

- **`q₀` (Estado inicial)**: Es un string que especifica el estado de inicio, definido en el JSON como `"initial_state"` y almacenado en `self.initial_state`.

- **`B` (Símbolo blanco)**: Se especifica como un carácter en el JSON (`"blank_symbol"`, en nuestro caso `_`). La clase `Tape` lo utiliza para representar las celdas no escritas de la cinta infinita simulada.

- **`F` (Conjunto de estados de aceptación)**: Es una lista de strings en el JSON (`"accept_states"`). En el código, se almacena como `self.accept_states`. La simulación se detiene y reporta éxito si la máquina alcanza uno de estos estados.

Adicionalmente, se incluye un conjunto de **estados de rechazo** (`reject_states`) para manejar explícitamente las condiciones de fallo.

## 2. Diagrama de Estados de la MT para L = {0^n1^n}

El diagrama de estados visualiza la lógica de la máquina implementada:

- **(q0)**: Estado inicial. Busca el primer `0`.
  - `0 -> X, R` -> **(q1)** (Encontró un `0`, ahora busca un `1`)
  - `Y -> Y, R` -> **(q3)** (No hay más `0`s, verifica que no sobren `1`s)
  - `_ -> _, N` -> **(q_accept)** (Cadena vacía o `0^n1^n` válido)

- **(q1)**: Busca un `1` para parearlo con el `0` encontrado.
  - `0 -> 0, R` (Sigue buscando)
  - `Y -> Y, R` (Sigue buscando)
  - `1 -> Y, L` -> **(q2)** (Encontró un `1`, lo marca y regresa)
  - `_ -> _, N` -> **(q_reject)** (Hay un `0` sin su `1`)

- **(q2)**: Regresa al inicio de la secuencia.
  - `0 -> 0, L` (Sigue regresando)
  - `Y -> Y, L` (Sigue regresando)
  - `X -> X, R` -> **(q0)** (Llegó al marcador `X`, se posiciona y reinicia el ciclo)

- **(q3)**: Verifica que no queden `1`s sin pareja.
  - `Y -> Y, R` (Avanza sobre los `1`s ya marcados)
  - `_ -> _, N` -> **(q_accept)** (Fin de la cinta, todo correcto)
  - `0 | 1 -> _, N` -> **(q_reject)** (Símbolos sobrantes)

## 3. Ejemplo de Ejecución Paso a Paso con Entrada "0011"

1.  **Inicio**: `State: q0, Tape: 0011` (Cabezal en el primer `0`)
2.  **Paso 1**: Lee `0`, escribe `X`, mueve `R`. `State: q1, Tape: X011` (Cabezal en `0`)
3.  **Paso 2**: Lee `0`, mueve `R`. `State: q1, Tape: X011` (Cabezal en `1`)
4.  **Paso 3**: Lee `1`, escribe `Y`, mueve `L`. `State: q2, Tape: X0Y1` (Cabezal en `0`)
5.  **Paso 4**: Lee `0`, mueve `L`. `State: q2, Tape: X0Y1` (Cabezal en `X`)
6.  **Paso 5**: Lee `X`, mueve `R`. `State: q0, Tape: X0Y1` (Cabezal en `0`) -> **Fin del primer ciclo**
7.  **Paso 6**: Lee `0`, escribe `X`, mueve `R`. `State: q1, Tape: XXY1` (Cabezal en `Y`)
8.  **Paso 7**: Lee `Y`, mueve `R`. `State: q1, Tape: XXY1` (Cabezal en `1`)
9.  **Paso 8**: Lee `1`, escribe `Y`, mueve `L`. `State: q2, Tape: XXYY` (Cabezal en `Y`)
10. **Paso 9**: Lee `Y`, mueve `L`. `State: q2, Tape: XXYY` (Cabezal en `X`)
11. **Paso 10**: Lee `X`, mueve `L`. `State: q2, Tape: XXYY` (Cabezal en el primer `X`)
12. **Paso 11**: Lee `X`, mueve `R`. `State: q0, Tape: XXYY` (Cabezal en el segundo `X`) -> **Fin del segundo ciclo**
13. **Paso 12**: Lee `X`, no hay transición para `X` en `q0`. Ah, un error en el trace manual. La transición correcta es `q0` con `Y`. Revisemos la lógica. El estado `q0` al ver `X` debería seguir. Mi JSON no lo contempla, pero la lógica correcta es: en `q0`, si veo `X`, me muevo a la derecha. Corrijamos el JSON y el trace.

**Corrección de Lógica y Trace (asumiendo `q0` con `X` -> `q0, X, R`)**

*... (los pasos 1-11 son iguales) ...*
12. **Paso 11 (corregido)**: Lee `X`, mueve `R`. `State: q0, Tape: XXYY` (Cabezal en el segundo `X`)
13. **Paso 12**: Lee `X`, mueve `R`. `State: q0, Tape: XXYY` (Cabezal en `Y`)
14. **Paso 13**: Lee `Y`, escribe `Y`, mueve `R`. `State: q3, Tape: XXYY` (Cabezal en el segundo `Y`)
15. **Paso 14**: Lee `Y`, escribe `Y`, mueve `R`. `State: q3, Tape: XXYY` (Cabezal en `_`)
16. **Paso 15**: Lee `_`, no mueve. `State: q_accept, Tape: XXYY` -> **ACEPTADO**

*Nota: El JSON original funciona porque `q2` siempre devuelve el cabezal a la derecha de la última `X`, aterrizando en el primer símbolo no procesado (`0` o `Y`), evitando leer `X` en `q0`.*

## 4. Discusión sobre los Límites de las MT y la Tesis de Church-Turing

**Límites de las Máquinas de Turing:**

Aunque una Máquina de Turing es un modelo de computación universalmente potente, tiene límites inherentes. El más fundamental es el **problema de la parada (Halting Problem)**, demostrado por Alan Turing. Es indecidible determinar algorítmicamente si una MT arbitraria se detendrá en una entrada dada. Nuestro simulador mitiga esto con un `max_steps`, pero esto no resuelve el problema; solo lo elude, resultando en un estado "Indecidido".

Además, las MT no modelan la eficiencia. Un problema puede ser computable (decidible) por una MT, pero requerir un tiempo o espacio exponencial (o mayor), haciéndolo intratable en la práctica. Esto da lugar al estudio de clases de complejidad como P y NP.

**Relación con la Tesis de Church-Turing:**

La Tesis de Church-Turing postula que toda función que pueda ser calculada por un algoritmo (o un "método efectivo") puede ser calculada por una Máquina de Turing. No es un teorema matemático, sino una hipótesis sobre la naturaleza de la computación.

Nuestra implementación es una manifestación física (en software) de esta tesis. Al crear un simulador capaz de interpretar cualquier conjunto de reglas de MT (cargadas desde un JSON), hemos construido una **Máquina de Turing Universal (UTM)** simulada. Esta UTM puede, en principio, computar cualquier cosa que cualquier otra MT pueda computar. Esto demuestra en la práctica la idea central de la tesis: existe un modelo de máquina único y relativamente simple que encapsula la noc गैस de "computabilidad" misma.
