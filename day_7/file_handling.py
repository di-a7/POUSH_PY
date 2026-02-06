# File Handling : programatically handling file, proccess of creating, editing, deleting and data manipulation 

# to open a file
# open("file_path","mode")

# Read a file(r): file must exist, read the context presnt in the file
f = open("C:/Users/ittra/Desktop/req.txt","r")
a = f.read()
print(a)

# Write data in file(w): 
# if a file of the given name exists it writes in that file,
# but if the file does not exist creates a new file
# overrides the previous data and add the new data

f = open("D:/Teach/poush/file.txt","w")
f.write("editing editing editing editing")


# append mode(a):
# if a file of the given name exists it writes in that file,
# but if the file does not exist creates a new file
# a new data is added at the end of the file

f = open("D:/Teach/poush/file.txt","a")
f.write(" shdfkjsndflkjwneklj")