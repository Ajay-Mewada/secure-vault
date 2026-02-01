from argon2 import PasswordHasher
#this object handle the salting and hashing
ph = PasswordHasher()

def signup(password):
	hashed_password = ph.hash(password)
	return hashed_password

def login(stored_hash,attempted_password):
	try:
		ph.verify(stored_hash, attempted_password)
		print("Access Granted!!!!!!!!!")
		return True
	except:
		print("Access Denied :-( )")

#my_password = "SuperSecrestPassword123"
#hashed=signup(my_password)
#print(f"Strord hash: {hashed}")

#login(hashed,"WrongPassword")
#login(hashed, my_password)

