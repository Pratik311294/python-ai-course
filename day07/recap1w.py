import random
random_num = random.randint(1, 100)
attempts = 0
max_attempt = 10

print('Lets start guessing game. Guess number between 1-100')
while attempts < max_attempt:
		try:
			guess_num = int(input("Enter your guessing:"))
			attempts+=1
		except ValueError:
			# attempts+=1
			print("Please enter a number in range 1-100.")
			continue
		if guess_num == random_num:
			# attempts+=1
			print(f"Winner.. You got it in {attempts} attempt.")
			break
		else:
			if guess_num < 1 or guess_num > 100:
				# attempts+=1
				print(f"Please guess between1-100.---- (Now...You are left with {max_attempt - attempts} attempts.)")
			elif guess_num < random_num:
				# attempts+=1
				print(f"hmm.. your are guessing less.---- (You are left with {max_attempt - attempts} attempts.)")
			else:
				# attempts+=1
				print(f"hmm.. your are guessing more.---- (You are left with {max_attempt - attempts} attempts.)")
else:
	print(f"You are out of attempt. correct number was {random_num}")