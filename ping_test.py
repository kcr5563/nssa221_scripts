#!/usr/bin/python3
"""
Name: Korben Reehill
NSSA221 - Systems Administration I
Professor Garret Arcoraci
Date: 2/1/2026
"""

import subprocess as s

def prompt_menu():
	"""
	The Main Menu / Option Prompt that shows at each iteration of the core loop
	"""
	s.run("clear")
	
	print("Choose A Listed Option From Below:\n")

	print("    1 - Display the Default Gateway")
	print("    2 - Test Local Connectivity")
	print("    3 - Test Remote Connectivity")
	print("    4 - Test DNS Resolution")
	print("    5 - Exit/quit the Script")

def get_gateway() -> str:
	"""
	Runs a big one-liner to dynamically extract the Default Gateway's IP Address
	Returns an empty string if unable to reach the default gateway.
	"""
	process = s.run("ip r | grep default | cut -b 13- | rev | cut -b 55- | rev", shell=True, capture_output=True, text=True)
	ipr = process.stdout[:-1]
	return ipr
	
def test_connection(ip:str):
	"""
	Ping tests any given ip address or domain name
	Print whether that test failed or succeeded
	"""
	print("Testing...please wait...\n")
	process = s.run(["ping", "-c", "1", str(ip)], capture_output=True, text=True)
	
	if process.returncode == 0:
		print("Please inform your System Administrator that the test was SUCCESSFUL!")
	else:
		print("Please inform your System Administrator that the test has FAILED.")
	input("Please hit enter to return to menu.")


"""
----- Main Program Begins -----
"""

# Constants
DNS:str = "129.21.3.17"
GOOGLE:str = "www.google.com"

# Should the program be running, if True, then yes!
running = True

while running:
	
	# Dynamically retrieves the Default Gateway's IP & Assigns it to Variable
	gateway_ip:str = get_gateway()
	
	prompt_menu() # menu!
	
	# Prompts user for which menu option they want to test
	usecase = input("\nPlease Enter Valid Menu Option:     ")
	
	# Core loop -- runs tests and gives user feedback
	if(usecase == "1"): # Display Default Gateway IP Address
		print("\nYour default gateway's IP address is: " + str(gateway_ip))
		print("If the above is blank, tell your System Administrator.\n")
		input("Please hit enter to return to menu.")
		
	elif(usecase == "2"): # Test Local Gateway Connection
		print("\nTesting Local Gateway Connectivity at " + str(gateway_ip))
		test_connection(str(gateway_ip))
		
	elif(usecase == "3"): # Test Remote Connection
		print("\nTesting Remote Connectivity at " + str(DNS))
		test_connection(DNS)
		
	elif(usecase == "4"): # Test DNS Resolution
		print("\nTesting DNS resolution at " + str(GOOGLE))
		test_connection(GOOGLE)
		
	elif(usecase == "5" or usecase == "q" or usecase == "Q"): # Quit!
		running = False
		
	else: # Invalid command, run it back
		input("\nINVALID SELECTION. Please hit enter to return to menu.")
		continue
		
# User has exited, clear their terminal and say bye
s.run("clear")
print("Returning to terminal. Bye!\n")



