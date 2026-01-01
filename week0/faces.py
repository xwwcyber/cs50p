word = input()

#word = word.replace(':) ', '😊 ')
#word = word.replace(':( ', '😞 ')
#分开替换则错误

word = word.replace(':)','😊').replace(':(','😞 ')
print(word)