1. Introducción
La programación es una de las competencias básicas de la formación actual, y una de las formas más eficaces de aprenderla es construir programas pequeños, completos y fáciles de probar. En este informe se presenta el desarrollo de un juego de piedra, papel o tijera escrito en Python, en el que una persona se enfrenta a la computadora.
Aunque el juego es sencillo, reúne en pocas líneas varios conceptos fundamentales de la programación: la entrada y salida de datos, el uso de variables y listas, la toma de decisiones mediante estructuras condicionales, el uso de operadores lógicos y la importación de módulos de la biblioteca estándar, en este caso el módulo random para generar elecciones al azar.
El objetivo del informe es describir el problema que resuelve el programa, relacionarlo con los contenidos de la asignatura, explicar paso a paso su funcionamiento y reflexionar sobre el impacto que tiene la tecnología, en particular la programación y la aleatoriedad computacional, en la vida cotidiana.
2. Descripción del problema
Piedra, papel o tijera es un juego tradicional de dos participantes. Cada uno elige al mismo tiempo una de tres opciones y el resultado se decide con tres reglas:
•	La piedra gana a la tijera.
•	La tijera gana al papel.
•	El papel gana a la piedra.
•	Si ambos eligen lo mismo, hay empate.
El problema consiste en trasladar este juego a un programa de computadora. Para ello hay que resolver tres necesidades:
1.	Obtener la jugada del usuario: el programa debe pedir a la persona que escriba su elección.
2.	Simular un oponente imparcial: la computadora debe elegir una opción sin conocer la del jugador y sin seguir un patrón predecible, para que el juego sea justo.
3.	Determinar el resultado: el programa debe comparar ambas elecciones aplicando las reglas del juego y mostrar si el jugador ganó, perdió o empató.
En términos de entrada, proceso y salida, el problema queda así:
Etapa	Descripción
Entrada	Texto escrito por el usuario: piedra, papel o tijera
Proceso	Elección aleatoria de la computadora y comparación con las reglas del juego
Salida	Elección de la computadora y resultado: Ganaste, Perdiste o Empate
3. Relación con los contenidos de la asignatura
El programa aplica de forma directa varios contenidos estudiados en la asignatura:
Contenido	Cómo se aplica en el programa
Algoritmos	El juego se resuelve con una secuencia ordenada de pasos: pedir la jugada, generar la de la computadora, comparar y mostrar el resultado.
Variables	Las variables jugador y computadora guardan las elecciones de cada participante.
Tipos de datos	Las jugadas se manejan como cadenas de texto (str).
Estructuras de datos: listas	La lista opciones = ['piedra', 'papel', 'tijera'] reúne las jugadas válidas.
Entrada y salida de datos	input() recibe la jugada del usuario y print() muestra mensajes y resultados.
Estructuras condicionales	La cadena if / elif / else decide entre empate, victoria o derrota.
Operadores relacionales y lógicos	Se usa == para comparar textos y and para exigir que se cumplan dos condiciones a la vez.
Módulos y bibliotecas	Se importa el módulo random y se usa su función random.choice().
Comentarios y documentación	El comentario # La computadora elige aleatoriamente explica la intención del código.
Además, el ejercicio introduce una idea importante de las ciencias de la computación: la aleatoriedad. Las computadoras son máquinas deterministas, por lo que no generan azar real, sino números pseudoaleatorios calculados por un algoritmo. Para un juego como este, esa pseudoaleatoriedad es suficiente para que la computadora sea un oponente impredecible.
4. Explicación del sistema desarrollado
4.1 Código fuente
import random

print ('JUEGO DE PIEDRA, PAPEL O TIJERA')
print('Escriba la opcion elejida')
opciones = ['piedra', 'papel', 'tijera']

jugador = input('Elige piedra, papel o tijera: ')

# La computadora elige aleatoriamente
computadora = random.choice(opciones)
print('Elección de la computadora:', computadora)

if jugador == computadora:
    print('Empate')

elif (jugador == 'piedra' and computadora == 'tijera'):
    print ('Ganaste')
elif (jugador == 'tijera' and computadora == 'papel'):
    print ('Ganaste')
elif (jugador == 'papel' and computadora == 'piedra'):
    print ('Ganaste')

else:
    print('Perdiste')

