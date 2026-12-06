class Frame:
    pass


first = Frame()
second = Frame()

#clas不初始化属性也能直接创建属性
first.name = "0001.jpg"
second.name = "0002.jpg"

print(first.name)
print(second.name)


first = Frame()
second = Frame()

print(vars(first))          # {}

first.name = "0001.jpg"

print(vars(first))          # {'name': '0001.jpg'}
print(vars(second))         # {}
