file_path = 'data.txt'
file = open(file_path , '+a')

file1 = open("data.txt", "r")
content = file1.read()
file1.close()

file2 = open("backup.txt", "w")
file2.write(content)
file2.close()