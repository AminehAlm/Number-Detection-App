from math import sqrt

class Numbers:
    """
    A Python class for detecting and classifying different types of numbers.

    Supported types:
      1. Happy Numbers
      2. Prime Numbers
      3. Perfect, Abundant, and Deficient Numbers
      4. Armstrong Numbers
      5. Palindrome Numbers
      6. Fibonacci Numbers
      7. Harshad Numbers
      8. Automorphic Numbers
    """

    def __init__(self):
        """Initialize the app and print a welcome message."""
        print("Welcome to Number Detections App!")

    def Number_Selection(self):
        """
        Display a menu for users to select which number type they want to detect.
        Based on the user's choice, the corresponding detection method is called.
        """
        while True:
            try:
                N = int(input(
                    "Which kind of numbers you want to detect?\n"
                    "1: Happy Numbers\n"
                    "2: Prime Numbers\n"
                    "3: Perfect, Abundant and Deficient Numbers\n"
                    "4: Armstrong Numbers\n"
                    "5: Palindrome Numbers\n"
                    "6: Fibonacci Numbers\n"
                    "7: Harshad Numbers\n"
                    "8: Automorphic Numbers\n"
                )) 

                if N == 1:
                    self.Happy_Number()
                elif N == 2:
                    self.Prime_Number()
                elif N == 3:
                    self.Perfect_Abundant_Deficient_Number()
                elif N == 4:
                    self.Armstrong_Number()
                elif N == 5:
                    self.Palindrome_Number()
                elif N == 6:
                    self.Fibonacci_Number()
                elif N == 7:
                    self.Harshad_Number()
                elif N == 8:
                    self.Automorphic_Number()
                else:
                    print("Please choose a number between 1 to 8.")
                    continue

            except ValueError:
                print("Invalid input! Please enter a NUMBER between 1 and 8.")

    def Get_Number(self):
        """
        Ask the user to enter a positive integer to check.
        Keeps asking until a valid input is provided.
        """
        while True:
            try:
                self.getnumber = int(input("Write the number you want to check:\n"))
                if self.getnumber < 0:
                    print("Please write a positive number!")
                    continue
                break
            except ValueError:
                print("Invalid input! Please write a valid NUMBER (e.g., 12, 453).")

    # ---------------------- NUMBER CHECK METHODS ---------------------- #

    def Happy_Number(self):
        """Check if the number is a Happy Number."""
        self.Get_Number()
        happy_set = set()
        count = 0
        while (self.getnumber != 1) and (count <= 40):
            count += 1
            new_n = sum(int(d)**2 for d in str(self.getnumber))
            if new_n in happy_set:
                print("This isn't a Happy Number!")
                self.exit_method()
                return
            happy_set.add(self.getnumber)        
            self.getnumber = new_n
        if self.getnumber == 1:
            print("This is a Happy Number! :)")
        else:
            print("This isn't a Happy Number!")
        self.exit_method()
        return

    def Armstrong_Number(self):
        """Check if the number is an Armstrong Number."""
        self.Get_Number()
        power = len(str(self.getnumber))
        new_n = sum(int(d)**power for d in str(self.getnumber))
        if new_n == self.getnumber:
            print("This is an Armstrong Number! :)")
        else:
            print("This isn't an Armstrong Number!")
        self.exit_method()
        return

    def Perfect_Abundant_Deficient_Number(self):
        """Classify a number as Perfect, Abundant, or Deficient."""
        self.Get_Number()
        count = 1
        divisors = set()
        while count <= self.getnumber // 2:
            if self.getnumber % count == 0:
                divisors.add(count)
            count += 1
        addition = sum(divisors)
        if addition == self.getnumber:
            print("This is a Perfect Number! :)")
        elif addition > self.getnumber:
            print("This is an Abundant Number! :)")
        else:
            print("This is a Deficient Number! :)")
        self.exit_method()
        return

    def Prime_Number(self):
        """Check if the number is a Prime Number."""
        self.Get_Number()
        if self.getnumber <= 1:
            print("This isn't a Prime Number!")
            self.exit_method()
            return
        for i in range(2, int(sqrt(self.getnumber)) + 1):
            if self.getnumber % i == 0:
                print("This isn't a Prime Number!")
                self.exit_method()
                return
        print("This is a Prime Number! :)")
        self.exit_method()
        return

    def Harshad_Number(self):
        """Check if the number is a Harshad (Niven) Number."""
        self.Get_Number()
        divisor = sum(int(d) for d in str(self.getnumber))
        if self.getnumber % divisor == 0:
            print("This is a Harshad Number! :)")
        else:
            print("This isn't a Harshad Number!")
        self.exit_method()
        return

    def Automorphic_Number(self):
        """Check if the number is an Automorphic Number."""
        self.Get_Number()
        new_n = self.getnumber**2
        if str(new_n)[-len(str(self.getnumber)):] == str(self.getnumber):
            print("This is an Automorphic Number! :)")
        else:
            print("This isn't an Automorphic Number!")
        self.exit_method()
        return

    def Palindrome_Number(self):
        """Check if the number is a Palindrome Number."""
        self.Get_Number()
        opposite = ''.join(reversed(str(self.getnumber)))
        if int(opposite) == self.getnumber:
            print("This is a Palindrome Number! :)")
        else:
            print("This isn't a Palindrome Number!")
        self.exit_method()
        return

    def Fibonacci_Number(self):
        """Check if the number belongs to the Fibonacci sequence."""
        self.Get_Number()
        if self.getnumber in [0, 1]:
            print("This is a Fibonacci Number! :)")
            self.exit_method()
            return
        count = 0
        count1 = 1
        while count1 < self.getnumber:
            n = count + count1
            if n == self.getnumber:
                print("This is a Fibonacci Number! :)")
                self.exit_method()
                return
            count = count1
            count1 = n
        print("This isn't a Fibonacci Number!")
        self.exit_method()
        return

    # ---------------------- EXIT METHOD ---------------------- #

    def exit_method(self):
        """
        Ask the user if they want to check another number.
        'y' → restarts the program.
        'n' → exits the app.
        """
        while True:
            try:
                ex = input("Do you want to check another number? (y/n)\n")
                if ex.lower() == "y":
                    return
                elif ex.lower() == "n":
                    print("Goodbye!")
                    exit()
                else:
                    print("Please type 'y' (yes) or 'n' (no).")
            except ValueError:
                print("Invalid input. Please type 'y' or 'n'.")

# ---------------------- MAIN EXECUTION ---------------------- #
if __name__ == "__main__":
    n = Numbers()
    n.Number_Selection()