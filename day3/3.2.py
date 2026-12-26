# Instructions: Convert a total number of seconds into hours, minutes, and remaining seconds.
# Expected behaviour / test: 3665 -> 1 h 1 min 5 sec

a = int(input("Enter the time in seconds:"))
hr = a//3600 
min = (a%3600)//60
sec= a%60
print(hr,"hrs\n",min,"mins\n",sec,"secs")
