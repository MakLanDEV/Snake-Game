import pygame
import random
import asyncio

pygame.init()

screen = pygame.display.set_mode((800, 610))
pygame.display.set_caption("Snake")

clock = pygame.time.Clock()

#config

snake_x = 305
snake_y = 305
direction = 'right'
move_time = 0.2
lenght = 2


moving_timer = 0
spawn_timer = 0
score = 0
num = 0
minutes = 0
seconds = 0

game_running = True
game_over = False
spawn_time = True

positions = {}
placements = ()

font = pygame.font.SysFont('Arial', 75)
font2 = pygame.font.SysFont('Arial', 50)
font3 = pygame.font.SysFont('Arial', 15)
font4 = pygame.font.SysFont('Arial', 30)
text = font.render('Snake', True, (0, 255, 0))
text2 = font2.render('Game', True, (255, 255, 0))
text3 = font3.render('Made with LOVE by MakLanDEV', True, (255, 255, 255))
text5 = font4.render('Score:', True, (255, 255, 0))
text7 = font4.render('Time:', True, (255, 255, 0))

#functions

def render_snake(x, y, direction, moving_timer, move_time, dt, lenght, positions, num, placements, spawn_time, score):
  moving_timer += dt
  delete_list = []
  if moving_timer >= move_time:
    for key, val in positions.items():
      val['life'] -= 1
      if val['life'] == 0:
        delete_list.append(key)

    if direction == 'right':
      num += 1
      positions[num] = {
        'x': x,
        'y': y,
        'life': lenght
      }
      x += 20
      moving_timer -= move_time
    elif direction == 'left':
      num += 1
      positions[num] = {
        'x': x,
        'y': y,
        'life': lenght
      }
      x -= 20 
      moving_timer -= move_time
    elif direction == 'up':
      num += 1
      positions[num] = {
        'x': x,
        'y': y,
        'life': lenght
      }
      y -= 20
      moving_timer -= move_time
    elif direction == 'down':
      num += 1
      positions[num] = {
        'x': x,
        'y': y,
        'life': lenght
      }
      y += 20
      moving_timer -= move_time

  for cube in delete_list:
    del positions[cube]

  for cube in positions.values():
    pygame.draw.rect(screen, (0, 255, 0), (cube['x'], cube['y'], 20, 20))

  pygame.draw.rect(screen, (0, 255, 0), (x, y, 20, 20))

  if x == placements[0] and y == placements[1]:
    lenght += 2
    score += 1
    placements = ()
    spawn_time = True
  
  return x, y, moving_timer, positions, num, spawn_time, lenght, score

def checker(positions, x, y, game_over):
  for cube in positions.values():
    if cube['x'] == x and cube['y'] == y:
      return True

      
  if x < 0 or x > 585 or y < 0 or y > 585:
    return True
  else:
    return False

def spawner(spawn_time, dt, placements):
  if spawn_time == True:
    placements = ((random.randint(0, 29) * 20 + 5), (random.randint(0, 29) * 20 + 5))
    spawn_time = False
  
  return placements, spawn_time

def render_apples(placements):
  pygame.draw.circle(screen, (255, 0, 0), (placements[0] + 10, placements[1] + 10), 10)

def time_counter(dt, minutes, seconds):
  seconds += dt
  if seconds >= 60:
    minutes += 1
    seconds = 0
  return minutes, seconds  


#Here ends config and begin game engine

async def main():
    running = True

    global snake_x, snake_y, direction, moving_timer, move_time, score, lenght, positions, num, game_running, game_over, spawn_time
    global placements, minutes, seconds

    while running:

        dt = clock.tick(60) / 1000

      
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
              if (event.key == pygame.K_UP or event.key == pygame.K_w) and (direction != 'down'):
                direction = 'up'
              elif (event.key == pygame.K_DOWN or event.key == pygame.K_s) and (direction != 'up'):
                direction = 'down'
              elif (event.key == pygame.K_RIGHT or event.key == pygame.K_d) and (direction != 'left'):
                direction = 'right'
              elif (event.key == pygame.K_LEFT or event.key == pygame.K_a) and (direction != 'right'):
                direction = 'left'
              
        screen.fill((25, 25, 25))


        
        pygame.draw.rect(screen, (255, 255, 255), (0, 0, 610, 610), 5)
        pygame.draw.rect(screen, (128, 128, 128), (620, 0, 180, 610), 5)
        pygame.draw.line(screen, (120, 120, 120), (620, 93), (800, 93), 2)

        for line in range(5, 610, 20):
          pygame.draw.line(screen, (130, 130, 130), (line, 5), (line, 605), 1)
          pygame.draw.line(screen, (130, 130, 130), (5, line), (605, line), 1)

        if seconds < 10:
          s = f'0{round(seconds)}'
        else:
          s = str(round(seconds))
        if minutes < 10:
          m = f'0{minutes}'
        else:
          m = str(minutes) 

        screen.blit(text, (630, 10))
        screen.blit(text2, (690, 52))
        screen.blit(text3, (628, 590))
        text4 = font4.render(str(score), True, (255, 255, 255))
        text6 = font4.render(f'{m}:{s}', True, (255, 255, 255))
        screen.blit(text4, (700, 100))
        screen.blit(text5, (630, 100))
        screen.blit(text6, (700, 125))
        screen.blit(text7, (630, 125))

        if game_running == True:

          minutes, seconds = time_counter(dt, minutes, seconds)
          
          placements, spawn_time = spawner(spawn_time, dt, placements)
          
          snake_x, snake_y, moving_timer, positions, num, spawn_time, lenght, score = render_snake(
            snake_x, snake_y, direction, moving_timer, move_time, dt, lenght, positions,
            num, placements, spawn_time, score
          )

          game_over = checker(positions, snake_x, snake_y, game_over)

          render_apples(placements)

          

          if game_over == True:
            game_running = False

        
        pygame.display.flip()

        await asyncio.sleep(0)

asyncio.run(main())