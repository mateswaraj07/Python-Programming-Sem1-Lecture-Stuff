import re
"""Case Study: Email Validation Using Regular Expressions Problem Statement: Create a Python program to validate email addresses using the re module. The program should: 1. Check whether the email contains a username. 2. Check whether @ is present. 3. Check whether a domain name is present. 4. Check whether a valid extension such as .com, .in, or .org is present. 5. Display whether the email is valid or invalid."""
emails = [
    "student@gmail.com",
    "swaraj123@yahoo.in",
    "admin@college.org",
    "studentgmail.com",
    "@gmail.com",
    "student@gmail",
    "student@gmail..com"
]
# Email validation pattern
pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
for email in emails:
    if re.match(pattern, email):
        print(email, "-> Valid Email")
    else:
        print(email, "-> Invalid Email")

"""Case Study: URL Validation Using Regular Expressions Problem Statement: Create a Python program to validate URLs using the re module. The program should check: 1. URL starts with http:// or https://. 2. Domain name is present. 3. Domain extension such as .com, .in, .org is present. 4. URL should not contain spaces. 5. Display whether the URL is valid or invalid."""
urls = [
    "https://www.google.com",
    "http://www.youtube.com",
    "https://www.college.edu.in",
    "www.google.com",
    "https://google",
    "https://my website.com",
    "ftp://example.com"
]
# URL validation pattern
pattern = r"^https?://[a-zA-Z0-9-]+\.[a-zA-Z]{2,}(\.[a-zA-Z]{2,})*$"
for url in urls:
    if re.match(pattern, url):
        print(url, "-> Valid URL")
    else:
        print(url, "-> Invalid URL")