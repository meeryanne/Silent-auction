from os import system
from art import logo

def is_other_bidders_valid(other_bidders):
    while not other_bidders == "yes" and not other_bidders == "no":
        other_bidders = input("Invalid answer.  Type 'yes' if there are other bidders or 'no' to end the auction: ").lower()

    return other_bidders

def is_valid_bid(bid):
    while not bid.isnumeric():
        bid = input("Invalid bid.  Please type in numeric numbers: ")

    bid = int(bid)

    return bid

def find_highest_bidder(list_of_bidders):
    max = 0
    winner = ""
    for bidder, bid in list_of_bidders.items():
        if bid > max:
            max = bid
            winner = bidder

    print(f"The winner is {winner} with a bid of ${max}.")


def is_continuing_auction(answer):
    while not answer == "yes" and not answer == "no":
            answer = input("Invalid answer.  Type 'yes' if there are other bidders or 'no' to end the auction: ").lower()
    
    return answer

keep_doing_auctions = True
once = True

while keep_doing_auctions:
    if once:
        print(logo)
        list_of_bidders = {}
        flag2 = False

    user_name = input("What is your name? ")

    user_bid = input("What is your bid? $")
    user_bid = is_valid_bid(user_bid)

    list_of_bidders[user_name] = user_bid

    other_bidders = input("Are there any other bidders? Type 'yes' or 'no': ").lower()
    other_bidders = is_other_bidders_valid(other_bidders)

    if other_bidders == "yes":
        system("clear")
    elif other_bidders == "no":
        find_highest_bidder(list_of_bidders)
        continue_auction = input("Would you like to participate in another auction?  Type 'yes' or 'no': ").lower()
        continue_auction = is_continuing_auction(continue_auction)
        if continue_auction == 'yes':
            system("clear")
            once = True
        else:
            keep_doing_auctions = False
