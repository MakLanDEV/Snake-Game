import pygame
import random
import asyncio

pygame.mixer.pre_init(44100, -16, 2, 1024)
pygame.init()
pygame.mixer.init()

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
animation_timer = 0

game_running = False
game_over = False
spawn_time = True
select = False
select1 = True
select2 = False
select3 = True
select4 = False
first_lap = True
loaded = False

loading_index = 0
loading_timer = 0
loading_speed = 0.3

positions = {}
placements = ()

font = pygame.font.SysFont('Arial', 75)
font2 = pygame.font.SysFont('Arial', 50)
font3 = pygame.font.SysFont('Arial', 15)
font4 = pygame.font.SysFont('Arial', 30)
font5 = pygame.font.SysFont('Arial', 100)
text = font.render('Snake', True, (0, 255, 0))
text2 = font2.render('Game', True, (255, 255, 0))
text3 = font3.render('Made with LOVE by MakLanDEV', True, (255, 255, 255))
text5 = font4.render('Score:', True, (255, 255, 0))
text7 = font4.render('Time:', True, (255, 255, 0))
text8 = font5.render('GAME OVER', True, (0, 255, 0))
text9 = font4.render('Again', True, (255, 255, 255))
text10 = font4.render('Back to menu', True, (255, 255, 255))

#images

menu_image1 = pygame.image.load('assets/menu_1.png')
menu_image2 = pygame.image.load('assets/menu_2.png')
menu_image1 = pygame.transform.scale(menu_image1, (800, 600))
menu_image2 = pygame.transform.scale(menu_image2, (800, 600))

#animation

loading_frames = []

for i in range(0, 21, 1):
    if i < 10:
      i = f'0{i}'
    image = pygame.image.load(f'assets/loading_animation/frame_{i}_delay-0.07s.jpg').convert_alpha()
    image = pygame.transform.scale(image, (800, 600))
    loading_frames.append(image)

def render_loading(dt):
    global loading_index, loading_timer

    loading_timer += dt

    if loading_timer >= loading_speed:
        loading_index = (loading_index + 1) % len(loading_frames)
        loading_timer -= loading_speed

    screen.blit(loading_frames[loading_index], (0, 0))  

#music

eat_sound = pygame.mixer.Sound('assets/sounds/eat_sound.wav')
selecting_sound = pygame.mixer.Sound('assets/sounds/selecting_sound.wav')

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


  if direction == 'right':
    pygame.draw.circle(screen, (0, 0, 0), (x + 13, y + 6), 2)
    pygame.draw.circle(screen, (0, 0, 0), (x + 13, y + 13), 2)

  elif direction == 'left':
    pygame.draw.circle(screen, (0, 0, 0), (x + 7, y + 6), 2)
    pygame.draw.circle(screen, (0, 0, 0), (x + 7, y + 13), 2)
  
  elif direction == 'up':
    pygame.draw.circle(screen, (0, 0, 0), (x + 6, y + 7), 2)
    pygame.draw.circle(screen, (0, 0, 0), (x + 13, y + 7), 2)
  
  elif direction == 'down':
    pygame.draw.circle(screen, (0, 0, 0), (x + 6, y + 13), 2)
    pygame.draw.circle(screen, (0, 0, 0), (x + 13, y + 13), 2)
    
    
  if placements and x == placements[0] and y == placements[1]:
    lenght += 2
    score += 1
    placements = ()
    spawn_time = True
    eat_sound.play()
    if move_time > 0.1:
      move_time -= 0.005
    
  
  return x, y, moving_timer, positions, num, spawn_time, lenght, score, move_time

def checker(positions, x, y, game_over):
  for cube in positions.values():
    if cube['x'] == x and cube['y'] == y:
      return True

      
  if x < 0 or x > 585 or y < 0 or y > 585:
    return True
  else:
    return False

def spawner(spawn_time, dt, placements, positions, x, y):
  if spawn_time == True:
    for i in range(100):
      new_placement = (
        random.randint(0, 29) * 20 + 5,
        random.randint(0, 29) * 20 + 5
      )

      if all(new_placement != (cube['x'], cube['y']) for cube in positions.values()):
        if new_placement != (x, y):
          placements = new_placement
          spawn_time = False
          break

  return placements, spawn_time

def render_apples(placements):
  pygame.draw.circle(screen, (255, 0, 0), (placements[0] + 10, placements[1] + 10), 10)

def time_counter(dt, minutes, seconds):
  seconds += dt
  if seconds >= 60:
    minutes += 1
    seconds = 0
  return minutes, seconds 

def menu(select, select3, select4, game_running, select1, game_over, first_lap):
  running = True
  if select3 == True:
    screen.blit(menu_image1, (0, 0))
    if select == True:
      if first_lap == True:
        select = False
        game_running = True
        first_lap = False
      else:
        game_over = True
        select1 = True
  elif select4 == True:
    screen.blit(menu_image2, (0, 0))
    if select == True:
      running = False

  return select, game_running, select1, game_over, first_lap, running

