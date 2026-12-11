# Sistema de Gestión de Recaudaciones de Buses

Programa desarrollado en Python para simular y controlar la recaudación mensual de una empresa de transporte, gestionando hasta un máximo de 80 buses y 40 líneas.

## Funcionalidades del programa

* **Configuración e inicialización:** Solicita la cantidad de buses y líneas activas en el mes (dentro de los límites establecidos) y genera automáticamente montos aleatorios de recaudación entre 5,000 y 12,000 soles por cada recorrido.
* **Análisis de máximos y mínimos:** Identifica el bus con mayor recaudación total, el bus con mayor recaudación por cada línea y la línea con menor recaudación por cada bus, contemplando posibles empates sin utilizar las funciones nativas `max()` ni `min()`.
* **Ordenamiento:** Ordena y muestra los buses de mayor a menor recaudación total mediante algoritmos clásicos de ordenamiento implementados manualmente.
* **Búsqueda lineal:** Permite consultar cuánto recaudó un bus específico en una línea determinada recorriendo la estructura de datos de forma secuencial.
* **Intercambio de datos:** Intercambia los montos recaudados entre dos buses dentro de una misma línea sin pérdida de información.
* **Módulo recursivo:** Incluye una funcionalidad adicional resuelta mediante funciones recursivas.
* **Menú interactivo:** Integra todas las operaciones en un menú en consola hasta que el usuario decida finalizar.

## Estructura y lógica
El código está organizado bajo un enfoque modular y utiliza conceptos básicos de programación como variables, instrucciones selectivas, repetitivas, funciones recursivas, así como estructuras básicas como listas.

* **Listas bidimensionales (matrices):** Almacenan los montos recaudados cruzando los buses (filas) con las líneas activas (columnas), facilitando el acceso y modificación de cada registro.
* **Estructuras selectivas (condicionales):** Validan los límites ingresados por el usuario, gestionan la navegación del menú y detectan empates al comparar montos máximos y mínimos.
* **Bucles (ciclos repetitivos):** Recorren la matriz para generar los montos aleatorios, realizar la búsqueda lineal, aplicar el algoritmo de ordenamiento y mantener activo el menú hasta finalizar.
* **Funciones modulares:** Separan cada requerimiento del sistema (generación de datos, búsqueda, ordenamiento, intercambio y reportes) en bloques independientes para mantener el código ordenado.
* **Recursividad:** Resuelve una funcionalidad adicional del sistema dividiendo el cálculo en llamadas sucesivas sobre los datos sin depender de ciclos tradicionales.


## Cómo ejecutarlo

1. Descarga o clona este repositorio:
   ```bash
   git clone https://github.com
   ```

2. Entra a la carpeta del proyecto:
   ```bash
   cd gestion-recaudaciones-buses
   ```

3. Ejecuta el archivo con Python 3:
   ```bash
   python "Proyecto gestion-recaudaciones-buses.py"
   ```
