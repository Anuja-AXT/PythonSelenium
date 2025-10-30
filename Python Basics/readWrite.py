file=open('test.txt')

#print(file.read())
#print(file.readline())

#print(file.read(2))

#for line in file.readlines():
 #   print(line)

#print line by line using readline method
line=file.readline()
while line!="":
    print(line)
    line=file.readline() #control will also go to next line

file.close()
print("statement5")