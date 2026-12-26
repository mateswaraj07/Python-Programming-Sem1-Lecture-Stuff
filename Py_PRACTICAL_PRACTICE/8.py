"""
File Handling
Python can read from and write to files.
The most important file modes:
Mode	Meaning
r	    Read
w	    Write (overwrites existing content)
a	    Append (adds content at the end)
Example:
f = open("demo.txt", "w")
f.write("Hello Python")
f.close()

Write a program that:
1. Opens student.txt in write mode.
2. Writes your name and roll number into it.
3. Closes the file.
4. Opens the same file in read mode.
5. Displays its contents.
Try it, and I'll check your code.
"""
f=open("student.txt","w")
f.write("Hello Python")
f.close()
f=open("student.txt","r")
print(f.read())
f.close()