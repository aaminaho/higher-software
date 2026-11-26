
names = []
marks = []

for index in range(5):
    name = input("What is your name? ")
    names.append(name)
    testMark = int(input("What is your test mark out of 100? "))
    marks.append(testMark)

for index in range(5) : 
  print(names[index] , "got" , marks[index] , "out of 100")