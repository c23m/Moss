import sys
import pygame

class Mc:

    def __init__(self):
        self.mcImg = pygame.image.load('picture/mc.png')
        self.dead = False
        self.win = False
        self.mcx = self.mcy = 1

    def move(self,arrow):
        if arrow == 1:
            self.mcy -=1
            if self.mcy == 0:
                self.dead = True
        elif arrow == 2:
            self.mcy +=1
            if self.mcy == 17:
                self.dead = True
        elif arrow == 3:
            self.mcx -=1
            if self.mcy == 0:
                self.dead = True
        elif arrow == 4:
            self.mcx +=1
            if self.mcy == 25:
                self.dead = True

class Square:

    def __init__(self):
        self.lv1 = pygame.image.load('picture/1.png')
        self.lv2 = pygame.image.load('picture/2.png')
        self.lv3 = pygame.image.load('picture/3.png')
        self.lv4 = pygame.image.load('picture/4.png')
        self.cursor = pygame.image.load('picture/cursor.png')


        self.barrier = pygame.image.load('picture/barrier.png')
        self.never = pygame.image.load('picture/never.png')
        self.normal = pygame.image.load('picture/normal.png')
        self.flag = pygame.image.load('picture/flag.png')

class Level:

    def __init__(self):
        
        file = open('level/level_max.txt')
        self.levelMax = int(file.read())
        file.close()
        file = open('level/level_unlocked.txt')
        self.levelUnlocked = int(file.read())
        file.close()
        self.num = [0]*384
        self.fun = [0]*384
        self.rounds = 0

    def load(self,level):
        
        self.rounds = 0
        file = open(f'level/level_{level}.txt')
        lists = file.readlines()
        file.close()
        Mc.dead = False
        Mc.win = False
        for i in range(16):
            for j in range(24):
                self.fun[i*24+j] = str(lists[i])[j*3]
                self.num[i*24+j] = int(str(lists[i])[j*3+1])
                if '<' == str(lists[i])[j*3+2]:
                    pos = i*24+j
        Mc.mcx,Mc.mcy = xy(pos)
        self.posList = [pos]
        self.numList = [self.num.copy()]
        self.funList = [self.fun.copy()]

    def result(self):
        '''after move'''

        self.numList[self.rounds] = self.num.copy()
        self.funList[self.rounds] = self.fun.copy()
        self.rounds += 1
        pos = xy(Mc.mcx,Mc.mcy)

        if self.num[pos] == 0:
            Mc.dead = True
        elif self.num[pos] != 9:self.num[pos] -= 1
        s = 0
        for i in range(1,6):
            s += self.num.count(i)
        if s == 0:
            if self.fun[pos] == 'p':
                if Mc.dead == False:
                    Mc.win = True

        self.posList.append(pos)
        self.numList.append(self.num)
        self.funList.append(self.fun)
        (Mc.mcx,Mc.mcy) = xy(self.posList[-1])
        self.num = self.numList[-1].copy()
        self.fun = self.funList[-1].copy()

    def undo(self):
        if self.rounds > 0:
            self.rounds -= 1
            del self.posList[-1],self.numList[-1],self.funList[-1]
            (Mc.mcx,Mc.mcy) = xy(self.posList[-1])
            self.num = self.numList[-1]
            self.fun = self.funList[-1]
            Mc.dead = False
        
def xy(a,b=None):
    if b == None:return a%24+1,a//24+1
    return a+b*24-25

def text(string):
    return font.render(string,True,(0,0,0),(255,255,255))

def createMap():
    screen.fill((0,0,0))
    pygame.draw.rect(screen,(255,255,255),(96,64,768,512),0)
    if Mc.dead:
        pygame.draw.rect(screen,(127,127,127),(96,64,768,512),0)
    for i in range(16):
        for j in range(24):
            if not Level.num[xy(j,i)]:
                if (Mc.mcx , Mc.mcy) == (j,i) and Mc.dead == False:
                    screen.blit(Square.never,(96+32*j,64+32*i))
                    
                else:screen.blit(Square.barrier,(96+32*j,64+32*i))
            elif Level.num[xy(j,i)] == 1:screen.blit(Square.normal,(96+32*j,64+32*i))
            
            if Level.fun[xy(j,i)] == 'p':screen.blit(Square.flag,(96+32*j,64+32*i))
            if (Mc.mcx,Mc.mcy) == (j,i):screen.blit(Mc.mcImg,(96+32*j,64+32*i))



def createMain():
    screen.fill((255,255,255))
    pygame.draw.rect(screen,(0,0,0),(195,cy*100+195,70,50),0)

    screen.blit(text('Grass'),(400,100))
    screen.blit(text('开始'),(200,300))
    screen.blit(text('设置'),(200,400))
    screen.blit(text('退出'),(200,500))

