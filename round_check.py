def round_check(my_choice, computer_choice):
    if my_choice == computer_choice:
        solution = None
        decision = "It's a draw!"
        result = 0

    elif my_choice == 0:
        if computer_choice == 1:
            solution = "Paper covers Rock\n"
            decision = "You lose!"
            result = -1
        elif computer_choice == 2:
            solution = "Rock crushes Scissors\n"
            decision = "You win!"
            result = 1
        elif computer_choice == 3:
            solution = "Rock crushes Lizard\n"
            decision = "You win!"
            result = 1
        else: 
            solution = "Spock vaporizes Rock\n"
            decision = "You lose!"
            result = -1

    elif my_choice == 1:
        if computer_choice == 0:
            solution = "Paper covers Rock\n"
            decision = "You win!"
            result = 1
        elif computer_choice == 2:
            solution = "Scissors cuts Paper\n"
            decision = "You lose!"
            result = -1
        elif computer_choice == 3:
            solution = "Lizard eats Paper\n"
            decision = "You lose!"
            result = -1
        else: 
            solution = "Paper disproves Spock\n"
            decision = "You win!"
            result = 1

    elif my_choice == 2:
        if computer_choice == 0:
            solution = "Rock crushes Scissors\n"
            decision = "You lose!"
            result = -1
        elif computer_choice == 1:
            solution = "Scissors cuts Paper\n"
            decision = "You win!"
            result = 1
        elif computer_choice == 3:
            solution = "Scissors decapitates Lizard\n"
            decision = "You win!"
            result = 1
        else: 
            solution = "Spock smashes Scissors\n"
            decision = "You lose!"
            result = -1
            
    elif my_choice == 3:
        if computer_choice == 0:
            solution = "Rock crushes Lizard\n"
            decision = "You lose!"
            result = -1
        elif computer_choice == 1:
            solution = "Lizard eats Paper\n"
            decision = "You win!"
            result = 1
        elif computer_choice == 2:
            solution = "Scissors decapitates Lizard\n"
            decision = "You lose!"
            result = -1
        else: 
            solution = "Lizard poisons Spock\n"
            decision = "You win!"
            result = 1
    else:
        if computer_choice == 0:
            solution = "Spock vaporizes Rock\n"
            decision = "You win!"
            result = 1
        elif computer_choice == 1:
            solution = "Paper disproves Spock\n"
            decision = "You lose!"
            result = -1
        elif computer_choice == 2:
            solution = "Spock smashes Scissors\n"
            decision = "You win!"
            result = 1
        else: 
            solution = "Lizard poisons Spock\n"
            decision = "You lose!"
            result = -1  
    return solution, decision, result