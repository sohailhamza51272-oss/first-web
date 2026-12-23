import os

print(os.listdir())
# output; ['.git', 'files', 'main.py', 'src']

print(os.path.exists("D:\git tutorials\src"))  #checks if a file or folder exists.
print(os.path.isfile("D:\git tutorials\src"))  #os.path.isdir(path) — checks whether a path is a file or a directory.
# output; True
# output; False

#end of file