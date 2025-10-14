from pyscript import display

title = "Contact Us!"
caption = "We'd love to hear your feedback!"

places = ["831 Bottom Feeder Lane", "Bikini Bottom", "Pacific Ocean"]
street, city, ocean = places
location = f"""{street}
{city}
{ocean}"""

main_no = "(123) 456-7890"
mobile_no = "(098) 765-4321" 
phone_nos = f""" Main: {main_no}
Mobile: {mobile_no}"""

email_add = """krabs.eh@gmail.com
tentacles.sjq@gmail.com
squarepants.sb@gmail.com"""

time = ["9:00 AM", "6:00 PM"]

display(title, target="title")
display(caption, target="caption")

display(location, target="address")

display(phone_nos, target="phone")

display(email_add, target="email")

display(f"Open Mon-Fri: {time[0]} - {time[1]}", target="openingHours")

