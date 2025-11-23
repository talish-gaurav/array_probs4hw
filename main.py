a = [0,0,1,1,0,0]
zeroflip = 0
oneflip = 0

for i in range(len(a)):
    if a[i] == 1:
        zeroflip += 1
    if a[i] == 0:
        oneflip += 1

print("It will take : ", zeroflip, "flips to change it all to 0 and \n It will take : ", oneflip, "flips to change it all to 1s")