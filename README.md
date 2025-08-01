# Métodos de Ordenamiento: Insertion Sort 🧩

## 📖 Materia: Estructura de datos

### 👥 Integrantes del equipo

| Matrícula   | Integrantes                            |
|-------------|----------------------------------------|
| 22230707    | Nayely Cancio Bautista                 |
| 23230247    | Joel Orozco Joaquín                    |
| 23230252    | Hazziel Emir Ramos Jiménez             |
| 23230637    | Mario Jafet Morales Martínez           |
| 23230572    | Omar Gutiérrez Gracia                  |

---

## 📚 Introducción

Este proyecto muestra cómo funciona el algoritmo de ordenamiento **Insertion Sort** usando Python. El código está hecho de forma modular y pensado para que sea fácil de entender y modificar. Muestra visualmente cada paso del proceso de ordenamiento usando matplotlib.


## ✨ Características

-**Información detallada**: Explica el funcionamiento del algoritmo
- Se resaltan los apuntadores, pivotes y variables clave en cada iteración.
-**Ideal**:Aprender y enseñar cómo funciona este algoritmo.
-**visualizacion paso a paso**: Proceso de ordenamiento usando `matplotlib`
-**codigo de colores**: Diferentes colores para lo elemento actuales, clave, ordenados y no procesados 

Descripción:
        - Es un algoritmo de ordenamiento simple que construye el array final
          un elemento a la vez.
        - Es más eficiente que algoritmos como Selection Sort y Bubble Sort.
        
        Complejidad:
        - Tiempo: O(n²) en el peor caso, O(n) en el mejor caso
        - Espacio: O(1) - ordenamiento in-place
        
        Funcionamiento:
        1. Se toma el segundo elemento y se compara con el primero
        2. Si es menor, se intercambia
        3. Se toma el tercer elemento y se inserta en su posición correcta
        4. Se repite el proceso hasta ordenar todo el array
        
        Variables especiales:
        - i: Índice del elemento actual a insertar
        - j: Índice para comparar elementos anteriores
        - key: Valor del elemento a insertar

## 🖼️ Ejemplo visual

aqui pon la captura

![](Captura1.jpg)
![](Captura2.jpg)
![](Captura3.jpg)
![](Captura4.jpg)
![](Captura5.jpg)
![](Captura6.jpg)
![](Captura7.jpg)
![](Captura8.jpg)

---

## Funcionalidades

### Variables especiales del algoritmo

- **i**: Índice del elemento actual a insertar
- **j**: Índice para comparar elementos anteriores  
- **key**: Valor del elemento a insertar

### Código de colores en la visualización

- 🔵 **Azul**: Elemento actual
- 🔴 **Rojo**: Elemento clave
- 🟢 **Verde**: Elementos ya ordenados
- ⚪ **Gris**: Elementos no procesados
## Complejidad del algoritmo

- **Tiempo**: O(n²) en el peor caso, O(n) en el mejor caso
- **Espacio**: O(1) - ordenamiento in-place 

## 📋 Menú

- [x] Implementación modular de Insertion Sort
- [x] Visualización con matplotlib
- [x] Resaltado de variables especiales