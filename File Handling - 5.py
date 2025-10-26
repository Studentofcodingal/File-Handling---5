# read mode
file = open('Codingal.txt', 'r')
print(file.read())
file.close()

#8 character read
file = open('Codingal.txt', 'r')
print("\n Read in parts \n")
print(file.read(8))
file.close()

#adding age and name
file = open('Codingal.txt', 'a')
file.write(" Hi, I am Maheer and I am 9.10 years old")
file.close()