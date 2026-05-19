import re

records = [
    "Name: Alice Johnson | Email: alice.j@gmail.com | Phone: (555) 123-4567 | Joined: 01/15/2023",
    "Name: Bob Smith | Email: bob_smith@yahoo.com | Phone: 555.987.6543 | Joined: 03-22-2023",
    "Name: Charlie Brown | Email: charlie@outlook.com | Phone: 555 111 2222 | Joined: 2023/07/01",
    "Name: Diana Prince | Email: diana.prince@company.co.uk | Phone: (555)444-3333 |Joined: 11/30/2023",
]


# extract_names(records) - Return a list of names
pattern = r"[A-Za-z]+\s[A-Za-z]+"
extract_names = [re.search(pattern, record).group() for record in records]
print(extract_names)


# extract_emails(records) - Return a list of email addresses
pattern2 = r"[\w.+-]+@[\w-]+\.[\w.]+"
extract_emails = [re.search(pattern2, record).group() for record in records]
print(extract_emails)

# normalize_phones(records) - Return all phone numbers in XXX-XXX-XXXX format
def normalize_phone(match):
    digits = re.sub(r'\D', '', match.group())                 
    return f"{digits[:3]}-{digits[3:6]}-{digits[6:10]}"

clean = [re.sub(r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', normalize_phone, record) for record in records]

for r in clean:
    print(r)

# extract_dates(records) - Return all dates, regardless of format
pattern3 = r'\d+[/-]\d+[/-]\w+'
extract_dates = [re.search(pattern3, record).group() for record in records]
print(extract_dates)

