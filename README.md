Juego de piedra, papel o tijera en Python

La programación es una de las competencias básicas de la formación actual, y una de las formas más eficaces de aprenderla es construir programas pequeños, completos y fáciles de probar. En este informe se presenta el desarrollo de un juego de piedra, papel o tijera escrito en Python, en el que una persona se enfrenta a la computadora.
Aunque el juego es sencillo, reúne en pocas líneas varios conceptos fundamentales de la programación: la entrada y salida de datos, el uso de variables y listas, la toma de decisiones mediante estructuras condicionales, el uso de operadores lógicos y la importación de módulos de la biblioteca estándar, en este caso el módulo random para generar elecciones al azar.
El objetivo del informe es describir el problema que resuelve el programa, relacionarlo con los contenidos de la asignatura, explicar paso a paso su funcionamiento y reflexionar sobre el impacto que tiene la tecnología, en particular la programación y la aleatoriedad computacional, en la vida cotidiana.

EXPLICACION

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
