import sys
# はじめの一歩
print('Hello World!')

# pythonのversionを表示(installされているかも確認　ターミナルでpython --version)
print(sys.version)

# インデントは大事よ(普通は、スペース4つ。でも、4つじゃなくても大丈夫。ただ、同じブロック内ではスペースの数統一しないとエラーなるよ)
if 5 > 2:
    print('Five is grater than two!')

# 変数
x = 5
y = 'Hello World!'

# 普通は、改行されちゃう。改行してほしくない時はend=''を書こう
print('Hello World!', end='')
print("I will print on the same line.")

"""
複数行に渡ってコメントを書きたいときは、
三重引用符

"""
