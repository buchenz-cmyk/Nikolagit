# dic = {'name':'niko','age':29,'major':'0'}
# print(dic)
# dic['age']=30
# print(dic)
# dic['gender']='male'
# del dic['major']
# print(dic)
# print(len(dic))

# li = [1,2,3,4,5]
# print(len(li))
# st = 'shiyanlou'
# print(len(st))

# dic = {'name':'niko','age':29,'major':'0'}
# for i in dic.keys():
#     print(i)
# for i in dic.values():
#     print(i)
# for i in dic.items():
#     print(i)

# 这个函数用于展示nonlocal的用法
# def outer():
#     a = 5
#     def inner():
#         nonlocal a
#         a =10
#         def inner2():
#             a = 15
#             print('in inner2: ',a)
#         inner2()
#         print('in inner: ',a)
#     inner()
#     print('in outer: ',a)
# outer()

# # then let see how to use map function, there is a list of number
# li = [1,2,3,4,5]
# # we want to get the square of each number, we can use map function
# square = lambda x: x**2
# # we can use map function to apply the square function to each element in the list
# squared_li = map(square,li)
# # lets see how to get the result,the first way is to convert the map object to a list
# print(squared_li)
# squared_li = list(squared_li)
# print(squared_li)
# # the second way is to use a for loop to iterate through the map object
# for i in squared_li:
#     print(i)

# def read_number_from_file(filename):
#     try:
#         with open(filename, 'r') as f:
#             data = f.read().strip()
#         num = int(data)
#         result = 100 / num
#     except FileNotFoundError:
#         print(f"文件 {filename} 不存在")
#     except ValueError:
#         print("文件内容无法转换为整数")
#     except ZeroDivisionError:
#         print("文件内容为0，不能作为除数")
#     except Exception as e:
#         print(f"未知错误：{e}")
#     else:
#         print(f"计算成功：100 / {num} = {result}")
#         return result
#     finally:
#         print("函数执行完毕")
# # 调用函数，假设文件名为 'number.txt'
# read_number_from_file('number.txt')

#在这个文件中，我们将导入mytest.py中的变量和函数，并使用它们
# import mytest
# print(mytest.name)  # 输出: mytest
# mytest.greet()      # 输出: Hello, mytest!

#编写一个简单的递归函数计算斐波那契数列的第n项
# def fibonacci(n):
#     if n <= 1:
#         return 1
#     return fibonacci(n-1) + fibonacci(n-2) 
# #测试函数
# print(fibonacci(5))  # 输出: 8


#我们来研究装饰器的作用
# def test2():
#     print("this is nikola")

# def test1(nikola):
#     print("this is a decorator")
#     print("before calling the function")
#     nikola()

# test1(test2)#我们首先调用test1函数，并将test2函数作为参数传入，这样我们就可以在test1函数中调用test2函数了


# def outer(m):
#     n =10 
#     def inner(o):
#         print("result: ",m+n+o)
#     return inner
# #我们可以看到，outer函数返回了inner函数的引用，这样我们就可以通过调用outer函数来调用inner函数
# ot = outer(5)#这里我们调用outer函数，并传入参数5，这样我们就得到了inner函数的引用ot
# ot(15)#这里我们调用ot函数，并传入参数15，这样我们就调用了inner函数，并且在inner函数中我们可以访问到outer函数中的变量m和n，以及我们传入的参数o，这样我们就得到了结果30



# #接下来我们尝试一下语法糖，看看它是如何简化代码的
# def outer(fn):
#     def inner():
#         print("login user nikola")
#         fn()#这里的fn就是我们传入的函数，也就是login函数
#     return inner
# #我们可以看到，outer函数返回了inner函数的引用，这样我们就可以通过调用outer函数来调用inner函数
# #现在我们来使用语法糖来简化这个过程，我们可以使用@符号来装饰outer函数，这样我们就不需要手动调用outer函数了
# @outer
# def login():
#     print("this is the login function")
# #现在我们只需要调用login函数就可以调用inner函数了
# login()


# #我们再写一个不用语法糖的版本来对比一下
# def outer2(fn):
#     def inner():
#         print("login user nikola")
#         fn()
#     return inner
# def login2():
#     print("this is the login function")
# ot = outer2(login2)#这里我们手动调用outer2函数来装饰login2函数，返回一个新的函数ot，我们需要调用ot函数来调用inner函数
# ot()
# # ***总结一下语法公式***
# # 首先定义一个装饰器函数，接受一个函数作为参数，并返回一个新的函数
# # 使用@符号来装饰一个函数，这样我们就不需要手动调用装饰器函数了，直接调用被装饰的函数就可以了


# #被装饰的函数有参数
# def outer(fn):
#     def inner(name):
#         print(f"{name} is the argument of inner function")
#         print("login user nikola")
#         fn()
#     return inner
# @outer
# def login():
#     print("this is the login function")

# login("nikola")



# #装饰器函数
# def outer (fn):
#     def inner(*args,**kwargs):
#         print("login user nikola")
#         fn(*args,**kwargs)
#     return inner

# #被装饰的函数有多个参数
# def funa(*args,**kwargs):
#     print(f"args: {args}")
#     print(f"kwargs: {kwargs}")
# ot = outer(funa) #这里我们将funa函数作为参数传入outer函数，返回一个新的函数ot，这个函数接受任意数量的位置参数和关键字参数，并在调用funa函数之前打印一条登录信息
# ot(1, 2, 3, name="nikola", age=25)

# #我们也可以使用语法糖来简化这个过程
# @outer
# def funa(*args,**kwargs):
#     print(f"args: {args}")
#     print(f"kwargs: {kwargs}")
# funa(1, 2, 3, name="nikola", age=25)



