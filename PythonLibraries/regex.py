#Regular Expressions
#1.
import re
text = "My contact number is 9876543210"
result = re.findall(r'\d+', text)
print(result)
#2. Basic Character Matching
text="Python us powerful"
print(re.findall("Python",text))
print(re.findall("power",text))
#3. PAttern matching
text="a aa aaa aaaa b ab abb"
print(re.findall(r'a*',text))
print(re.findall(r'a+',text))
print(re.findall(r'a?',text))
#4. Character classes
text="Python123 Java456 C++"
print(re.findall(r'[A-Z]',text))
print(re.findall(r'[0-9]',text))
print(re.findall(r'[A-Za-z]+',text))
#5. Grouping and alteration
text="I like Python and Java"
pattern=r"Python|Java|I"
print(re.findall(pattern,text))
#6. Grouping example
text="2025-12-26"
pattern=r"(\d{4})-(\d{2})-(\d{2})"
res=re.search(pattern,text)
if res:
    print(res.group(0))
    print(res.group(1))
    print(res.group(2))
    print(res.group(3))
