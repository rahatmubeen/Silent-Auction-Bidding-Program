from os import system

logo = '''
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\\
                         `'-------'`
                       .-------------.
                      /_______________\ '''

print(logo)
print("Silent Auction Bidding 2025")

bidders = {}
program_terminate = False

while not program_terminate:
    name = input(">>> What is your name? ")
    bid = int(input(">>> What is your bid? "))
    bidders[name] = bid

    discontinue = input(">>> Are there more bidders? Yes or No. ")

    if discontinue == "No" or discontinue == "no":
        program_terminate = True
    else:
        program_terminate = False
    system("cls")
    
highest_bidder = {}
for key1 in bidders:
    for key2 in bidders:
        if bidders[key1] < bidders[key2]:
            value = bidders[key2]
            highest_bidder.clear()
            highest_bidder[key2] = value

winner_name = list(highest_bidder.keys())[0]
winner_bid = highest_bidder[winner_name]

print(f"The winner is {winner_name} with a bid of ${winner_bid}")