dicti = {}
count = 0
try :
    with open("scores.txt") as file :
        for line in file:
            l = line.replace("\n", "").split(",")
            name, score =l
            try:
                score = int(score)
                dicti[name] = score
                count+=1
            except ValueError:
                continue
                
except FileNotFoundError :
    print (" File not found .")


    

print(dicti["Karim"])
print(count)

dicti.pop("Nour")
dicti["Maya"] = 88
try :
    with open("scores.txt","w") as file:
        for n in dicti:
            file.write(f"{n},{dicti[n]}\n")
except FileNotFoundError :
    print (" File not found .")
try :
    with open("pass.txt","w") as file:
        for n in dicti:
            if dicti[n]>=60:
                file.write(f"{n}\n")
except FileNotFoundError :
    print (" File not found .")
