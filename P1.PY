import pygame
import random

SCREEN_WIDTH,SCREEN_HEIGHT = 500,400
MOVEMENT_SPEED = 5
FONT_SIZE = 72

pygame.init()
background_image.pygame.transform.scale(pygame.image.load("bg.jpg"),
                                        (SCREEN_WIDTH,SCREEN_HEIGHT))

font = pygame.font.SysFont("times new roman",FONT_SIZE)
class Sprite(pygame.sprite.Sprite):
	def __int__(self,colour,height,width):
		super.__init__()
		self.image = pygame.surface([width,height])
		self.image.fill(
			pygame.colour('dodgerblue'))
		pygame.draw.rect(self.image, colour ,pygame.rect(0,0,width,height))
		self.rect = self.image.get_rect()

	def move(self, x_change,y_change):
		self.rect.x = max(
			min(self.rect.x + x_change,SCREEN_WIDTH - self.rect.width),0)
		self.rect.y = max(
			min(self.rect.y + y_change,SCREEN_HEIGHT - self.rect.height),0)

screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("sprite collison")
all_sprites = pygame.sprite.Group()

Sprite2 = Sprite(pygame.colour('black'),20,30)
Sprite2.rect.x,Sprite1.rect.y = random.randint(
	0, SCREEN_WIDTH - Sprite2.rect.width),random.randint(
		0,SCREEN_HEIGHT - Sprite2.rect.height)
all_sprites.add(Sprite2)
running, won = True ,False
clock = pygame.time.clock()
while running:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False

	if not won:
		keys = pygame.key.get_pressed()
		x_change = (keys[pygame.K_RIGHT]-keys[pygame.K_LEFT])*MOVEMENT_SPEED
		y_change = (keys[pygame.K_UP]-keys[pygame.K_DOWN])*MOVEMENT_SPEED		
		Sprite.move(x_change,y_change)

		if Sprite.rect.colliderect(Sprite2.rect):
			all_sprites.remove(Sprite2)
			won = True

	screen.blit(background_image,(0,0))
	all_sprites.draw(screen)

	if won:
		win_text = font.render("you win",True,pygame.colour('black'))
		screen.blit(win_text,(SCREEN_WIDTH - win_text.get_width()// 2,
		                      SCREEN_HEIGHT - win_text.get_height()//2))
		pygame.display.flip()
		clock.tick(90)
pygame.quit()