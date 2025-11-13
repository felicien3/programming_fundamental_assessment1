is_raining = True
have_umbrella = False

if is_raining and have_umbrella:
    print("You can go outside, but take your umbrella.")
elif is_raining and not have_umbrella:
    print("Better stay inside, it's raining.")
else:
    print("You can go outside, the weather is clear.")
# This code checks the weather conditions and advises whether to go outside or stay in based on rain and umbrella availability.