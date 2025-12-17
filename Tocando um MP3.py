import pygame
import time # Importar a biblioteca time para usar time.sleep

pygame.init() # Inicializa o Pygame
# Tente inicializar o mixer separadamente para garantir, embora pygame.init()
# geralmente chame o mixer.init()
pygame.mixer.init() 

# 1. Verifique se o arquivo 'expython.mp3' está **no mesmo diretório**
#    do seu script 'Tocando um MP3.py'. Se não estiver, use o caminho
#    completo do arquivo.
pygame.mixer.music.load('expython.mp3')

pygame.mixer.music.play()

# Mantenha o programa rodando enquanto a música estiver tocando
while pygame.mixer.music.get_busy():
    time.sleep(0.5) # Espera 0.5 segundos antes de verificar novamente
    
# O programa só chegará aqui quando a música terminar

# (Opcional) Adicione uma pausa de input se quiser que o usuário encerre
# o programa a qualquer momento:
# input("Pressione Enter para sair...")

pygame.quit() # Encerra o Pygame



