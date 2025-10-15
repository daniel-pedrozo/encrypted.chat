import pyfiglet
import shutil
from colorama import Fore


def ascii_art_welcome():
    ascii_art1 = pyfiglet.figlet_format("-Encrypted.chat-", font="smbraille")
    ascii_art2 = pyfiglet.figlet_format("E2EE chat in python", font="term")

    terminal_width = shutil.get_terminal_size().columns

    centered_ascii_art1 = "\n".join(
        line.center(terminal_width) for line in ascii_art1.splitlines()
    )
    centered_ascii_art2 = "\n".join(
        line.center(terminal_width) for line in ascii_art2.splitlines()
    )

    print("\n")
    print(f"{Fore.GREEN}{centered_ascii_art1}")
    print(f"{Fore.GREEN}{centered_ascii_art2}")
    print("\n")
    return None
