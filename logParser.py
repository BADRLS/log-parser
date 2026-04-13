with open("server.log", "r") as file:
    count_200 = 0
    count_404 = 0
    for line in file:
        if line.split()[-1] == "200":
            count_200 += 1
        elif line.split()[-1] == "404":
            count_404 += 1
    print("200: ",count_200)
    print("404: ",count_404)
