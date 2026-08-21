def line_no_for_word():
 with open("practice.txt","w") as f:
    a = f.write("python\ndeveloper python")
 with open("practice.txt","r") as f:
    b = f.read()
    c = "python"
    d = True
    line_no = 1
    while d :
        d = f.readline()
        if(c in d):
            print(line_no)
        line_no += 1
    return -1
line_no_for_word()