import hashlib

data = input("Enter text: ")
print("MD5:", hashlib.md5(data.encode()).hexdigest())
print("SHA256:", hashlib.sha256(data.encode()).hexdigest())
