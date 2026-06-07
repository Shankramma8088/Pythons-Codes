#String slicing practice

text = "Kodnest"
print(text[2:2]) #empty

print("Original string:" , text)
print("--------------------------")

#positive index slicing
print("01:", text[0:4])
print("02:", text[1:5])
print("03:", text[2:7])
print("04:", text[3:6])
print("05:", text[4:7])

#Negetive index slicing
print("06:", text[-4:-1])
print("07:", text[-7:-3])
print("08:", text[-5:-2])
print("09:", text[-6:-4])
print("10:", text[-3:-1])

#Mixed index slicing
print("11:", text[1:-1])
print("12:", text[2:-2])
print("13:", text[0:-3])
print("14:", text[-5:6])
print("15:", text[-4:7])

#EDGE Cases
print("16:", text[2:2])
print("17:", text[5:3])
print("18:", text[10:15])
print("19:", text[-10:3])
print("20:", text[-2:5])

print("--------------------")

s = "KODNEST"

print(s[0:4])
print(s[2:7])
print(s[:5])
print(s[3:])
print(s[-4:])

#start: End: stepcount
print(s[0:7:2])
print(s[6:0:-1])
print(s[::-1])
print(s[5:1:-2])
print(s[4:8:-1])
print(s[-1:-6:-1])

print(s[3:6:-1])
print(s[1:5:-1])
print(s[-2:0:-2])
print(s[0:7:-1])
print(s[3::-1])


