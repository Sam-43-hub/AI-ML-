string = "qwertyuasidhondhgiov"
i = 0
count = 0
for i in range(len(string)):
    if string[i] == "a" or string[i] == "e" or string[i] == "i" or string[i] == "o" or string[i] == "u":
        count = count + 1
    i = i + 1 

print(count)