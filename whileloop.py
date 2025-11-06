count = 1
while count <= 5:
     print(count)
     count += 1

password = ""
while password != "Amit":
    password = input("Enter password: ")
    print("Access granted!")



for i in range(10):
  if i == 5:
   break
print(i)
# Output: 0 1 2 3 4
# Continue - skip current iteration
for i in range(5):
  if i == 2:
    continue
print(i)
# Output: 0 1 3 4