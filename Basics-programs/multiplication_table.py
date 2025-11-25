"print a multiplication table for given number" ""
import logging
from os import path

file_path = path.abspath(__file__)
file_folder_path = path.dirname(file_path)
log_file_path = path.join(file_folder_path, "file.log")
logging.basicConfig(
    filename=log_file_path,
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

mode_select = "y"


def multiplication():
    """operation for create multiplication table for given number and print on console screen"""
    global mode_select
    logging.info("Entered in the multiplication function")
    try:
        input_num = input("Entered the multiplication number: ")
        logging.info("Received the number from user")
        input_num = int(input_num)
        # multiplication table - logic
        for i in range(1, 11):
            print(f"{i} * { input_num } = {i* input_num }")
    except ValueError:
        logging.error("User entered a non-numeric value")
        mode_select = "q"


def main():
    """call the multiplication function"""
    global mode_select
    multiplication()

    if mode_select.lower() == "y":
        mode_select = input(
            "enter y or Y for continuing the process\nenter q or Q for continuing the process: "
        )
        if mode_select.lower() == "y":
            logging.info("Results printed on console screen")
            logging.info("Continuing the multiplication process")
            main()
        else:
            logging.info("Results printed on console screen")
            logging.info("Ended the program!!")
    else:
        logging.info("Ended the program!!")


if __name__ == "__main__":
    logging.info("Started the program")
    main()
