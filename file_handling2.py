with open("output.txt","wt") as file:
    file.write(input("Enter   text to write  in file: \n"))
    print(file)
with open("output.txt","at") as file:
    file.write("\n")
    file.write(input("Enter text to append in file:\n "))
print(file)
with open("output.txt","rt") as file:
    file_read_line = open("output.txt","rt")
    line1 = file_read_line.readline()
    line2 = file_read_line.readline()
    print("the final content is:")
    print(line1.strip())
    print(line2.strip())
    