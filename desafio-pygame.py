import pygame
import sys
import random

pygame.init()

LARGURA, ALTURA = 800, 600
BLACK = (0, 0, 0)

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Colisão Suave")

fonte = pygame.font.SysFont(None, 50)
clock = pygame.time.Clock()

def cor_aleatoria():
    return (
        random.randint(100, 255),
        random.randint(100, 255),
        random.randint(100, 255),
    )

class Objeto:
    def __init__(self, texto, posicao):
        self.nome = texto
        self.cor = cor_aleatoria()
        self.texto = fonte.render(self.nome, True, self.cor)
        self.rect = self.texto.get_rect(center=posicao)
        self.vx = random.choice([-4, 4])
        self.vy = random.choice([-4, 4])

    def mover(self):
        self.rect.x += self.vx
        self.rect.y += self.vy

    def colidir_borda(self):
        if self.rect.right >= LARGURA:
            self.rect.right = LARGURA
            self.vx *= -1
            self.mudar_cor()
        elif self.rect.left <= 0:
            self.rect.left = 0
            self.vx *= -1
            self.mudar_cor()

        if self.rect.bottom >= ALTURA:
            self.rect.bottom = ALTURA
            self.vy *= -1
            self.mudar_cor()
        elif self.rect.top <= 0:
            self.rect.top = 0
            self.vy *= -1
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
        # Determina a direção da colisão para evitar que grudem
        dx = obj1.rect.centerx - obj2.rect.centerx
        dy = obj1.rect.centery - obj2.rect.centery

        # Inverte as velocidades baseada na posição relativa
        if abs(dx) > abs(dy):
            obj1.vx *= -1
            obj2.vx *= -1
        else:
            obj1.vy *= -1
            obj2.vy *= -1

        # Move uma vez para descolar sem "pulo" visual
        obj1.mover()
        obj2.mover()
        
        obj1.mudar_cor()
        obj2.mudar_cor()

    tela.fill(BLACK)
    obj1.desenhar(tela)
    obj2.desenhar(tela)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()