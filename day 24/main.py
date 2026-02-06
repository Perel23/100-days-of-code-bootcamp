with open("../../../desktop/my_file.txt") as file:
    contents = file.read()
    print(contents)
    file.close()