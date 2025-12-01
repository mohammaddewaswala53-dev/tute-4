try:
    file_read_line =open("sample.txt", "rt")
    line1 = file_read_line.readline()
    line2 = file_read_line.readline()
    print(line1.strip())
    print(line2.strip())
except FileNotFoundError:
    print("the file  sample.txt was not found")