print('Fin del juego')
4.2 Funcionamiento paso a paso
1.	Importación del módulo: import random carga el módulo de Python que permite hacer elecciones al azar.
2.	Presentación: dos instrucciones print() muestran el título del juego y una indicación para el usuario.
3.	Definición de las opciones: la lista opciones guarda las tres jugadas válidas. Esta lista es la que usa la computadora para elegir.
4.	Jugada del usuario: input() muestra el mensaje Elige piedra, papel o tijera: y guarda lo que la persona escribe en la variable jugador.
5.	Jugada de la computadora: random.choice(opciones) toma al azar uno de los tres elementos de la lista y lo guarda en la variable computadora. Cada opción tiene la misma probabilidad de salir (1/3). Luego se muestra esa elección en pantalla.
6.	Comprobación de empate: si jugador y computadora son iguales, se imprime Empate.
7.	Comprobación de victoria: las tres ramas elif revisan los únicos tres casos en los que el jugador gana. Cada una usa el operador and para verificar la jugada del jugador y la de la computadora al mismo tiempo.
8.	Derrota: si no hubo empate ni victoria, el bloque else imprime Perdiste.
9.	Cierre: el programa muestra Fin del juego y termina.
4.3 Ejemplo de ejecución
JUEGO DE PIEDRA, PAPEL O TIJERA
Escriba la opcion elejida
Elige piedra, papel o tijera: piedra
Elección de la computadora: tijera
Ganaste
Fin del juego
4.4 Tabla de resultados posibles
Con tres opciones por jugador existen 9 combinaciones. El programa las cubre todas:
Jugador / Computadora	Piedra	Papel	Tijera
Piedra	Empate	Perdiste	Ganaste
Papel	Ganaste	Empate	Perdiste
Tijera	Perdiste	Ganaste	Empate
4.5 Limitaciones detectadas y mejoras propuestas
Al probar el programa se identificaron algunos puntos que se pueden mejorar:
•	Entrada sensible a mayúsculas y espacios: si el usuario escribe Piedra o piedra con un espacio al final, el texto no coincide con 'piedra' y el programa lo trata como derrota. Se soluciona con jugador = input(...).strip().lower().
•	Entradas no válidas: si se escribe una palabra que no es una opción (por ejemplo, lapiz), el programa responde Perdiste en lugar de avisar del error. Conviene validar con if jugador not in opciones.
•	Una sola partida: el juego termina después de una ronda. Un bucle while permitiría jugar varias veces y llevar un marcador.
•	Código repetido: las tres ramas que imprimen Ganaste pueden reunirse en una sola condición usando un diccionario de reglas.
•	Ortografía: el mensaje opcion elejida debería decir opción elegida.
Una versión mejorada que aplica estas ideas:
import random

opciones = ['piedra', 'papel', 'tijera']
gana_a = {'piedra': 'tijera', 'tijera': 'papel', 'papel': 'piedra'}
victorias = derrotas = empates = 0

print('JUEGO DE PIEDRA, PAPEL O TIJERA')

while True:
    jugador = input('Elige piedra, papel o tijera (o salir): ').strip().lower()
    if jugador == 'salir':
        break
    if jugador not in opciones:
        print('Opción no válida, intenta de nuevo.')
        continue

    computadora = random.choice(opciones)
    print('Elección de la computadora:', computadora)

    if jugador == computadora:
        print('Empate')
        empates += 1
    elif gana_a[jugador] == computadora:
        print('Ganaste')
        victorias += 1
    else:
        print('Perdiste')
        derrotas += 1

print(f'Marcador final: {victorias} victorias, {derrotas} derrotas, {empates} empates')
print('Fin del juego')
5. Reflexión sobre el impacto de la tecnología
Un programa tan corto como este muestra algo que ocurre a gran escala en el mundo actual: reglas que antes aplicaban las personas ahora las ejecuta una computadora de forma automática, rápida y sin equivocarse. Lo mismo que hace el juego al decidir quién gana lo hacen los sistemas que calculan notas, aprueban pagos o recomiendan contenidos. Entender cómo se escriben esas reglas ayuda a ser un usuario más crítico de la tecnología y no solo un consumidor de ella.
La aleatoriedad que usa el juego también tiene un papel importante fuera del entretenimiento. Los números pseudoaleatorios se utilizan en la seguridad informática para generar contraseñas y claves de cifrado, en simulaciones científicas, en sorteos y en estudios estadísticos. Para un juego basta con el módulo random, pero en seguridad se necesitan generadores más robustos, como el módulo secrets de Python, porque un patrón predecible podría ser aprovechado por un atacante. Esto enseña que una misma herramienta debe elegirse según el nivel de responsabilidad del sistema.
En el ámbito educativo, los videojuegos sencillos son una puerta de entrada a la programación. Permiten practicar lógica, resolver problemas y ver resultados de inmediato, lo que motiva a seguir aprendiendo. Además, desarrollar estas habilidades abre oportunidades laborales en un mercado donde la demanda de perfiles tecnológicos sigue creciendo.
Sin embargo, la tecnología también plantea retos. El uso excesivo de videojuegos puede afectar el descanso, el rendimiento académico y la vida social, y los sistemas automáticos pueden reproducir errores o sesgos de quienes los programan. Las limitaciones detectadas en este mismo proyecto, como tratar una entrada no válida como derrota, muestran que un programa hace exactamente lo que se le indica y no lo que se quiso decir. Por eso, quien programa tiene la responsabilidad de probar su trabajo, pensar en los casos que no son obvios y diseñar sistemas justos y claros para las personas que los usarán.
6. Conclusión
El juego de piedra, papel o tijera cumple su objetivo: permite a una persona jugar contra la computadora, que elige de forma aleatoria, y determina correctamente el resultado en las nueve combinaciones posibles. Su desarrollo permitió aplicar contenidos clave de la asignatura, como variables, listas, entrada y salida de datos, condicionales, operadores lógicos y uso de módulos. El análisis de sus limitaciones dio lugar a una versión mejorada con validación de datos, repetición de partidas y marcador, y la reflexión final recuerda que incluso los programas más simples forman parte de una tecnología que influye en la vida diaria y que debe construirse con responsabilidad.
