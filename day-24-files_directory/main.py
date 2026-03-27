# to locate the absolute path of the file(absolute working path)
with open("/Users/realzagaza/Desktop/my_file.txt") as file:
    contents = file.read()
    print(contents)

# to go two-step up from the directory(relative working path)
with open("../../Desktop/my_file.txt") as file:
    contents = file.read()
    print(contents)
