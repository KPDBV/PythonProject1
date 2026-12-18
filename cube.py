
def cube():

    piksel = "##"

    cube_garums = int(input("ievadi kuba : "))
    cube_platums = int(input("ievadi negeris : "))

    for i in range(cube_garums):
        for j in range(cube_platums):
            print(piksel, end = "")
        print()



cube()