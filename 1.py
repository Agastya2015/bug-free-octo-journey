with open("Codingal.txt", "w") as file:
    file.write("Hello! I am Agastya and i am 10 years old.")
    file.close()

with open("Codingal.txt", "r") as file:
    data = file.readlines()
    print("Words in This File are . . . . .")
    for line in data:
        word = line.split()
        print(word)
    file.close()
