# Regular Expressions

# Goal: To find patterns inside of text.
# Example: If you're running a website you may want to make sure
# that E-mail addresses and phone numbers entered by the user are valid.

# Write a function to validate the format of a phone number passed as a
# string parameter.

def validate_phone_number(pn):
    '''
    Purpose: To make sure that the phone number passed takes the format
    araa code (3 numbers) - prefix (3 numbers) - 4 numbers

    Parameter: pn - the phone number to whose format we want to check; str

    Return Value: True or False depending on if pn has the valid format; bool
    '''

    # Make sure that pn is the proper length
    if len(pn) != 12: 
        return False

    # Make sure that the dashes are in the correct place
    if pn[3] != '-' or pn[7] != '-':
        return False

    # Check and see if the area code, prefix, and last four are numbers
    for index in range(0,3):
        if not pn[index].isdigit():
            return False

    pn = pn.replace('-', "")

    return pn.isdigit()


if __name__ == '__main__':
    import re

    phoneNumRegex = re.compile(r"\d{3}-\d{3}-\d{4}")
    mo = phoneNumRegex.search("My number is: 415-555-2241")
    print("Number Found: " + mo.group())

    areaNumRegex = re.compile(r"(\d{3})-\d{3}-\d{4}")
    mo_area = areaNumRegex.search("My number is: 415-555-2241")
    print("Number Found: " + mo_area.group())   # group() and group(0) give the same thing
    print("Area Code: " + mo_area.group(1))     # group(n) gives the n-th capture group

    
    # group() or group(0) yields the whole match
    # group(n) gives the n-th capture group
    # groups() has all capture groups as a tuple and can be unpacked.
    areaPrefixRegex = re.compile(r"(\d{3})-(\d{3})-\d{4}")
    mo_area_prefix = areaPrefixRegex.search("My number is: 777-151-2289")
    areaCode, prefix = mo_area_prefix.groups()  # groups() is a tuple and can be unpacked
    print("Area Code: ", areaCode)
    print("Prefix: ", prefix)
    print("Phone Number: ", mo_area_prefix.group())

    # Character Classes
    # \d - numeric digits 0-9
    # \D = any char not 0-9
    # \w - any letter, numeric digit, or underscore
    # \W - any char not a letter, numeric digit, or underscore
    # \s - any space, tab, or newline char
    # \S - any char not a space, tab, or newline char
    # [a-z] - only lower case letters
    # [A-Z] - only upper case letters
    # [a-zA-Z] - lower and upper case letters
    # [0-5] - for only 0-5
    # [^0-5] - things that are not 0-5






