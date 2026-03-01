import pygame
import random
pygame.init()

global CELL_SIZE
CELL_SIZE = 30  
window = pygame.display.set_mode((23 * CELL_SIZE, 23 * CELL_SIZE))  
clock = pygame.time.Clock()

class Robot:
    def __init__(self):
        self.surface=pygame.image.load("robot.png")
        self.robot=pygame.transform.scale(self.surface,(30,30))
        self.width=self.robot.get_width()
        self.height=self.robot.get_height()
        self.x=CELL_SIZE*11
        self.y=CELL_SIZE*11
    

class Grid:
    grid= [  # 0: wall, 1: empty
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,0],
        [0,1,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,1,0],
        [0,1,1,1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,1,1,0],
        [0,0,0,1,0,1,0,1,0,1,0,0,0,1,0,1,0,1,0,1,0,0,0],
        [0,1,1,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,1,1,0],
        [0,1,0,1,0,1,0,1,0,1,0,0,0,1,0,1,0,1,0,1,0,1,0],
        [0,1,1,1,0,1,0,1,1,1,1,1,1,1,1,1,0,1,0,1,1,1,0],
        [0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0],
        [0,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,0],
        [0,1,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,0,0,1,0],
        [0,1,1,1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,1,1,0],
        [0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0],
        [0,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,0],
        [0,0,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0],
        [0,1,1,1,0,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,0],
        [0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0],
        [0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,0],
        [0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0],
        [0,1,1,1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,1,1,0],
        [0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0],
        [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    ]
    
    @staticmethod
    def draw():
        for j in range(len(Grid.grid)):
            y=(30*j)
            
            for i in range(len(Grid.grid[j])):
                x=(i*30)
                
                if Grid.grid[j][i]==0:
                    pygame.draw.rect(window, ((0, 128, 128)), (x, y, 30, 30), width=0,)
                
                else:
                    pygame.draw.rect(window, ((128,0,0) ), (x, y, 30, 30), width=0,)
    
    @staticmethod
    def is_wall(x:int,y:int):
    
        if x<0 or x>=CELL_SIZE*23 or y<0 or y>=CELL_SIZE*23:
            return True

        x_on_grid = x // CELL_SIZE
        y_on_grid = y // CELL_SIZE
        
        if (Grid.grid[y_on_grid][x_on_grid])==0:
            return True
        
        else:
            return False
    
    @staticmethod
    def is_not_wall(x,y):
        cushion=2
        
        if (not(Grid.is_wall(x+cushion,y+cushion)) and 
            not(Grid.is_wall(x+CELL_SIZE-cushion,y+cushion)) and 
            not(Grid.is_wall(x+CELL_SIZE-cushion,y+CELL_SIZE-cushion)) and 
            not(Grid.is_wall(x+cushion,y+CELL_SIZE-cushion))):
            return True
        
        else:
            return False

class Ghoul:
    def __init__(self,x1,y1,x2,y2,deltax=0,deltay=0):
        
        self.surface=pygame.image.load("monster.png")
        self.ghoul=pygame.transform.scale(self.surface,(30,30))
        self.width=self.ghoul.get_width()
        self.height=self.ghoul.get_height()
        
        self.x1=x1
        self.y1=y1
        self.x2=x2
        self.y2=y2
        
        self.x=x1
        self.y=y1
        
        self.deltax=deltax
        self.deltay=deltay

        self.y_done=True
        self.x_done=False
    
    def update(self):

        if self.y_done:
            if self.x+self.deltax>=self.x1 and self.x+self.deltax<=self.x2:
                self.x+=self.deltax
            else:
                self.deltax*=-1
                self.x_done=True
                self.y_done=False
        
        elif self.x_done:
            if self.y+self.deltay<self.y2 and self.y+self.deltay>self.y1:
                self.y+=self.deltay
            else:
                self.deltay*=-1
                self.x_done=False
                self.y_done=True


class List_Of_Ghouls():
    ghouls=[]
    
    @staticmethod
    def add_ghoul(ghoul:Ghoul):
        List_Of_Ghouls.ghouls.append(ghoul)
    
    @staticmethod
    def mass_update():
        for ghoul in List_Of_Ghouls.ghouls:
            ghoul.update()
            window.blit(ghoul.ghoul, (ghoul.x,ghoul.y))
    
    @staticmethod
    def check_collisions(robot:Robot):
        for ghoul in List_Of_Ghouls.ghouls:
            robot_rect = pygame.Rect(robot.x, robot.y, 30, 30)
            ghoul_rect = pygame.Rect(ghoul.x, ghoul.y, 30, 30)
            
            if robot_rect.colliderect(ghoul_rect):
                return True
        return False

