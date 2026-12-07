#0=empry
#12345
#u!=up,d!=down,l!=left,r!=right
#vwxyz=tele
#p=win
#
#
#
#
#
#
#
#
#主界面
import re

def game():
    print('欢迎来到grass\n在主界面输入h获取帮助')
    file = open('level_max.txt')
    lm = int(file.read())
    file.close()

    while True:
        l = open('level_unlocked.txt')
        ln = int(l.read())
        l.close()
        m = input('\n主界面,选择：')
        if re.search('^\d{1,2}$',m):
            n = int(m)
            if n > ln:print('未解锁！\n目前最大为：'+str(ln))
            else:
                while True:
                    if start(n):break
                    if n < ln:
                        if str(input('下一关？')):break
                        else:n += 1
                    else:
                        if ln < lm:
                            l = open('level_unlocked.txt','w')
                            l.write(str(n+1))
                            l.close()
                            ln += 1
                            if str(input('下一关？')):break
                            else:n += 1
                        else:print('等待更新。');break
        elif m == 'h':
            print('''\n帮助:

主界面：
直接回车可退出程序
输入h获取帮助
输入s进入设置获取信息
使用数字选关

句子结尾为？：
直接回车确认，
输入字符取消

关卡内：
使用wasd进行移动
使用z撤销
直接回车退出
每次移动减少一层
目标是使所有数字变成0
并到达终点（p）
9除外，9不会减少层数
同时注意，踩到0会失败''')
        elif m == '':
            if not str(input('确认退出？')):
                print('退出程序')
                break
        elif m == 's':
            print('关卡总数:'+str(lm))
            print('解锁关卡:'+str(ln))
            if not input('重置关卡？'):
                l = open('level_now.txt','w')
                l.write(str(1))
                l.close()
        else:print('无效输入')
def choose(n):
    while True:
        if start(n):break
        if n < ln:
            if str(input('下一关？')):break
            else:n += 1
        else:
            if ln < lm:
                l = open('level_unlocked.txt','w')
                l.write(str(n+1))
                l.close()
                lmax += 1
                if str(input('下一关？')):break
                else:n += 1
            else:print('等待更新。');break
    

def dld(level):
    n = ['']*384
    f = ['']*384
    file = open(f'leveldata/level_{level}.txt')
    ls = file.readlines()
    for i in range(16):
        for j in range(24):
            f[i*24+j] = str(ls[i])[j*3]
            n[i*24+j] = int(str(ls[i])[j*3+1])
            if '<' == str(ls[i])[j*3+2]:
                s = i*24+j
    file.close()
    return s,n,f
def sxy(s):
    return s%24+1,s//24+1
def xys(x,y):
    return x+y*24-25
def printmap(s,n,f):
    for i in range(384):
        if i % 24 == 0 :print()
        if i == s:print(f[i]+str(n[i])+'<',end='')
        else:
            if str(n[i]) == '0':print((f[i]+' '),end=' ')
            else:print(f[i]+str(n[i]),end=' ')

def start(level):
    t = turn = 0
    l1 = dld(level)
    s = l1[0]
    n = l1[1]
    f = l1[2]
    s0 = [l1[0]]
    n0 = [l1[1]]
    f0 = [l1[2]]
    while True:
        if t == 1:
            print('\n\n失败！\n');
            if not input('撤销？'):m = 'z'
            else:return 1
        elif t == 2 :
            printmap(s,n,f)
            print('\n\n成功！\n')
            return 0
        else:printmap(s,n,f);m = input('\n\n请输入:')
        if m == 'q' or not m:
            if not str(input('确认退出？')):return 1
            else:continue
        elif m == 'w':
            if sxy(s)[1] ==1:
                print('\n\n失败！\n')
                return 1
            s -= 24
        elif m == 'a':
            if sxy(s)[0] ==1:
                print('\n\n失败！\n')
                return 1
            s -= 1
        elif m == 's':
            if sxy(s)[1] ==16:
                print('\n\n失败！\n')
                return 1
            s += 24
        elif m == 'd':
            if sxy(s)[0] ==24:
                print('\n\n失败！\n')
                return 1
            s += 1
        elif m == 'z':
            if turn > 0:
                turn -= 1
                del s0[-1],n0[-1],f0[-1]
                s = s0[-1]
                n = n0[-1]
                f = f0[-1]
                t = 0
            continue
        elif m == 'r':
            t = turn = 0
            l1 = dld(level)
            s = l1[0]
            n = l1[1]
            f = l1[2]
            s0 = [l1[0]]
            n0 = [l1[1]]
            f0 = [l1[2]]
            continue
        else:
            print('无效')
            continue
        n0[turn] = n.copy()
        f0[turn] = f.copy()
        turn += 1
        l2 = move(s,n,f)
        t = l2[0]
        s0.append(l2[1])
        n0.append(l2[2])
        f0.append(l2[3])
        s = s0[-1]
        n = n0[-1]
        f = f0[-1]
        print()
        
            
def move(s,n,f):
    if n[s] == 0:return 1,s,n,f
    if n[s] != 9:n[s] -= 1
    if not n.count(1) or n.count(2) or n.count(3) or n.count(4) or n.count(5):
        if f[s] == 'p':return 2,s,n,f
    return 0,s,n,f
    


if __name__ == '__main__':
    game()
