#we create a email slicer which is used to separate the username and domain name.

email = input("Please,Enter your email :").strip()
username = email[:email.index("@")]
domain_name = email[email.index("@")+1:]

format_ = (f"The username is '{username}' and the domain name is '{domain_name}'")
print(format_)