# #多个装饰器的使用
# def outer1(fn):
#     def inner1():
#         print("this is the first decorator")
#         fn()
#     return inner1

# def outer2(fn):
#     def inner2():
#         print("this is the second decorator")
#         fn()
#     return inner2

# @outer1
# @outer2
# def login():
#     print("this is the login function")
# login()


# #我们可以看到，装饰器的执行顺序是从下往上的，也就是说，outer2装饰器会先执行，然后才是outer1装饰器，这样我们就得到了输出结果：
# def outer1(fn):
#     def inner1():
#         return " hello " +  fn()+ " this is the first decorator "
#     return inner1

# def outer2(fn):
#     def inner2():
#         return "hi " + fn() + " this is the second decorator"
#     return inner2

# @outer1
# @outer2
# def login():
#     return "nikola"
# print(login())



#接下来我们看看类的定义和使用
#类具具有三个主要的组成部分：属性、方法和构造函数
#首先我们简单定义一个类来表示一个人，这个类有三个属性：名字、年龄和性别，还有一个方法来介绍自己
# class Person:
#     index = "human" #这是一个类属性，所有的对象共享这个属性
#     def __init__(self,name,age,gender):#self参数是指向当前对象的引用，在类的方法中必须有这个参数，虽然在调用方法时不需要传入这个参数，但是在定义方法时必须要有这个参数
#         self.name = name
#         self.age = age
#         self.gender = gender
#     def introduce(self):
#         print(f"Hello, my name is {self.name}, I am {self.age} years old and I am a {self.gender}.")
# #我们在最后增加一个析构函数，当对象被销毁时会调用这个函数来释放资源
#     def __del__(self):
#         print(f"{self.name} is being destroyed.")   


# #现在我们来实例化这个类，创建一个对象来表示一个人
# person1 = Person("nikola",24,"male")
# # 我们可以调用这个对象的方法来介绍自己
# person1.introduce()

# #我们也可以访问这个对象的属性来获取信息
# print(person1.name)
# print(person1.age)
# print(person1.gender)
# #我们观察输出结果发现析构函数的在print(person1.gender)这一行之后被调用了，这说明当我们访问对象的属性时，Python会自动调用析构函数来释放资源，这样我们就不需要手动调用析构函数了


#面向对象的三大特征：封装、继承和多态
#封装是指将数据和操作数据的代码封装在一起，形成一个独立的单元，这样我们就可以通过对象来访问和操作数据，而不需要关心内部的实现细节
#继承是指一个类可以继承另一个类的属性和方法，这样我们就可以通过继承来实现代码的复用和扩展
#多态是指不同的对象可以调用同一个方法，但是会有不同的表现，这样我们就可以通过多态来实现代码的灵活性和可扩展性

#接下来我们看看封装
#在一个正常类中，我们可以通过访问对象的属性来获取信息，但是有时候我们不希望外部直接访问对象的属性，而是希望通过方法来访问，这样我们就可以在方法中添加一些逻辑来控制访问权限，这就是封装的概念

# class Person:
#     name = "nikola" #类属性
#     __age = 24 #私有属性，外部无法直接访问
#     def introduce(self):
#         Person.__age = 18 #在实例方法中修改私有属性的值 
#         print(f"Hello, my name is {self.name} and I am {self.__age} years old.")
# pe = Person()
# print(pe.name) #输出: nikola
# # print(pe.__age) #输出: AttributeError: 'Person' object has no attribute '__age'
# print(pe._Person__age) #输出: 24，这里我们通过_name mangling的方式来访问私有属性，但是不建议这样做,因为这样会破坏封装的原则，建议通过方法来访问私有属性
# #我们还可以修改私有属性的值
# pe._Person__age = 25
# print(pe._Person__age) #输出: 25 
# pe.introduce()#在实例方法中也可访问私有属性 

# #私有属性/方法是通过在属性/方法名前加上双下划线来实现的，比如__age;
# #隐藏属性/方法是通过在属性/方法名前加上单下划线来实现的，比如_age：
# class Person:
#     name = "nikola" 
#     _age = 24 #隐藏属性，外部可以访问但是不建议访问
#     __gender = "male" #私有属性，外部无法直接访问
#     def __greating(self):
#         print(f"Hello, my name is {self.name} and I am {self._age} years old and I am a {self.__gender}.")
#     def greating(self):
#         self.__greating() #在实例方法中调用私有方法
# pe = Person()
# print(pe._age)
# print(pe._Person__gender)
# pe._Person__greating()
# pe.greating()


#接下来我们看看继承
#子类可以继承父类的属性和方法，这样我们就可以通过继承来实现代码的复用和扩展

# class father: #父类
#     def eat(self):
#         print(f"{self.__class__.__name__} is doing eating")
#     def sleep(self):
#         print(f"{self.__class__.__name__} is doing sleeping")

# class son(father): #子类继承父类
#     def play(self):
#         print(f"{self.__class__.__name__} is doing playing")

# class daughter(father): #子类继承父类
#     pass

# class grandson(son): #孙子类继承父类和子类
#     pass

# dad = father()
# dad.eat()
# dad.sleep()

# son = son()
# son.eat()
# son.sleep()
# son.play()  

# daughter = daughter()
# daughter.eat()
# daughter.sleep()

# grandson = grandson()
# grandson.eat()    
# grandson.sleep()


