
if choice == "1":
    print("You walk down the dark hallway.")
    print("You see two doors.")
    print("1. Enter the science lab")
    print("2. Hide in the janitor's closet")

    choice2 = input("Make a choice!: ")

    if choice2 == "1":
        print("You enter the science lab.")
        print("You hear something moving behind you.")
        print("1. Run away")
        print("2. Investigate the noise")

        choice3 = input("Make a choice!: ")

        if choice3 == "1":
            print("You run out of the school!")
            print("[bold green]YOU ESCAPED![/bold green]")

        elif choice3 == "2":
            print("Something jumps out from behind the desk!")
            print("[bold red]GAME OVER![/bold red]")

    elif choice2 == "2":
        print("You hide in the janitor's closet.")
        print("You find a key sitting on a shelf!")
        print("1. Use the key to escape")
        print("2. Keep exploring")

        choice3 = input("Make a choice!: ")

        if choice3 == "1":
            print("You unlock the exit door!")
            print("[bold green]YOU ESCAPED![/bold green]")

        elif choice3 == "2":
            print("You leave the closet.")
            print("You hear footsteps getting closer.")
            print("[bold red]GAME OVER![/bold red]")

