word = input()
words = word.split()#split的作用是将字符串分割成列表
print(*words,sep='...')#*是解包,把列表变成字符串输出