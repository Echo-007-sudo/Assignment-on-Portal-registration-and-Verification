clients_info = {
	"pofi": {"password": 7890, "balance": 2000, "isVerified": False},
	"joy": {"password": 1234, "balance": 15000, "isVerified": False},
	"sidi": {"password": 12456, "balance": 2000, "isVerified": False}
	}
print("Welcome to My Portal!\n\nRegistered user? Enter, 'Continue' to login\n\nNew User? Enter, 'New' to register")
verify_fee = 2000
print(" ")
User = input("Enter Option: ")
user = User.lower()
if user == "continue":
	Name = input("Enter Username: ")
	name = Name.lower()
	print(" ")
	if name in clients_info:
		password = int(input("Password: "))
		#l_pass = len(password)
		#d_pass = l_pass * "*"
		if clients_info[name]["password"] == password:
			print(" ")
			print(f"Welcome back, {name}")
			print(" ")
			Verify = input("Verify account?\n Yes or No:  ")
			verify = Verify.lower()
			if verify == "yes":
				if clients_info[name]["balance"] >= verify_fee:
					clients_info[name]["balance"] -= verify_fee
					print(" ")
					print("Account Verification Successful")
		
					clients_info[name]["isVerified"] = True
					print(" ")
					print(clients_info[name])
				else:
					print("Account Verification failed due to Insufficient Balance")	
			else:
				print(clients_info[name])		 

		else:
			print("Wrong Login Credentials")	
	

	else:
		print("invalid password")	
#For New users
elif user == "new":		
	New_name = input("Enter username: ")
	new_name = New_name.lower()
	if new_name in clients_info:
		print(" ")
		print("This username is NOT available, try again!")
	
	else:
		new_password = input("Create New Password: ")
		print(" ")
		c_password = input("Confirm Password: ")
		if new_password == c_password:
			l_password = len(new_password)
			d_password = l_password * "*"
			print(" ")
			new_balance = float(input("Enter amount you want to Save: "))
			isVerified = False

			clients_info.update({new_name: {"password": d_password, "balance":new_balance, "isVerified": isVerified}})
			print(" ")
			print(clients_info[new_name])
			print(" ")
			print("Do you want to verify your account?")
			Veri = input("Enter 'Yes' or 'No': ")
			veri = Veri.lower()
			if veri == "yes":
				if clients_info[new_name]["balance"] >= verify_fee:
					clients_info[new_name]["balance"] -= verify_fee
					clients_info[new_name]["isVerified"] = True
					print(" ")
					print(clients_info[new_name])
				else:
					print("Verification failed due to insufficient balance")
			else:
				print(clients_info[new_name])
		else:
			print("Unmatched Password!")

		
else:
	print("Invalid Entry!")								
