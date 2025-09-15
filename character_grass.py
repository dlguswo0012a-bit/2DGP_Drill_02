from pico2d import *
import math

from pico2d import close_canvas

open_canvas()
grass = load_image('grass.png')
character = load_image('character.png')
x = 400
y=90

while True:
    while x <780:
       clear_canvas_now()
       grass.draw_now(400, 30)
       character.draw_now(x, y)
       x = x +2
       delay(0.01)
    while y < 560:
       clear_canvas_now()
       grass.draw_now(400, 30)
       character.draw_now(x, y)
       y= y+2
       delay(0.01)
    while x > 20:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = x - 2
        delay(0.01)
    while y > 90:
         clear_canvas_now()
         grass.draw_now(400, 30)
         character.draw_now(x, y)
         y = y - 2
         delay(0.01)
    while x <400:
      clear_canvas_now()
      grass.draw_now(400, 30)
      character.draw_now(x, y)
      x = x +2
      delay(0.01)
    angle = -90
    while angle < 270:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = 400 + 235 * math.cos(math.radians(angle))
        y = 325 + 235 * math.sin(math.radians(angle))
        angle = angle +1
        delay(0.01)
close_canvas()
