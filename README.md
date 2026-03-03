# 🚀 Projeto Colisão de Objetos com Pygame

Este projeto é uma simulação gráfica interativa desenvolvida em **Python**. O objetivo principal é demonstrar conceitos fundamentais de **Programação Orientada a Objetos (POO)**, manipulação de vetores de velocidade e detecção de colisões em um ambiente 2D.

---

### 🎯 Intuito do Projeto
A aplicação cria uma animação onde nomes personalizados se movem pela tela. O projeto serve para estudar:
* **Game Loop:** O ciclo de eventos, atualização de lógica e renderização.
* **Tratamento de Colisões:** Detecção de contato entre retângulos (**AABB collision**) e limites da tela.
* **Dinâmica Aleatória:** Uso de funções randômicas para cores e direções, criando uma experiência sempre diferente.

---

### 🛠️ Bibliotecas Utilizadas
O projeto utiliza três bibliotecas principais:
1. **Pygame:** A biblioteca base para desenvolvimento de jogos. Gerencia a janela, fontes, cores e colisões.
2. **Sys:** Utilizada para manipular o interpretador Python e fechar o processo corretamente.
3. **Random:** Essencial para gerar valores aleatórios de RGB e direções de movimento.

---

### 🕹️ Como Funciona
* **O Movimento:** Cada objeto possui uma velocidade nos eixos $x$ e $y$. A cada quadro (*frame*), a posição é atualizada.
* **Bate e Volta:** Ao tocar as bordas da janela (800x600), o objeto inverte sua direção e troca de cor.
* **Impacto entre Nomes:** Quando os dois nomes colidem, eles "rebatem" um no outro, ganhando novas velocidades e cores aleatórias.

