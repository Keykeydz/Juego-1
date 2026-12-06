
# 🎮 Piedra, Papel o Tijera

### Juego interactivo desarrollado en Python 3.13.10

Un juego clásico de **Piedra, Papel o Tijera** en el que el usuario compite contra la computadora. El programa utiliza selecciones aleatorias, funciones, estructuras condicionales y ciclos repetitivos para determinar los resultados y llevar un registro de las partidas.

---

## 📌 Tabla de contenidos

- [Descripción del proyecto](#-descripción-del-proyecto)
- [Características](#-características)
- [Tecnologías utilizadas](#-tecnologías-utilizadas)
- [Librerías](#-librerías)
- [Requisitos](#-requisitos)
- [Instalación y ejecución](#-instalación-y-ejecución)
- [Funcionamiento del programa](#-funcionamiento-del-programa)
- [Estructura del código](#-estructura-del-código)
- [Reglas del juego](#-reglas-del-juego)
- [Capturas de pantalla](#-capturas-de-pantalla)
- [Autor](#-autor)

---

## 📝 Descripción del proyecto

Este proyecto consiste en el desarrollo de un juego de Piedra, Papel o Tijera utilizando el lenguaje de programación Python.

El usuario puede seleccionar entre tres opciones: piedra, papel o tijera. Posteriormente, la computadora realiza una elección aleatoria y el programa compara ambas jugadas para determinar el resultado de la ronda.

Además, el sistema incorpora un marcador que registra las victorias, derrotas y empates, mostrando los resultados actualizados después de cada partida y un resumen final cuando el usuario decide salir.

El proyecto fue desarrollado con fines educativos, aplicando conceptos fundamentales de programación.

## ✨ Características

- 🎯 Interacción mediante un menú de opciones en consola.
- 🎲 Selección aleatoria de jugadas por parte de la computadora.
- ⚖️ Comparación automática de las elecciones.
- 🏆 Registro de victorias, derrotas y empates.
- 🔄 Repetición de partidas sin reiniciar el programa.
- ✅ Validación de las opciones ingresadas por el usuario.
- 📊 Visualización del marcador actualizado.
- 🏁 Resumen final de todas las partidas.

---

## 💻 Tecnologías utilizadas

| Tecnología | Versión / Descripción |
|---|---|
| Python | 3.13.10 |
| Git | Control de versiones |
| GitHub | Alojamiento del repositorio |
| Terminal | Ejecución del programa |

## 📚 Librerías

El proyecto utiliza una librería estándar de Python:

### `random`

Es una librería incorporada en Python que permite trabajar con operaciones aleatorias.

En este proyecto se utiliza `random.choice()` para seleccionar aleatoriamente una de las tres opciones disponibles para la computadora.

**Ejemplo de utilización:**

```python
import random

opciones = ["piedra", "papel", "tijera"]

computadora = random.choice(opciones)
```

La función `random.choice()` recibe una lista y devuelve uno de sus elementos de manera aleatoria.

**Nota:** No es necesario instalar esta librería mediante `pip`, ya que forma parte de la biblioteca estándar de Python.

---

## ⚙️ Requisitos

Para ejecutar correctamente el proyecto se necesita:

- Tener instalado Python 3.13.10 o una versión compatible.
- Disponer de una terminal o consola de comandos.
- Tener acceso a los archivos del repositorio.

Para comprobar la versión de Python instalada, ejecutar:

```bash
python --version
```

El resultado esperado es:

```bash
Python 3.13.10
```

---

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio

Abrir una terminal y ejecutar:

```bash
git clone https://github.com/Keykeydz/Juego-1.git
```

Reemplazar `https://github.com/Keykeydz/Juego-1.git` por la dirección de tu repositorio de GitHub.

### 2. Ingresar a la carpeta del proyecto

```bash
cd piedra-papel-tijera
```

### 3. Ejecutar el programa

```bash
python main.py
```

Si el sistema utiliza el comando `python3`, también se puede ejecutar:

```bash
python3 main.py
```

---

## 🧠 Funcionamiento del programa

El programa está organizado mediante diferentes funciones y estructuras de control que permiten desarrollar la lógica del juego.

### 1. Lista de opciones

Se crea una lista llamada `opciones` que almacena los tres elementos disponibles: piedra, papel y tijera.

### 2. Función `determinar_resultado()`

Recibe las elecciones del jugador y de la computadora. Compara ambas opciones y devuelve uno de los siguientes resultados:

- `victoria`
- `derrota`
- `empate`

### 3. Función `jugar()`

Es la función principal del juego. Se encarga de:

- Mostrar el menú de selección.
- Recibir la elección del usuario.
- Validar la opción ingresada.
- Generar la elección aleatoria de la computadora.
- Comparar las jugadas.
- Actualizar los contadores.
- Mostrar el marcador.

### 4. Ciclo `while`

Permite repetir las partidas mientras el usuario no seleccione la opción de salir.

### 5. Resumen final

Cuando el usuario decide terminar, el programa muestra el total de victorias, derrotas y empates acumulados.

---

## 📋 Estructura del código

El proyecto utiliza los siguientes elementos de programación:

| Elemento | Aplicación en el proyecto |
|---|---|
| Variables | Almacenar elecciones y resultados. |
| Listas | Guardar las opciones del juego. |
| Funciones | Organizar y reutilizar el código. |
| Parámetros | Enviar información entre funciones. |
| `if`, `elif`, `else` | Evaluar las condiciones del juego. |
| `while` | Repetir las partidas. |
| `return` | Devolver resultados y controlar el ciclo. |
| `input()` | Recibir datos del usuario. |
| `print()` | Mostrar información en consola. |
| `global` | Acceder a los contadores desde la función. |
| `random.choice()` | Generar elecciones aleatorias. |
| Operadores lógicos | Comparar las condiciones de victoria. |

---

## ⚖️ Reglas del juego

Las reglas implementadas son las tradicionales:

| Jugador | Computadora | Resultado |
|---|---|---|
| Piedra | Tijera | 🏆 Victoria |
| Papel | Piedra | 🏆 Victoria |
| Tijera | Papel | 🏆 Victoria |
| Piedra | Papel | ❌ Derrota |
| Papel | Tijera | ❌ Derrota |
| Tijera | Piedra | ❌ Derrota |
| Misma elección | Misma elección | 🤝 Empate |

---

## 📁 Estructura del proyecto

```text
piedra-papel-tijera/
│
├── main.py          # Código principal del juego
│
└── README.md        # Documentación del proyecto
```

---

## 📸 Capturas de pantalla

En esta sección se pueden agregar imágenes del funcionamiento del programa, como:

- Menú principal.
- Selección del jugador y de la computadora.
- Resultado de una partida.
- Marcador actualizado.
- Resumen final.

---

## 👨‍💻 Autor

**Geovanny Cumanchi**

Proyecto académico desarrollado como práctica de programación utilizando Python.

**Lenguaje:** Python 3.13.10

---

## 📄 Licencia

Este proyecto fue desarrollado con fines educativos y de aprendizaje.

---

⭐ Si te gustó este proyecto, puedes darle una estrella al repositorio.