#方法的重写
# class Person:
#     def eat(self):
#         print('Person is eating')
# class son(Person):
#     def eat(self):
#         Person.eat(self) #这里直接调用父类的方法，传入self参数
#         # super().eat() #这里使用super().方法名()来调用父类的方法
#         # super(son,self).eat() #这里使用super(子类名,self).方法名()来调用父类的方法，这种方式在多重继承中比较常用，可以指定调用哪个父类的方法
#         print('son is eating')
# class grandson(son):
#     def eat(self):
#         #这里我们调用Person的方法
#         # Person.eat(self) #这里直接调用父类的方法，传入self参数
#         super().eat() #这里使用super().方法名()来调用父类的方法，这里会调用son类的eat方法，因为son类是grandson类的直接父类
#         # super(son,self).eat() #这里使用super(子类名,self).方法名()来调用父类的方法，这里会调用Person类的eat方法，因为Person类是son类的直接父类
#         print('grandson is eating')
# # man = son()
# # man.eat()
# grandson = grandson()
# grandson.eat()


#object是所有类的父类，所有的类都继承自object类，所以我们可以通过dir(object)来查看object类的属性和方法
# print(dir(object))

# #多重继承
# class A:
#     def method(self):
#         print("this is method a")

# class B:
#     def method(self):
#         print("this is method b")

# class C(B,A):#当有父类有同名方法时，Python会按照从左到右的顺序来查找方法，也就是说，先查找B类的方法，如果B类中没有这个方法，再查找A类的方法，这就是方法解析顺序（MRO）的概念
#     def method_c(self):
#         print("this is method c")                                                                   
# c = C()
# c.method()
# c.method_c()


# #多态
# class Animal(object):
#     def eat(self):
#         print("Animal is eating")

# class dog(Animal):
#     def eat(self):
#         print("dog is eating")

# class cat(Animal):
#     def eat(self):
#         print("cat is eating")

# def feed(animal):
#     animal.eat() #这里我们调用了animal对象的eat方法，这个方法会根据传入的对象的类型来调用不同的eat方法，这就是多态的概念
# feed(Animal())
# feed(dog()) 
# feed(cat())


# #静态方法
# class Person:
#     @staticmethod
#     def greet(name):
#         print(f"Hello, {name}! This is a static method.")
# Person.greet("nikola")
# pe = Person()
# pe.greet("nikola")
#使用静态方法，我们不需要创建对象就可以调用这个方法，可以直接通过类名来调用这个方法，这样我们就不需要创建对象了，这样可以节省内存空间，提高代码的效率。

    
# #类方法
# class Person(object):
#     name = "nikola"
#     @classmethod
#     def greet(cls):
#         print(f"Hello, {cls.name}! This is a class method.")
# Person.greet()
# pe = Person()   
# pe.greet()
#使用类方法，我们可以通过类名来调用这个方法，也可以通过对象来调用这个方法。

#实例方法/静态方法/类方法的区别
#**实例方法需要通过对象来调用，静态方法和类方法都可以通过类名来调用，实例方法的第一个参数是self，静态方法没有默认参数，类方法的第一个参数是cls**


#接下来我们看看__init_方法和__new__方法的区别
# __init__方法是一个实例方法，在对象创建之后被调用，用于初始化对象
# __new__方法是一个静态方法，在对象创建之前被调用，用于创建对象，返回一个对象的实例
# class Person:
#     def __new__(cls,*args,**kwargs):
#         print("this is the __new__ method")
#         obj = super().__new__(cls) #这里我们调用了父类的__new__方法来创建对象，并返回这个对象的实例，这样我们就可以在__init__方法中对这个对象进行初始化了
#         print("the return value:",obj)
#         return obj #这里我们调用了父类的__new__方法来创建对象，并返回这个对象的实例，这样我们就可以在__init__方法中对这个对象进行初始化了
#     def __init__(self):
#         self.name = 'nikola'
#         print('name is:',self.name)

# pe = Person()
# print(pe)

# class Person1:
#     def __new__(cls,*args,**kwargs):
#         print("this is the __new__ method")
#         obj1 = super().__new__(cls) #这里我们调用了父类的__new__方法来创建对象，并返回这个对象的实例，这样我们就可以在__init__方法中对这个对象进行初始化了
#         print("the return value:",obj1)
#         return obj1 #这里我们调用了父类的__new__方法来创建对象，并返回这个对象的实例，这样我们就可以在__init__方法中对这个对象进行初始化了
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#         print('name is:',self.name)
#         print('age is:',self.age)
# pe1 = Person1("nikola",24)
# print(pe1)
# pe1 = Person1("Illya",20)
# print(pe1)
#new创建对象，init初始化对象；new返回对象引用，init定义实例属性；new是类级别方法，init是实例级别方法。



# #单例模式
# class singleton():
#     obj = None #这是一个类属性，用于保存单例对象的引用
#     def __new__(cls,*args,**kwargs):
#         if cls.obj is None: #如果单例对象不存在，就创建一个新的对象，并将这个对象的引用保存在类属性obj中
#             cls.obj = super().__new__(cls) #这里我们调用了父类的__new__方法来创建对象，并返回这个对象的实例，这样我们就可以在__init__方法中对这个对象进行初始化了
#         return cls.obj #如果单例对象已经存在，就直接返回这个对象的引用，这样我们就保证了整个程序中只有一个单例对象存在
# s1 = singleton()
# s2 = singleton()
# print(s1) 
# print(s2) 
# print(s1 is s2) #输出: True，这说明s1和s2是同一个对象的引用，这就是单例模式的特点，保证了整个程序中只有一个单例对象存在。
# # 通过引入模块来实现单例模式
# from test1 import te as te01
# print(te01,id(te01))
# from test1 import te as te02
# print(te02,id(te02))
# print(te01 is te02)



# # 一些魔法方法
# class Person:
#     '''这是一个Person类，用于表示一个人''' #多行注释，这个类的 docstring（文档字符串），用于说明该类的用途。
#     pass
# print(Person.__doc__)#通过访问类的 __doc__ 属性，打印出该类的文档字符串。

