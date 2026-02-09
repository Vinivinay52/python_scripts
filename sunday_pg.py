import os
#help (os)
#print(dir(os))
print(os.getcwd())
#os.chdir("/home/ubuntu")
print(os.getcwd())
print(os.listdir())
os.makedirs("/home/ubuntu/dir9",exist_ok=True)

if os.path.isfile("/root/new.py"):
    print("file exists")
else:
    print("doesn't exists")

if os.path.exists("dir9"):
    print("directory exists")
else:
    print("doen't exists")

for curr_pa, dirs, files in os.walk("/home/ubuntu"):
    print(curr_pa, dirs, files)

print(os.path.basename("/home/ubuntu/tmp"))




