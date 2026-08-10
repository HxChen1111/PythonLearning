#Ask a user their weight (in pounds), convert it to kilograms and print on the terminal.
weight_pound = input('How much do you weigh in puond? ')
weight_kilograms = float(weight_pound)*0.4536
print('Your weight in kilograms is ' + str(weight_kilograms))

#在进行运算和打印时要注意类型是否一致，可以使用int(),float(),str()函数进行类型的转化
#type()函数可以查看变量的类型
print(type(weight_pound))
print(type(weight_kilograms))