# import test1
# te = test1.test()
# print(te) 
# te.test()
# print(te.__class__)
# print(te.__module__)
# print(te.__dict__)

# class C:
#     def __str__(self):
#         return "this is the __str__ method"
# c = C()
# print(c)
# print(c.__dict__)

# class D:
#     def __call__(self):
#         print("this is the __call__ method")
# d = D()
# d()
# d.__call__()
# print(callable(d)) #输出: True，这说明d对象是可调用的，因为我们在D类中定义了__call__方法，这个方法使得d对象成为一个可调用对象，我们可以像调用函数一样调用d对象，这就是__call__方法的作用。
# print((d.__call__))
# print(d)


# f = open('C:\\Users\\Nikola\\Desktop\\python prac\\huawei.txt')
# print(f.name) #输出: huawei.txt，这说明f对象是一个文件对象，我们可以通过f.name来获取这个文件的名字，这就是__name__属性的作用。
# print(f.mode) #输出: r，这说明f对象是以只读模式打开的文件对象，我们可以通过f.mode来获取这个文件的打开模式，这就是__mode__属性的作用。
# f.close()
# print(f.closed) #输出: True，这说明f对象已经被关闭了，我们可以通过f.closed来判断这个文件对象是否已经被关闭了，这就是__closed__属性的作用。



# f = open('C:\\Users\\Nikola\\Desktop\\python prac\\huawei.txt')
# while True:
#     line = f.readline()
#     if not line:
#         break
#     print(line.strip())#这里我们使用了strip()方法来去掉每行末尾的换行符，这样输出的结果就不会有多余的空行了。
# f.close()



#文件的读写
#只读模式
# f = open('C:\\Users\\Nikola\\Desktop\\python prac\\huawei.txt','r')
# content = f.read()
# print(content)
# f.close()

# #写入模式
# f = open('C:\\Users\\Nikola\\Desktop\\python prac\\text1.txt','w')
# f.write('this is a test file for writing')
# #print(f.read()) #写入模式无法读取文件内容，会导致报错。
# f.close()

# #读写模式
# f = open('C:\\Users\\Nikola\\Desktop\\python prac\\text1.txt','r+')
# content = f.read()
# print(content)
# f.write('\nthis is a test file for reading and writing')
# f.close()
# #r+模式会在文件的末尾追加内容，所以在使用r+模式时，我们需要先读取文件的内容，然后再写入新的内容，这样我们就可以在文件的末尾追加内容了。

# #w+模式会在文件的开头写入内容，所以在使用w+模式时，我们需要先写入新的内容，然后再读取文件的内容，这样我们就可以在文件的开头写入内容了。
# f = open('C:\\Users\\Nikola\\Desktop\\python prac\\text1.txt','w+')
# f.write('this is a test file W+')
# f.seek(0) #这里我们使用了seek()方法来将文件指针移动到文件的开头，这样我们就可以从文件的开头开始读取文件的内容了。
# content = f.read()
# print(content)
# f.close()

# # 追加模式
# f = open('C:\\Users\\Nikola\\Desktop\\python prac\\text1.txt','a')
# f.write('\nthis is a test file for appending')
# # print(f.read()) #这里我们使用了read()方法来读取文件的内容，但是由于我们打开文件的模式是追加模式，所以我们无法读取文件的内容了，这就是追加模式的特点，无法读取文件的内容，只能在文件的末尾追加内容。
# f.close()



# #文件定位操作
# f = open('C:\\Users\\Nikola\\Desktop\\python prac\\text1.txt','w+')
# f.write('this is a test file for seeking!')
# pos = f.tell()
# print("当前指针所在位置：", pos)
# f.seek(0,0)
# print("当前指针所在位置：", f.tell())
# print(f.read())
# f.close()



# with open('C:\\Users\\Nikola\\Desktop\\python prac\\text1.txt','w',encoding='utf-8') as f:
#     f.write('哈哈哈哈')
# print(f.closed) #输出: True，这说明f对象已经被关闭了，我们可以通过f.closed来判断这个文件对象是否已经被关闭了，这就是__closed__属性的作用。



# #接下来我们尝试读取一张图片
# with open("C:\\Users\\Nikola\\Desktop\\新建文件夹 (2)\\Camelia.png","rb") as f:
#     img = f.read()
# print(type(img)) #输出: <class 'bytes'>，这说明img对象是一个字节对象，我们可以通过type()函数来查看这个对象的类型，这就是__class__属性的作用。
# #然后我们尝试将这个图片写入到另一个文件中
# with open("C:\\Users\\Nikola\\Desktop\\python prac\\Camelia_copy.png","wb") as k:
#     k.write(img)


#接下来我们看看可迭代对象和迭代器

#支持迭代的：list，dict，str，set，tuple
#迭代器对象是指可以使用next()函数来获取下一个元素的对象，这些对象都实现了__next__()方法，可以返回下一个元素，如果没有元素了，就会抛出StopIteration异常。
# for i in 1234:
#     print(i) 
#int类型是不可迭代对象，所以我们无法使用for循环来遍历一个整数，这就是为什么会抛出TypeError异常的原因。

