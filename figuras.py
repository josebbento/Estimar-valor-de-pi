import matplotlib.pyplot as plt
import random

class Circulo:
    def __init__(self, raio = 1, coodMeio = [0,0]):
        self.raio = raio
        self.coodMeio = coodMeio
        self.gerar()
    
    def gerar(self):
        # Create a circle with a centre (0, 0) and a radius of 5
        circle = plt.Circle((self.coodMeio[0], self.coodMeio[1]), self.raio, fill=False)

        # Create a figure and axis
        fig, ax = plt.subplots()

        # Add the circle to the axis
        ax.add_patch(circle)

        # Set axis limits and show the plot
        ax.set_xlim(-10, 10)
        ax.set_ylim(-10, 10)
        plt.axis('equal')  # To ensure the aspect ratio is maintained

class Quadrado:
    def __init__(self, tamanho = 2, coodMeio = [0, 0]):
        tamanho = tamanho / 2
        self.x = [-1 * tamanho + coodMeio[0], -1 * tamanho + coodMeio[0], 1 * tamanho + coodMeio[0], 1 * tamanho + coodMeio[0], -1 * tamanho + coodMeio[0]]
        self.y = [-1 * tamanho + coodMeio[1], 1 * tamanho + coodMeio[1], 1 * tamanho + coodMeio[1], -1 * tamanho + coodMeio[1], -1 * tamanho + coodMeio[1]]
        self.quadrado = plt.plot(self.x, self.y)
        plt.gca().set_aspect('equal', adjustable='box') # Define a proporção igual

class ListaPontos:
    def __init__(self, quantos = 0):
        self.lista = []
        self.pontosDentro = 0
        self.gerarPontos(quantos)

    def gerarPontos(self, quantos = 1, raio = 1):
        for i in range(quantos):
            ponto = Ponto(random.random() * 2 -raio, random.random() * 2 -raio)
            self.lista.append((ponto, (ponto.x**2+ponto.y**2)**.5 <= raio))
        self.pontosDentro = sum(1 for obj in self.lista if obj[1] is True)

class Ponto:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.ponto = plt.plot(self.x, self.y, marker='o', color='green', markersize=1)