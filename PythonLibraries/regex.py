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

#5.2 Common Pattern Techniques
#Technique 1: Word Boundaries
text="cat category scatter cat"
print(re.findall(r'\bcat\b',text))
#This matches the complete word cat, not the category scatter
#Technique 2:  Greedy and non-greedy matching
text="<p>Hello</p><p>World</p>"
print(re.findall(r'<.*>',text))
print(re.findall(r'<.?>',text))
#Technique 3: Case insensitive matching
t="Python PYTHON python"
print(re.findall(r'python',t,re.IGNORECASE))
#4.
text="Python is easy. Python is powerful."
#Search
print(re.search(r'Python',text))
#Findall
print(re.findall(r'Python',text))
#Replace
print(re.sub(r'Python','Java',text))
#Split
print(re.split(r'\s+',text))
#5.3
# 1. POSITIVE LOOKAHEAD (?=...)
# Checks whether a particular pattern exists after the current position.
import re
text = "100 USD, 200 INR, 300 USD"
pattern = r"\d+(?= USD)"
print(re.findall(pattern, text))
# 2. Negative Lookahead (?!...)
# Checks that a particular pattern does not follow the current position.
# Example: Find numbers that are not followed by USD.
text = "100 USD, 200 INR, 300 USD"
pattern = r"\d+(?! USD)"
print(re.findall(pattern, text))
#3. Postive Lookbehind
text = "USD 100, INR 200, USD 300"
pattern = r"(?<=USD )\d+"
print(re.findall(pattern, text))
#4. Negative Lookbehind
text = "USD 100, INR 200, USD 300"
pattern = r"(?<!USD )\d+"
print(re.findall(pattern, text))
# 5. Extracting Mobile Numbers
text1 = "Contact: 9876543210, 8765432109"
pattern1 = r"\d{10}"
print("Mobile Numbers:", re.findall(pattern1, text1))
# 6. Extracting Indian Mobile Numbers
text2 = "Numbers: 9876543210, 1234567890, 8765432109"
pattern2 = r"\b[6-9]\d{9}\b"
print("Indian Mobile Numbers:", re.findall(pattern2, text2))
# 7. Extracting Dates (DD-MM-YYYY)
text3 = "Birthday: 15-08-2005, Admission: 20-06-2026"
pattern3 = r"\b\d{2}-\d{2}-\d{4}\b"
print("Dates:", re.findall(pattern3, text3))
# 8. Extracting Times (HH:MM)
text4 = "College starts at 09:30 and ends at 16:45"
pattern4 = r"\b(?:[01]\d|2[0-3]):[0-5]\d\b"
print("Times:", re.findall(pattern4, text4))