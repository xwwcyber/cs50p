def hello():
    name = input("What is your name? ").strip().title()#strip()去掉多余空格,title()首字母大写
    print("hello,",end='')
    print(name)

    #print("hello word",name)

def plus():
   x = int(input("what's x? "))
   y = int(input("what's y? "))
   z = x + y
   print("x + y =",z)

def playback():
    #word = input()
    #words = word.split(',')#split的作用是将字符串分割成列表
    #print(*words,sep='...')#*是解包,把列表变成字符串输出
    text = "hello world python"
    result = text.split()
    print(result)  # 输出：['hello', 'world', 'python']

#plus()
#hello()

def cut():
    p = "hello name cut hhhx".split()
    print(p[-1:])

def loop(): 
    i = 3   
    while i <= 6:
        print("meow")
        i = i + 1

    for i in [0, 1, 2]:
        print("xxx")

    for i in range(6):
        print("6")


def tryp():
    while True:
        try:
            x = int(input("what's x? "))
        except ValueError:
            print("x is not an integer")
        else:
            print(f"x is {x}")
            break

tryp()            
