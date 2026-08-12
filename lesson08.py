#字符串相关函数

course = 'Python for beginners'

print(course.title())
print(course.upper())
print(course.lower())

print(course.find('P'))
print(course.find('beginners'))

print(course.replace('beginners', 'absolute beginners'))
print(course.replace('P', 'J'))

print('Python' in course)
print('python' in course)

print(len(course))
