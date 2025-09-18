# Program to check mobile network using key digits

mobile_number = input("Enter a mobile number: ")

if len(mobile_number) == 11 and mobile_number.startswith("09"):
    key = mobile_number[2:4]

    if key in ["13", "14", "20", "21", "28", "29", "30"]:
        print("The network of the mobile number is Smart")
    elif key in ["09", "10", "11", "12", "18", "19"]:
        print("The network of the mobile number is TNT")
    elif key in ["22", "23", "32", "33"]:
        print("The network of the mobile number is Sun")
    elif key in ["15", "16", "17", "25", "26", "27"]:
        print("The network of the mobile number is Globe")
    elif key in ["03", "04", "05", "06", "07"]:
        print("The network of the mobile number is TM")
    elif key in ["01", "02", "24"]:
        print("The network of the mobile number is Red")
    elif key in ["91", "92", "93", "94", "95", "96", "97", "98"]:
        print("The network of the mobile number is Dito")
    else:
        print("Unknown network!")
else:
    print("Invalid mobile number format!")