#为了让一个对象成为可迭代对象，我们需要在这个对象的类中实现__iter__()方法，这个方法需要返回一个迭代器对象，这样我们就可以使用for循环来遍历这个对象了。
# from collections.abc import Iterable, Iterator
# st = "shiyanlou"
# print(isinstance(st, Iterable)) #输出: True，这说明st对象是一个可迭代对象
# print(isinstance(st, Iterator)) #输出: False，这说明st对象不是一个迭代器对象，因为字符串类型没有实现__next__()方法，所以它不是一个迭代器对象。
# st1 = iter(st) 
# print(isinstance(st1, Iterator)) #输出: True，这说明st1对象是一个迭代器对象，因为我们通过iter()函数将st对象转换成了一个迭代器对象。
# print(dir(st)) #输出: ['__iter__', '__len__', '__getitem__', ...]，这说明st对象实现了__iter__()方法，这就是可迭代对象的特点。
# print(dir(st1)) #输出: ['__iter__', '__next__', '__length_hint__']，这说明st1对象实现了__iter__()方法和__next__()方法，这就是迭代器对象的特点。

# li = [1,2,3,4,5]
# for i in li:
#     print(i)
# li2 = li.__iter__() 
# print(li2)
# print(next(li2))
# print(next(li2))
# print(next(li2))
# print(next(li2))
# print(next(li2))

# #这是一个自定义的迭代器类，它实现了__iter__()方法和__next__()方法，这样我们就可以使用for循环来遍历这个迭代器对象了。
# class myIterator:
#     def __init__(self):
#         self.num = 0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.num == 10:
#             raise StopIteration("迭代器已经没有元素了")
#         self.num += 1
#         return self.num
# my_iter = myIterator()

# while True:
#     try:
#         print(next(my_iter))
#     except StopIteration as e:
#         print(e)
#         break



#接下来我们看看生成器
#生成器是一种特殊的迭代器，它可以动态地生成数据，而不是一次性地将所有数据都生成出来，这样可以节省内存空间，提高代码的效率。
#生成器函数是指在函数中使用了yield关键字的函数，这个函数在调用时会返回一个生成器对象，这个对象是一个迭代器对象，
# 我们可以使用next()函数来获取下一个元素，当没有元素了，就会抛出StopIteration异常。
# li = [i*5 for i in range(5)]
# li2 = (i*5 for i in range(5)) 
# print(li) 
# print(li2)

# def generator():
#     for i in range(10):
#         yield i #这里我们使用了yield关键字来生成数据，这样我们就可以在需要的时候动态地生成数据了，这就是生成器的特点。
# gen = generator() 
# print(next(gen))
# print(next(gen))

# def gen(k):
#     li =[]
#     a = 0
#     while a < k:
#         li.append(a)
#         yield a #这里我们使用了yield关键字来生成数据，这样我们就可以在需要的时候动态地生成数据了，这就是生成器的特点。
#         a += 1
#     print(li)
# print(gen(5))
# for i in gen(5):
#     print(i)



# # 线程
# import time

# def sing():
#     print("我在唱歌~")
#     time.sleep(2)
#     print("唱完了~")

# def dance():
#     print("我在跳舞~")
#     time.sleep(3)
#     print("跳完了~")

# # 假如我们将两个函数先后执行，那么大约耗时5秒
# start = time.time()
# sing()
# dance()
# end = time.time()
# print("总耗时:", end - start)

# # 我们可以使用线程来同时执行这两个函数，这样就可以节省时间了
# import threading

# # 程序有的默认是主线程，自己创建的子线程
# if __name__ == "__main__":
#     start = time.time()
#     t1 = threading.Thread(target=sing) #这里我们创建了一个线程对象t1，并将sing函数作为参数传入，这样我们就可以在t1线程中执行sing函数了。
#     t2 = threading.Thread(target=dance) 
#     t1.start() 
#     t2.start() 
#     t1.join() #这里我们调用了t1线程对象的join()方法，这个方法会阻塞主线程，直到t1线程执行完毕，这样我们就可以保证t1线程执行完毕后再执行t2线程了。
#     t2.join() 
#     end = time.time()
#     print("总耗时:", end - start)




# import time
# import threading

# # 带参数的任务函数
# def sing(song_name):
#     print(f"我在唱歌~{song_name}")
#     time.sleep(2)
#     print("唱完了~")

# def dance(dance_name, duration):
#     print(f"我在跳舞~{dance_name},要跳{duration}秒")
#     time.sleep(duration)
#     print("跳完了~")

# if __name__ == "__main__":
#     start = time.time()
#     t1 = threading.Thread(target=sing, args=("小苹果",)) #这里我们创建了一个线程对象t1，并将sing函数作为参数传入，这样我们就可以在t1线程中执行sing函数了。
#     t2 = threading.Thread(target=dance, kwargs={"dance_name": "街舞", "duration": 3})
#     t1.start()
#     t2.start()
#     t1.join()
#     t2.join()
#     end = time.time()
#     print("总耗时:", end - start)



# # 多线程顺序随机
# import time
# import threading

# def print_num(num):
#     time.sleep(1)
#     print(f"线程{num}打印数字{num}")
    
# if __name__ == "__main__":

#     for i in range(1,4):
#         t = threading.Thread(target=print_num, args=(i,))
#         t.start()
# # 每个线程都会打印一个数字，顺序可能会不一样，因为线程的调度是由操作系统来决定的，所以我们无法预测线程的执行顺序，这就是多线程的特点，线程的执行顺序是不确定的。

# if __name__ == "__main__":
#     threads = [] #这里我们创建了一个空列表来保存线程对象的引用，这样我们就可以在后面调用join()方法来等待线程执行完毕了。
#     for i in range(1,4): 
#         t = threading.Thread(target=print_num, args=(i,))
#         threads.append(t) #这里我们将线程对象t添加到列表threads中，这样我们就可以在后面调用join()方法来等待线程执行完毕了。
#         t.start()
#     for t in threads: #这里我们使用了一个for循环来遍历列表threads中的线程对象，并调用每个线程对象的join()方法来等待线程执行完毕了。
#         t.join()