def again():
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
  select = False
  select1 = True
  select2 = False
  
  positions = {}
  placements = ()

  return snake_x, snake_y, direction, move_time, lenght, moving_timer, spawn_timer, score, num, minutes, seconds, game_running, game_over, spawn_time, select, select1, select2, positions, placements


#Here ends config and begin game engine

async def main():
    running = True
    

    global snake_x, snake_y, direction, moving_timer, move_time, score, lenght, positions, num, game_running, game_over, spawn_time
    global placements, minutes, seconds, select, select1, select2, select3, select4, first_lap, loaded, animation_timer

    while running:

        dt = clock.tick(60) / 1000
        screen.fill((0, 0, 0))


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and not getattr(event, "repeat", False):
              if (event.key == pygame.K_UP or event.key == pygame.K_w) and (direction != 'down'):
                if game_running == True:
                  direction = 'up'
                if game_over == True:
                  selecting_sound.play()
                  if select1 == False:
                    select1 = True
                    select2 = False
                  elif select2 == False:
                    select2 = True
                    select1 = False
                if game_running == False and game_over == False:
                  selecting_sound.play()
                  if select3 == False:
                    select3 = True
                    select4 = False
                  elif select4 == False:
                    select4 = True
                    select3 = False
                
              elif (event.key == pygame.K_DOWN or event.key == pygame.K_s) and (direction != 'up'):
                if game_running == True:
                  direction = 'down'
                if game_over == True and game_running == False:
                  selecting_sound.play()
                  if select1 == False:
                    select1 = True
                    select2 = False
                  elif select2 == False:
                    select2 = True
                    select1 = False
                if game_running == False and game_over == False:
                  selecting_sound.play()
                  if select3 == False:
                    select3 = True
                    select4 = False
                  elif select4 == False:
                    select4 = True
                    select3 = False    
                    
              elif (event.key == pygame.K_RIGHT or event.key == pygame.K_d) and (direction != 'left'):
                direction = 'right'
              elif (event.key == pygame.K_LEFT or event.key == pygame.K_a) and (direction != 'right'):
                direction = 'left'
              elif event.key == pygame.K_RETURN:
                if game_over == True or game_running == False:
                  select = True
                
            if event.type == pygame.MOUSEBUTTONDOWN:
              mouse_x, mouse_y = event.pos

        if loaded == False:
          animation_timer += dt
          if animation_timer <= 6.3:
            render_loading(dt)
          else:
            loaded = True
              
        if game_running == False and game_over == False and loaded == True:
          select, game_running, select1, game_over, first_lap, running = menu(select, select3, select4, game_running, select1, game_over, first_lap)

        if game_running == True:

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
          

          minutes, seconds = time_counter(dt, minutes, seconds)
          
          placements, spawn_time = spawner(spawn_time, dt, placements, positions, snake_x, snake_y)
          
          snake_x, snake_y, moving_timer, positions, num, spawn_time, lenght, score, move_time = render_snake(
            snake_x, snake_y, direction, moving_timer, move_time, dt, lenght, positions,
            num, placements, spawn_time, score
          )

          game_over = checker(positions, snake_x, snake_y, game_over)

          render_apples(placements)

  
          if game_over == True:
            game_running = False

        if game_over == True:
          
          text11 = font4.render(f'Your final score: {score}', True, (255, 255, 255))
          text12 = font4.render(f'Your time: {m}:{s}', True, (255, 255, 255))

          pygame.draw.rect(screen, (0, 255, 0), (0, 0, 800, 600), 4)
          if select1 == True:
            pygame.draw.rect(screen, (0, 255, 0), (312, 443, 175, 40))
            pygame.draw.rect(screen, (0, 255, 0), (312, 495, 175, 40), 3)
            if select == True:
              select = False
              snake_x, snake_y, direction, move_time, lenght, moving_timer, spawn_timer, score, num, minutes, seconds, game_running, game_over, spawn_time, select, select1, select2, positions, placements = again()
          elif select2 == True:  
            pygame.draw.rect(screen, (0, 255, 0), (312, 495, 175, 40))
            pygame.draw.rect(screen, (0, 255, 0), (312, 443, 175, 40), 3)
            if select == True:
              select = False
              game_over = False
              select, game_running, select1, game_over, first_lap, running = menu(select, select3, select4, game_running, select1, game_over, first_lap)
          
          screen.blit(text8, (190, 250))
          screen.blit(text9, (372, 452))
          screen.blit(text10, (335, 507))
          screen.blit(text11, (310, 20))
          screen.blit(text12, (320, 40))
        if not running:
          break
        pygame.display.flip()

        await asyncio.sleep(1 / 120)
    pygame.quit()
      
if __name__ == "__main__":
    asyncio.run(main())
