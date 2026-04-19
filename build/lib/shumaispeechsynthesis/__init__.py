import pykakasi
from playsound import playsound
import pygame
import time
import os

BASE_DIR = os.path.dirname(__file__)
SOUNDS_DIR = os.path.join(BASE_DIR, "sounds")

# 初期化
if not pygame.mixer.get_init():
    pygame.mixer.init()

def speechsynthesis(tex):
    kks = pykakasi.kakasi()
    # 漢字・カタカナをすべてひらがなに変換
    txt = "".join([i['hira'] for i in kks.convert(tex)])
    print(txt)
    for i in range(len(txt)):
        try:
            # パッケージ内のsoundsフォルダを参照するように修正が必要な場合は 
            # f'{txt[i]}.mp3' を os.path.join(SOUNDS_DIR, f'{txt[i]}.mp3') にすると完璧です
            pygame.mixer.Sound(os.path.join(SOUNDS_DIR, f'{txt[i]}.mp3')).play()
            nagasa = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, f'{txt[i]}.mp3')).get_length()
            time.sleep(nagasa*0.5)
        except Exception as e:
            if txt[i] == "-" or txt[i] == "ー":
                try:
                    pygame.mixer.Sound(os.path.join(SOUNDS_DIR, f'{txt[i-1]}.mp3')).play()
                    nagasa = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, f'{txt[i-1]}.mp3')).get_length()
                    time.sleep(nagasa*0.5)
                except Exception as e:
                    time.sleep(0.5)
            else:
                time.sleep(0.5)