import os
import sys
import pygame as pg

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def main():
    pg.display.set_caption("はばたけ！こうかとん")
    screen = pg.display.set_mode((800, 600))
    clock  = pg.time.Clock()
    bg_img = pg.image.load("fig/pg_bg.jpg") #surface生成_練習
    bg2_img = pg.image.load("fig/pg_bg.jpg")
    bg2_img = pg.transform.flip(bg2_img, True, False)
    kk_img = pg.image.load("fig/3.png") #練習3
    kk_img = pg.transform.flip(kk_img, True, False) #反転_練習3
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    xx = 0
    yy = 0
    tmr = 0

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: return

        key_lst = pg.key.get_pressed()  #練習10
        if key_lst[pg.K_UP]:
            yy = -1
        elif key_lst[pg.K_DOWN]:
            yy = 1
        elif key_lst[pg.K_RIGHT]:
            xx = 1
        elif key_lst[pg.K_LEFT]:
            xx = -1
        else:
            xx = -1
            yy = 0
        kk_rct.move_ip((xx, yy))
        x=tmr%3200
        screen.blit(bg_img, [-x, 0]) #surface(背景画像)表示_練習2 tmr変数で背景移動_練習5
        screen.blit(bg2_img, [-x+1600, 0])
        screen.blit(bg_img, [-x+3200, 0])
        screen.blit(kk_img, kk_rct) #練習4
        pg.display.update()
        tmr += 1        
        clock.tick(100) #FPS100に変更_練習6


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()