def createChoose():
    screen.fill((255,255,255))
    pygame.draw.rect(screen,(0,0,0),(cx*32+64,cy*32+32,32,32),0)

    screen.blit(Square.lv1,(96+32*0,64))
    screen.blit(Square.lv2,(96+32*1,64))
    screen.blit(Square.lv3,(96+32*2,64))
    screen.blit(Square.lv4,(96+32*3,64))
    screen.blit(Square.cursor,(cx*32+64,cy*32+32))

def createSetting():
    screen.fill((255,255,255))
    pygame.draw.rect(screen,(0,0,0),(195,cy*100+195,130,50),0)

    screen.blit(text('已解锁关卡：'+str(Level.levelUnlocked)),(200,150))
    screen.blit(text('重置关卡'),(200,300))
    screen.blit(text('打开教程'),(200,400))
    screen.blit(text('退出设置'),(200,500))

def createHelp():
    screen.fill((255,255,255))

    screen.blit(text('本游戏没有教程'),(200,200))
    screen.blit(text('按esc返回'),(200,300))
def createExit():
    screen.fill((255,255,255))
    pygame.draw.rect(screen,(0,0,0),(195,cy*100+195,70,50),0)

    screen.blit(text('确认退出？'),(400,100))
    screen.blit(text('确认'),(200,300))
    screen.blit(text('取消'),(200,400))

if __name__ == '__main__':
    
    pygame.init()
    size = width , height = 960,640
    screen = pygame.display.set_mode(size)
    pygame.display.set_caption('Grass')
    font = pygame.font.Font('C:/Windows/Fonts/msyhbd.ttc',30)

    cx = cy = 1
    window = 'main'

    Mc = Mc()
    Square = Square()
    Level = Level()
    clock = pygame.time.Clock()
    pygame.display.flip()

    while True:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    #esc
                    cy = 1
                    if window == 'main':
                        window = 'exit'
                    elif window != 'level':
                        window = 'main'
                    elif window == 'level':
                        window = 'choose'

                elif event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    #space
                    if window == 'main':
                        if cy == 1:
                            window = 'choose'
                        elif cy == 2:
                            window = 'setting'
                            cy = 1
                        elif cy == 3:
                            window = 'exit'
                            cy = 1
                    elif window == 'choose':
                        window = 'level'
                        Level.load(cx)
                        
                    elif window == 'setting':
                        if cy == 1:
                            file = open('level/level_unlocked.txt','w')
                            file.write(str(1))
                            file.close()
                            Level.levelUnlocked = 1
                            window = 'main'
                        elif cy == 2:
                            window = 'help'
                            cy = 1
                        elif cy == 3:
                            window ='main'
                            cy = 1

                    elif window == 'exit':
                        if cy == 1:
                            pygame.quit()
                            sys.exit()
                        elif cy == 2:
                            window = 'main'
                            cy = 1

                    
                elif event.key == pygame.K_w:
                    #w
                    if window != 'level':
                        if cy > 1:
                            cy -= 1
                    elif window == 'level' and Mc.dead == False:
                        Mc.move(1)
                        Level.result()

                elif event.key == pygame.K_s:
                    #s
                    if window == 'main' or window == 'setting':
                        if cy < 3:
                            cy += 1

                    elif window == 'exit':
                        if cy < 2:
                            cy += 1
                    elif window == 'level' and Mc.dead == False:
                        Mc.move(2)
                        Level.result()

                elif event.key == pygame.K_a:
                    #a
                    if window == 'choose':
                        if cx > 1:
                            cx -= 1

                    elif window == 'level' and Mc.dead == False:
                        Mc.move(3)
                        Level.result()

                elif event.key == pygame.K_d and Mc.dead == False:
                    #d
                    if window == 'choose':
                        if cx < Level.levelUnlocked:
                            cx += 1

                    elif window == 'level':
                        Mc.move(4)
                        Level.result()

                elif event.key == pygame.K_z:
                    #z
                    if window == 'level':
                        Level.undo()

                elif event.key == pygame.K_r:
                    #r
                    if window == 'level':
                        Level.load(cx)

            if window == 'main':
                createMain()

            elif window == 'choose':
                createChoose()

            elif window == 'level':
                createMap()

                if Mc.win == True:
                    if cx == Level.levelUnlocked and Level.levelMax > Level.levelUnlocked:
                        file = open('level/level_unlocked.txt','w')
                        file.write(str(cx+1))
                        file.close()
                        Level.levelUnlocked += 1
                    window = 'choose'
            elif window == 'setting':
                createSetting()

            elif window == 'help':
                createHelp()

            elif window == 'exit':
                createExit()
        pygame.display.update()

