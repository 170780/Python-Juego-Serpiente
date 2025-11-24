import turtle
import time
import random


class SnakeGame:
    def __init__(self, width=600, height=600, color='green'):
        """Inicializa los componentes del juego."""
        # Inicializa el lienzo de pantalla.
        self._ancho = width
        self._alto = height
        self.screen = turtle.Screen()
        self.screen.title("Juego snake")
        self.screen.bgcolor(color)
        self.screen.setup(width=width, height=height)
        self.screen.tracer(0)
        # Inicializa la serpiente
        self.snake = turtle.Turtle()
        self.snake.speed(0)
        self.snake.shape("square")
        self.snake.color("black")
        self.snake.penup()
        self.snake.goto(0, 0)
        # Inicializar el texto que se muestra por pantalla
        self.texto = turtle.Turtle()
        self.texto.speed(0)
        self.texto.shape("square")
        self.texto.color("white")
        self.texto.penup()
        self.texto.hideturtle()
        self.texto.goto(0, (height / 2) - 40 )
        # self._print_score()
        # Inicializacion de la comida de la serpiente
        self.comida = turtle.Turtle()
        self.comida.speed(0)
        self.comida.shape('circle')
        self.comida.color('red')
        self.comida.penup()
        self.comida.goto(0, 100)
        # Atributos de la clase # Implementa los movimientos de la serpiente 
        self._direccion = None
        self._delay = 0.1
        self._score = 0
        self._hight_score = 0
        self.snake_cuerpo = []
        # Asociacion de los movimientos de las teclas # Mueva la serpiente utilizando el teclado
        self.screen.listen()
        self.screen.onkeypress(self.arriba, 'w')
        self.screen.onkeypress(self.abajo, 's')
        self.screen.onkeypress(self.izquierda, 'a')
        self.screen.onkeypress(self.derecha, 'd')
        # Sacamos el texto por pantalla
        self._print_score()
    def arriba(self):
        """Este metodo define el movimiento hacia arriba de la serpiente"""
        if self._direccion != "abajo":
            self._direccion = "arriba"
    def abajo(self):
        if self._direccion != "arriba":
            self._direccion = "abajo"
    def izquierda(self):
        if self._direccion != "derecha":
            self._direccion = "izquierda"
    def derecha(self):
        if self._direccion != "izquierda":
            self._direccion = "derecha"
    def move(self):
        # Obtener las coordenadas de la serpiente
        hx, hy = self.snake.xcor(), self.snake.ycor()
        # Movemos el cuerpo de la serpiente
        for i in range(len(self.snake_cuerpo)-1, 0, -1, ):
            x = self.snake_cuerpo[i-1].xcor()
            y = self.snake_cuerpo[i-1].ycor()
            self.snake_cuerpo[i].goto(x, y)
        # Mover el segmento mas cercano ala cabeza
        if len(self.snake_cuerpo) > 0:
            self.snake_cuerpo[0].goto(hx, hy)
        if self._direccion == "arriba":
            # y = self.snake.ycor() se pueden quitar
            self.snake.sety(hy + 20)
        elif self._direccion == 'abajo':
            # y = self.snake.ycor() se pueden quitar
            self.snake.sety(hy - 20)
        elif self._direccion == 'izquierda':
            # x = self.snake.xcor() se pueden quitar
            self.snake.setx(hx - 20)
        elif self._direccion == 'derecha':
            # x = self.snake.xcor() se pueden quitar
            self.snake.setx(hx + 20)
    def jugar(self):
        while True:
            self.screen.update()
            self.colision_borde()
            self.colision_comida()
            self.colision_cuerpo()
            time.sleep(self._delay)
            self.move()
        self.screen.mainloop()
    # Colisiones con los bordes de la pantalla
    def colision_borde(self):
        bxcor = (self._ancho // 2) - 10
        bycor = (self._alto // 2) - 10
        if self.snake.xcor() > bxcor or self.snake.xcor() < -bxcor or self.snake.ycor() > bycor or self.snake.ycor() < -bycor:
            self._reset()
    def colision_cuerpo(self):
        for s in self.snake_cuerpo:
            if s.distance(self.snake) < 20:
                self._reset()
            
    def colision_comida(self):
        if self.snake.distance(self.comida) < 20:
        # Mover la comida a un lugar aleatorio.
            bxcor = (self._ancho // 2) - 10
            bycor = (self._alto // 2) - 10
            x = random.randint(-bxcor, bxcor)
            y = random.randint(-bycor, bycor)
            self.comida.goto(x, y)
        # Incrementar el cuerpo de la serpiente 
            self.incrementar_cuerpo()
        # Reducir el delay
            self._delay -= 0.001
        # Aumentar el score
            self._score += 10
            self.texto.write
            self._print_score()
    def incrementar_cuerpo(self):
        segmento = turtle.Turtle()
        segmento.speed(0)
        segmento.shape('square') 
        segmento.color('yellow')
        segmento.penup()
        self.snake_cuerpo.append(segmento)
    def _print_score(self):
        self.texto.clear()
        self.texto.write("Puntos: {} Record: {}".format(self._score, self._hight_score)
        , align='center', font=("courier", 24, "normal"))
    def _reset(self):
        time.sleep(1)
        self.snake.goto(0, 0)
        self._direccion = None

        # Reiniciamos el cuerpo de la serpiente
        for s in self.snake_cuerpo:
            s.ht() # Esto oculta el segmento
        # Limpiar la lista del segmento
        self.snake_cuerpo.clear()
        # Reiniciar el delay
        self._delay = 0.1
        # Reiniciar el score
        if self._score > self._hight_score:
            self._hight_score = self._score
        self._score = 0
        self._print_score()
snake_game = SnakeGame()
snake_game.jugar()
