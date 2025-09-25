try:
    f = open("mfile.txt", 'r')
    #print(f.read())
    #print(f.readline())
    print(f.readlines())

finally:
    f.close()