# # 接下来我们定义一个全局共享的变量，并在多个线程中访问和修改这个变量，这样我们就可以看到线程之间的竞争条件了。
# import time
# import threading

# count = 0
# #任务1：加法计算
# def add_count():
#     global count #声明全局变量
#     print(f"线程1：当前count={count}")
#     time.sleep(1) #模拟耗时操作
#     count += 1 #修改全局变量
#     print(f"线程1：修改后的count={count}")

# #任务2：减法计算
# def sub_count():
#     global count #声明全局变量
#     print(f"线程2：当前count={count}")
#     time.sleep(1) #模拟耗时操作
#     count -= 1 #修改全局变量
#     print(f"线程2：修改后的count={count}")

# if __name__ == "__main__":
#     #创建子线程
#     t1 = threading.Thread(target = add_count)
#     t2 = threading.Thread(target = sub_count)

#     #启动子线程
#     t1.start()
#     t2.start()
# # 我们发现线程间执行的顺序是不确定的，有时候线程1先执行，有时候线程2先执行，这就是多线程的特点，线程的执行顺序是不确定的



#资源竞争
# import threading
# import time
# #全局变量
# count = 0

# def add_count():
#     global count
#     for _ in range(1000000):
#         count += 1   #读取count ➡ 修改count ➡ 写入count。
#     print(f"线程1：最终count={count}")
# if __name__ == "__main__":
#     t1 = threading.Thread(target=add_count)
#     t2 = threading.Thread(target=add_count)

# t1和t2线程同时执行这个操作时，可能会出现竞争条件，导致最终的count值不正确，这就是资源竞争的现象。
    # t1.start()
    # t2.start()

#线程同步,使用join和线程锁
# t1.start()
# t1.join() #等待t1线程执行完毕
# t2.start()
# t2.join() #等待t2线程执行完毕

# 创建互斥锁
# lock = threading.Lock()

# def add_count():
#     global count
#     #获取锁
#     lock.acquire(timeout=5)
#     try:
#         for _ in range(1000000):
#             count += 1
#     #释放锁
#     finally:
#         lock.release()
#     print(f"线程：最终count={count}")

# if __name__ == "__main__":
#     t1 = threading.Thread(target=add_count)
#     t2 = threading.Thread(target=add_count)

#     t1.start()
#     t2.start()



##进程
# import multiprocessing
# import time
# from multiprocessing import Process, Queue, Pool
# import os
# #创建任务函数
# def sing():
#     print("我在唱歌~")
#     time.sleep(2)
#     print("唱完了~")

# def dance():
#     print("我在跳舞~")
#     time.sleep(2)
#     print("跳完了~")

# if __name__ == "__main__":
#     p1 =  multiprocessing.Process(target=sing)
#     p2 =  multiprocessing.Process(target=dance)
#     p1.start()
#     p2.start()

# #带参数的任务函数
# def sing(name,age):
#     print(f"{age}岁的{name}在唱歌~")
#     time.sleep(2)
#     #查看进程id 
#     print(f"唱歌的进程id是：{os.getpid()}，父进程id是：{os.getppid()}")
#     print("唱完了~")

# def dance(name,age):
#     print(f"{age}岁的{name}在跳舞~")
#     time.sleep(2)
#     #查看进程id
#     print(f"跳舞的进程id是：{os.getpid()}，父进程id是：{os.getppid()}")
#     print("跳完了~")

# if __name__ == "__main__":
#     p1 = Process(target = sing, name = "唱歌进程", args = ("nikola",24))
#     p2 = Process(target = dance, name = "跳舞进程", kwargs = {"name":"nikola","age":24})
#     p1.start()
#     p1.join() 
#     p2.start() 
#     p2.join()

# #查看进程状态
#     print(f"主进程id是：{os.getpid()}")
#     print(f"p1进程id是：{p1.pid}，p2进程id是：{p2.pid}")
#     print(f"p1进程是否存活：{p1.is_alive()}，p2进程是否存活：{p2.is_alive()}")

# #全局变量
# count = 0
# #任务函数
# def add_count():
#     global count #声明使用全局变量
#     count += 100
#     print(f"子进程执行后：count={count}") #每个进程中的count是独立副本

# if __name__ == "__main__":
#     print(f"主进程执行前：count={count}")
#     #创建两个子进程
#     p1 = Process(target=add_count)
#     p2 = Process(target=add_count)
#     #启动子进程
#     p1.start()
#     p2.start()
#     p1.join()
#     p2.join()
#     print(f"主进程执行后：count={count}")

# #创建队列
# q = Queue(maxsize=3)
# #入队
# q.put("apple")
# q.put(100)
# q.put([1,2,3])

# #判断队列是否已满
# print("队伍是否已满：", q.full())

# #查看队列数据量
# print("队列数据量：", q.qsize())

# #取出队列数据
# print("取出队列数据：", q.get())
# print("取出队列数据：", q.get())
# print("取出队列数据：", q.get())

# #判断队列是否为空
# print("队列是否为空：", q.empty())


# import multiprocessing
# import time
# from multiprocessing import Process, Queue, Pool
# import os
# #生产进程
# def producer(q):
#     for i in range(1,6):
#         data = f"数据{i}"
#         q.put(data)
#         print(f"生产进程：存入了{data}，队列大小为{q.qsize()}")
#         time.sleep(0.5)
    
# #消费进程
# def consumer(q):
#     while True:
#         #判断队列是否为空
#         if q.empty():
#             break
#         #取出队列数据
#         data = q.get()
#         print(f"消费进程：取出了{data}，队列大小为{q.qsize()}")
#         time.sleep(1)

