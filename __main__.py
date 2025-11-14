import matplotlib.pyplot as plt
import figuras

def main():
    figuras.Circulo()
    figuras.Quadrado()

    pontos = figuras.ListaPontos(10000)
    
    plt.text(-0.75, 1.2, f'{pontos.pontosDentro} / {len(pontos.lista)} : {pontos.pontosDentro / len(pontos.lista)} (PI = {pontos.pontosDentro / len(pontos.lista) * 4})', fontsize=12, color='black')

    plt.show()

if __name__ == '__main__':
    main()
