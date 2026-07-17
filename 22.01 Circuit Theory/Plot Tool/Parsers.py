def spice_parser(filepath):
    with open(filepath, "r") as ftn:
        lines = list(ftn)
        firstword = lines[0].replace(',', ' ').split()[0]
        if(firstword == "Freq."):
            type = "Freq."
        elif(firstword == "time"):
            type = "time"
        else:
            type = 0
        
        numeric = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '.', ',', '-', '+', 'e', 'E'}
        while set(firstword).issubset(numeric) == False:
            lines.pop(0)
            firstword = lines[0].replace(',', ' ').split()[0]

        var1 = []   #freq or time
        var2 = []   #amp or variable
        var3 = []   #fase or nothing

        if(type == "Freq."):
            for line in lines:
                words = line.split("\t")
                var1.append(float(words[0]))
                bode = words[1]
                val = bode.split(",")
                var2.append(float(val[0][1:-2]))
                var3.append(float(val[1][:-3]))

        elif(type == "time"):
            for line in lines:
                words = line.split("\t")
                var1.append(float(words[0]))
                var2.append(float(words[1]))

    return type, var1, var2, var3

def csv_parser(filepath):
    with open(filepath, 'r') as ftn:
        lines = list(ftn)
        firstword = lines[0].replace(',', ' ').split()[0]
        if(firstword == "Freq."):
            type = "Freq."
        elif(firstword == "time"):
            type = "time"
        else:
            type = 0

        numeric = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '.', ',', '-', '+', 'e', 'E'}
        while set(firstword).issubset(numeric) == False:
            lines.pop(0)
            firstword = lines[0].replace(',', ' ').split()[0]

        var1 = []   #freq or time
        var2 = []   #amp or variable
        var3 = []   #fase or nothing

        if(type == "Freq."):
            for line in lines[:-1]:
                words = line.replace(',', ' ').split()
                if len(words) >= 3:
                    words[2].replace('\n', '')
                    if len(words[0]) > 0 and len(words[1]) > 0 and len(words[2]) > 0:
                        var1.append(float(words[0]))
                        var2.append(float(words[1]))
                        var3.append(float(words[2]))
        elif(type == "time"):
            for line in lines[:-1]:
                words = line.replace(',', ' ').split()
                if len(words) >= 3:
                    words[2].replace('\n', '')
                    if len(words[0]) > 0 and len(words[1]) > 0 and len(words[2]) > 0:
                        var1.append(float(words[0]))
                        var2.append(float(words[1]))


    return type, var1, var2, var3