# if __name__ == "__main__":
#     #创建队列
#     q = Queue()
#     #创建子进程
#     p1 = Process(target=producer, args=(q,))
#     p2 = Process(target=consumer, args=(q,))

#     #启动子进程
#     p1.start()
#     p1.join() 
#     p2.start()
#     p2.join()



#创建线程池
#需求：用进程池处理7个计算任务，每个任务耗时约2秒，进程池大小设为3（模拟3核cpu）
#任务函数
# import multiprocessing
# import time
# from multiprocessing import Pool

# def calculate(num):
#     print(f"处理任务：{num}➡{num *3}")
#     time.sleep(4)
#     return num * 3

# if __name__ == "__main__":
#     print(multiprocessing.cpu_count()) 
#     #创建进程池
#     p = Pool(processes=7)

#     result = []
#     for i in range(1,8):
#         res = p.apply_async(calculate,args=(i,))
#         result.append(res)
    
#     p.close() #关闭进程池，表示不再接受新的任务
#     p.join() #等待所有子进程执行完毕
#     #获取结果
#     for res in result:
#         print("结果：", res.get())



# import time
# from greenlet import greenlet


# def sing():
#     while True:
#         print("我在唱歌~")
#         yield    #保存当前的状态，等待下一次调用时从这里继续执行
#         time.sleep(1)

# def dance():
#     while True:
#         print("我在跳舞~")
#         yield    #保存当前的状态，等待下一次调用时从这里继续执行
#         time.sleep(1)

# if __name__ == "__main__":
#     #创建生成器对象（即为协程对象）
#     g1 = sing()
#     g2 = dance()

#     #交替执行两个生成器对象
#     for _ in range(5):
#         next(g1) #执行g1生成器对象的下一步
#         next(g2) #执行g2生成器对象的下一步



# def eat_fruit():
#     print("我在吃水果~")
#     time.sleep(1)
#     g2.switch() #切换到g2协程对象执行
#     print("吃完了~")
#     g2.switch() #切换到g2协程对象执行

# def drink_water():
#     print("我在喝水~")
#     time.sleep(1)
#     g1.switch() #切换到g1协程对象执行
#     print("喝完了~")

# if __name__ == "__main__":
#     g1 = greenlet(eat_fruit)
#     g2 = greenlet(drink_water)
#     g1.switch() #切换到g1协程对象执行



# import gevent 

# def download_img(img_name):
#     print(f"正在下载{img_name}...")
#     gevent.sleep(2) #模拟下载耗时
#     print(f"{img_name}下载完成！")

# def process_data(data_name):
#     print(f"正在处理{data_name}...")
#     gevent.sleep(3) #模拟处理耗时
#     print(f"{data_name}处理完成！")

# if __name__ == "__main__":
#     #创建协程对象
#     g1 = gevent.spawn(download_img, "图片1.jpg")
#     g2 = gevent.spawn(process_data, "数据1.csv")

#     #等待协程执行完毕
#     gevent.joinall([g1, g2])
#     print("所有任务完成！")



#正则表达式
# import re
#匹配一个电话号码，格式为xxx-xxxxxxx，其中x是数字，前面3位是区号，后面7位是电话号码
# res = re.match(r'\d{3}-\d{3,8}$', '010-12345') 

# res = re.match("nikola",'nikola like python')

# res = re.match('[a-z].','showmaker')


#\d匹配一个数字字符，等价于[0-9]
#\D匹配一个非数字字符，等价于[^0-9]
# res = re.match(r'.\d\d\d\d','k129982')
# res = re.match(r'.\D\d','?,321')

#\s匹配一个空白字符，等价于[ \t\n\r\f\v]
#\S匹配一个非空白字符，等价于[^ \t\n\r\f\v]
# res = re.match(r'.\s.','2 showmaker')
# res = re.match(r'\S\S\S','@#$sed')

#\w匹配一个字母或数字或下划线字符，等价于[a-zA-Z0-9_]
#\W匹配一个非字母或数字或下划线字符，等价于[^a-zA-Z0-9_]
# res = re.match(r'\w\w\w\w\w','sA1_我')
# res = re.match(r'\W\W\W\W\W','??  \\sA1_我')

# # *匹配前一个字符0次或多次
# res = re.match(r'\w*','nikola')

# # +匹配前一个字符1次或多次
# res = re.match(r'\w+','nikola')

# # ?匹配前一个字符0次或1次
# res = re.match(r'\w?','nikola')

# #{n}匹配前一个字符n次
# res = re.match(r'\w{5}','nikola')

# # {n,m}匹配前一个字符至少n次，至多m次
# res = re.match(r'\w{3,5}','nikola')

# # ^匹配字符串的开头
# res = re.match('^nikola','nikola like python')

# # $匹配字符串的结尾
# res = re.match('.{7}\w$','bingbing')

# #这里我们使用了|符号来表示或的关系，这样我们就可以匹配一个数字字符或者一个非空白字符了，这就是|符号的作用，表示或的关系。
# res = re.match('\d|\S','s234')

# res = re.match(r'\w*','buchenz@uci.edu')

# # 括号将uci、qq和xjtu三个选项分组在一起，表示匹配其中的任意一个选项，这就是括号的作用，表示分组的关系。
# res = re.match(r'\w*@(uci|qq|xjtu).edu','buchenz@uci.edu')

# #这里我们使用了<\w*>来匹配一个以<开头，以>结尾的字符串，这样我们就可以匹配一个标签了，这就是<和>符号的作用，表示标签的关系。
# res = re.match(r'<(\w*)>\w*</\1>','<html>login</html>')

# res = re.match(r'<(\w*)><(\w*)>.*</\2></\1>','<html><body>login</body></html>')

