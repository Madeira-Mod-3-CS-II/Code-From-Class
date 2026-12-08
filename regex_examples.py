# Regular Expression Examples: Part 2
import re

# Optional Matching
# With ? the preceeding capture group is optional in the pattern.
batRegex = re.compile(r'Bat(wo)?man')
mo1=batRegex.search("The adventures of Batman")
mo2=batRegex.search("The adventures of Batwoman")
print(mo1.group())
print(mo2.group())

# An Exercise for you
# Write a regular expression so that the area code is optional.

revisedPhone = re.compile(r'(\d{3}-)?\d{3}-\d{4}')
phoneMO1 = revisedPhone.search("334-7483")
phoneMO2 = revisedPhone.search("758-091-8863")
phoneMO3 = revisedPhone.search("556-31-7492")

print(phoneMO1.group())
print(phoneMO2.group())
assert phoneMO3 == None

# Matching Zero or More w/ Star

batRegex2 = re.compile(r'Bat(wo)*man')
batMatch1 = batRegex2.search("The adventures of Batman")
batMatch2 = batRegex2.search("The adventures of Batwoman")
batMatch3 = batRegex2.search("The adventures of Batwowowoman")
print(batMatch1)
print(batMatch2)
print(batMatch3)

# + is similar to * except we have to have at least one.

# An Exercise for you
# Write a regular expression to validate an E-mail address
# Valid form is <name>@<domain>.<three letters>

emailRegex = re.compile(r'\w+@\w+\.[a-z]{3}')
emailMatch1 = emailRegex.search("eebert@madeira.org")
emailMatch2 = emailRegex.search("jackson_5@motown.com")
emailMatch3 = emailRegex.search("@gofaster.mail")
print(emailMatch1.group())
print(emailMatch2.group())
assert emailMatch3 == None

# Greedy and NonGreedy Matching

line = "<Brand>Proctor & Gamble</Brand><Brand>Johnson & Johnson</Brand>"

# Greedy Match takes as much as it can
greedyRegex = re.compile(r'<(Brand)>(.*)</\1>')
greedyMO = greedyRegex.search(line)
print(greedyMO.group())

# NonGreedy Match
nongreedyRegex = re.compile(r'<(Brand)>(.*?)</\1>')
nongreedyMO = nongreedyRegex.findall(line)
print(nongreedyMO)

