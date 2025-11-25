"""sum of the two integer number.The input is get from the user"""


def addition():
    """Addition program with user interaction"""
    num_1 = input("Enter the first data to addition: ")
    num_2 = input("Enter the second data to addition: ")
    try:
        final_num = int(num_1) + int(num_2)
        print(f"The result:{final_num}")
    except ValueError:
        print("Please enter valid interger number to addition")


# def addition():
#     logic_addition()
def main():
    """call the main function to continue addition process in loop until user quit the program."""

    var = input(
        "Enter the Q or q to quit process: \nEnter the Y or y to continue the addition process: "
    )
    if var.lower() == "y":
        addition()
        main()
    elif var.lower() == "q":
        print("Succesfully quit the process")


if __name__ == "__main__":
    main()