# res = re.match(r'<(?P<tag1>\w*)><(?P<tag2>\w*)>.*</(?P=tag2)></(?P=tag1)>','<html><body>login</body></html>')

# print(res)
# print(res.group()) 

# #匹配网址
# li = ['www.baidu.com','www.python.org','http.jd.cn', 'www.google.com','www.github.com' ]
# for i in li:
#     res = re.match(r'www(\.)\w+\1(com|org|cn)',i)
#     if res:
#         print(f"{i}是一个合法的网址")
#     else:
#         print(f"{i}不是一个合法的网址")

# import re
 
# line = "Cats are smarter than dogs"
# # .* 表示任意匹配除换行符（\n、\r）之外的任何单个或多个字符
# # (.*?) 表示"非贪婪"模式，只保存第一个匹配到的子串
# matchObj = re.match( r'(.*) are (.*?) .*', line, re.M|re.I)
 
# if matchObj:
#    print ("matchObj.group() : ", matchObj.group())
#    print ("matchObj.group(1) : ", matchObj.group(1)) #1代表匹配第一个括号里的内容
#    print ("matchObj.group(2) : ", matchObj.group(2)) #2代表匹配第二个括号里的内容
# else:
#    print ("No match!!")

# line = "Cats are smarter than dogs"
 
# matchObj = re.match( r'dogs', line, re.M|re.I) #match从开头开始搜索，没有返回false
# if matchObj:
#    print ("match --> matchObj.group() : ", matchObj.group())
# else:
#    print ("No match!!")
 
# matchObj = re.search( r'dogs', line, re.M|re.I) #search从任意位置开始搜索，返回第一个匹配到的结果
# if matchObj:
#    print ("search --> matchObj.group() : ", matchObj.group())
# else:
#    print ("No match!!")

# #定义一个函数将字符串的数字翻倍
# def double(matched):
#     value = int(matched.group('value'))
#     return str(value * 2)

# s = 'A23G4HFD567'
# print(re.sub(r'(?P<value>\d+)', double, s)) #sub()方法替换了匹配的字符串

import re
# result1 = re.findall(r'\d+','runoob 123 google 456') #输出所有字符串

# pattern = re.compile(r'\d+')
# result2 = pattern.findall('runoob 123 google 456') #输出所有数字串
# result3 = pattern.findall('run88oob123google456',0,10) #从0到9范围内查找

# print(result1)
# print(result2)
# print(result3)

# result = re.findall(r'(\w+) = (\d+)', 'set width = 20 and height = 10 ')
# print(result.group(1))

# it = re.finditer(r'\d+','12ad34fe56gr6hf890') #返回一个迭代器对象，携带所有的子串

# for i in it:
#     print(i.group())

# split = re.split(r'\W+','runoob, runoob, runoob.') #返回三个runoob，最后一个返回一个空字符串（末尾是点）
# split2 = re.split(r'(\W+)', ' runoob, runoob, runoob.') #(\W+)捕获分割模式，不仅分割还保留分隔符（分割点前后没有内容返回空字符串）
# split3 = re.split(r'\W+', ' runoob, runoob, runoob.', 1) #1表示只分割一次
# print(split)
# print(split2)
# print(split3)

# pattern = re.compile(r'www.\w+.(com|cn|org)') #re.compile记录字符串排列规则，pattern.match搜索指定字符串
# result = pattern.match('www.baidu.com')
# print(result.group())






# x = b"hello"
# y = x + b'world'
# print(x)#输出: b'hello'，这说明x对象是一个字节对象，我们可以通过type()函数来查看这个对象的类型，这就是__class__属性的作用。
# print(x.decode('utf-8'))#输出: hello，这说明我们成功地将一个字节对象转换成了一个字符串对象，这就是decode()方法的作用，将字节对象解码成字符串对象。
# print(y)
# x = b"hello"
# if x[0] == ord("h"):    # ord("h") 返回 104
#     print("第一个元素是 'h'")

#接下来我们看看类的文档字符串和方法的文档字符串
# class Person:
#     """人物类，用于表示一个人的基本信息"""

#     def __init__(self, name, age):
#         """
#         初始化人物对象

#         参数:
#             name: 姓名
#             age: 年龄
#         """
#         self.name = name
#         self.age = age

#     def introduce(self):
#         """介绍这个人"""
#         return f"我叫{self.name}，今年{self.age}岁"

# # 访问类的文档
# print(Person.__doc__)

# # 访问方法的文档
# print(Person.introduce.__doc__)

# txt = "Google Runoob Taobao!"
# x = "mSa"
# y = "eJo"
# z = "odnght"   # 设置删除的字符
# mytable = txt.maketrans(x, y, z)
# print(txt.translate(mytable))

# n = input("")
# s = "〇一二三四五六七八九"
# for c in "0123456789": 
#   n = n.replace(c, s[eval(c)])
# print(n)

# basket  =  set(['apple','banana','orange','pear','grape'])
# a = set('abracadabra')
# b = set('alacazam')
# # print(a)
# # print(b)
# print(a-b) #差集
# print(a|b) #并集
# print(a&b) #交集
# print(a^b) #对称差集

# a = {x for x in 'abracadabra' if x not in 'abc'}
# print(a)

# thisset = set(("google", "runoob","taobao"))
# thisset.update({1,3})
# print(thisset)
# thisset.update([1,4],[5,6])
# print(thisset)
# thisset.remove(3)
# print(thisset)
# # thisset.remove(10) #remove元素不存在将报错
# thisset.discard(10) #discard元素不存在不会报错

# x = {"apple", "banana", "cherry"}
# y = {"google", "runoob", "apple"}

# x.symmetric_difference_update(y) #对称差集更新
# print(x) 

