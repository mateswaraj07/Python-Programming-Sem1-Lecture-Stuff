"""
Method	    Meaning
read()	    Reads the complete file
readline()	Reads one line
readlines()	Reads all lines and returns a list

Create a file named data.txt containing these three lines:
Python
Java
C++
Then:
1. Open the file in read mode.
2. Use readline() to print the first line.
3. Use readlines() to print the remaining lines.
"""
f=open("data.txt","r")
print(f.readline())
print(f.readlines())
f.close()

"""
Write a program that:
1. Opens data.txt in append mode ("a").
2. Adds "JavaScript" on a new line.
3. Uses seek(0) to move the file cursor to the beginning.
4. Reads and displays the complete file.
"""
f=open("data.txt","a")
f.write("\nJavascript")
f.seek(0)
f.close()
f=open("data.txt","r")
f.readlines()

"""
- "w" mode: Opens a file for writing and overwrites existing content.
- "a" mode: Opens a file for appending and adds new content at the end.
"""