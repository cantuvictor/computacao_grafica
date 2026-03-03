import pygame
import sys
import random

pygame.init()

LARGURA, ALTURA = 800, 600
BLACK = (0, 0, 0)

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Colisão de Objetos")

fonte = pygame.font.SysFont(None, 50)
clock = pygame.time.Clock()


def cor_aleatoria():
    return (
        random.randint(0, 255),
        random.randint(0, 255),
        random.randint(0, 255),
    )


def velocidade_aleatoria():
    while True:
        vx = random.randint(-3, 3)
        vy = random.randint(-3, 3)
        if vx != 0 or vy != 0:
            return vx, vy


class Objeto:
    def __init__(self, texto, posicao):
        self.nome = texto
        self.cor = cor_aleatoria()
        self.texto = fonte.render(self.nome, True, self.cor)
        self.rect = self.texto.get_rect(center=posicao)
        self.vx, self.vy = velocidade_aleatoria()

    def mover(self):
        self.rect.x += self.vx
        self.rect.y += self.vy

    def colidir_borda(self):
        colidiu = False

        if self.rect.right >= LARGURA or self.rect.left <= 0:
            self.vx *= -1
            colidiu = True

        if self.rect.bottom >= ALTURA or self.rect.top <= 0:
            self.vy *= -1
            colidiu = True

        if colidiu:
            self.mudar_cor()

    def mudar_cor(self):
        self.cor = cor_aleatoria()
        self.texto = fonte.render(self.nome, True, self.cor)

    def desenhar(self, tela):
        tela.blit(self.texto, self.rect)


obj1 = Objeto("Victor", (200, 300))
obj2 = Objeto("Rafael", (600, 300))

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    obj1.mover()
    obj2.mover()

    obj1.colidir_borda()
    obj2.colidir_borda()

    if obj1.rect.colliderect(obj2.rect):
        obj1.vx, obj1.vy = velocidade_aleatoria()
        obj2.vx, obj2.vy = velocidade_aleatoria()

        obj1.mudar_cor()
        obj2.mudar_cor()

    tela.fill(BLACK)
    obj1.desenhar(tela)
    obj2.desenhar(tela)

    pygame.display.flip()
    clock.tick(120)

pygame.quit()
sys.exit()