class Coin:
    def __init__(self,x,y):
        self.surface=pygame.image.load("coin.png")
        self.coin=pygame.transform.scale(self.surface,(30,30))
        self.x=x
        self.y=y
        self.collected=False

class Coins:
    list_of_coins=[]
    num_collected=0

    @staticmethod
    def add(coin):
        Coins.list_of_coins.append(coin)

    @staticmethod
    def mass_update():
        for coin in Coins.list_of_coins:
            window.blit(coin.coin, (coin.x,coin.y))

    
    @staticmethod
    def coin_collected(robot:Robot):
        for coin in Coins.list_of_coins:
            if not coin.collected:
                robot_rect=pygame.Rect(robot.x, robot.y, 30, 30)
                coin_rect=pygame.Rect(coin.x,coin.y,30,30)
                
                if robot_rect.colliderect(coin_rect):
                    coin.collected=True
                    Coins.num_collected+=1
                    Coins.list_of_coins.remove(coin)

    @staticmethod
    def all_coins_collected():
        if len(Coins.list_of_coins)==0:
            return True
        else:
            return False
        


class Application:
    @staticmethod
    def game_over_display(won:bool):
        font = pygame.font.Font(None, 74)
    
        while True:
            window.fill((0, 0, 0))
            if won:
                text = font.render("CONGRATULATIONS", True, (0, 0, 255))
            else:
                text = font.render("YOU LOST", True, (255, 0, 0))
            
            text_rect = text.get_rect(center=(23 * CELL_SIZE // 2, 23 * CELL_SIZE // 2))
            window.blit(text, text_rect)
            
            pygame.display.flip()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit()
            
            clock.tick(60) 
            

    def execute():
        rob=Robot()
        List_Of_Ghouls.add_ghoul(Ghoul(30,630,630,660,5,0))
        List_Of_Ghouls.add_ghoul(Ghoul(30,30,90,90,3,3))
        List_Of_Ghouls.add_ghoul(Ghoul(CELL_SIZE*19,30,CELL_SIZE*21,90,3,3))
        
        Coins.add(Coin(30,30))
        Coins.add(Coin(CELL_SIZE*21,30))
        Coins.add(Coin(CELL_SIZE*21,CELL_SIZE*21))
        Coins.add(Coin(30,CELL_SIZE*21))


        left,right,up,down=False,False,False,False
        
        while True:
            window.fill((0, 0, 0))
            Grid.draw()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit()
                
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_LEFT:
                        left=True
                    if event.key==pygame.K_RIGHT:
                        right=True
                    if event.key==pygame.K_UP:
                        up=True
                    if event.key==pygame.K_DOWN:
                        down=True
                
                if event.type==pygame.KEYUP:
                    if event.key==pygame.K_LEFT:
                        left=False
                    if event.key==pygame.K_RIGHT:
                        right=False
                    if event.key==pygame.K_UP:
                        up=False
                    if event.key==pygame.K_DOWN:
                        down=False
 
            if left:
                new_x = rob.x - 5
                if Grid.is_not_wall(new_x, rob.y) and rob.x>0 and rob.x<(22 * CELL_SIZE):
                    rob.x = new_x
            
            if right:
                new_x = rob.x + 5
                if Grid.is_not_wall(new_x, rob.y) and rob.x>0 and rob.x<(22 * CELL_SIZE):
                    rob.x = new_x
            
            if up:
                new_y = rob.y - 5
                if Grid.is_not_wall(rob.x, new_y) and rob.y>0 and rob.y<(22 * CELL_SIZE):
                    rob.y = new_y
            
            if down:
                new_y = rob.y + 5
                if Grid.is_not_wall(rob.x, new_y) and rob.y>0 and rob.y<(22 * CELL_SIZE):
                    rob.y = new_y
            
            List_Of_Ghouls.mass_update()
            Coins.mass_update()
            
            if (List_Of_Ghouls.check_collisions(rob)):
                Application.game_over_display(False)
                break 
            Coins.coin_collected(rob)
            
            if Coins.all_coins_collected():
                Application.game_over_display(True)
                break
            
            window.blit(rob.robot, (rob.x, rob.y))
            pygame.display.flip()
            clock.tick(60)

Application.execute()


