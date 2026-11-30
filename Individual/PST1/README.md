# FIT1056-Sem2-2025
My portfolio for FIT1056 in Sem 2 2025

# MSMS - Multi-System Management Simulation

This project is a Python-based **Multi-System Management Simulation (MSMS)** developed as part of the FIT1056 - Semester 2, 2025 coursework. It simulates a user-interactive menu-driven system with multiple functional modules and options to process sample datasets. The system is designed to demonstrate structured programming practices, modularity, and user input handling.

---

##  Project Structure
FIT1056-SEM2-2025/
├── Individual/
│ └── PST1/
│ └── FIT1056_PST1_MSMS.py # Main simulation script
├── Fragment_work/ # Previous or experimental work
├── README.md # Project documentation (this file)


##  Project Features

- Menu-driven user interface with clear prompts
- Modular design using functions
- Data-driven options
- Input validation and error handling
- Designed for testability and extension
- Beginner-friendly code structure and documentation

---

##  What Users Can Do

Once the program starts, users will be presented with an interactive menu offering different functionalities. These may include:

- Selecting and viewing different simulation options
- Inputting sample data
- Receiving processed results or feedback
- Exiting the program gracefully

**Note:** The actual menu options may vary depending on your current implementation logic within `main()` and supporting functions.

---

##  Test Data (Prepopulated or Simulated)

If your script includes predefined data, it might simulate operations like:

- Sample user inputs: `1`, `2`, `q`
- Input types tested:
  - Valid numeric selections
  - Invalid characters
  - Empty input
- Sample menu selections:
  - Option 1: Show list of entities
  - Option 2: Run a test case
  - Option Q: Quit program

Modify or expand your dataset in `FIT1056_PST1_MSMS.py` for further testing.

---

##  Pre-setup Conditions

- Ensure you are running **Python 3.10 or above**
- Install a code editor like **VS Code** or use terminal-based execution
- Optionally create and activate a **virtual environment**

---

##  How to Set Up

### 1. Clone the repository
git clone https://github.com/ktan0233/FIT1056-Sem2-2025.git
cd FIT1056-Sem2-2025
2. Navigate to the script directory
cd Individual/PST1
3. (Optional) Create a virtual environment:
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
# How to Run the Program:
Make sure you are inside the correct folder:
cd Individual/PST1


Then run the script:

python FIT1056_PST1_MSMS.py
### ---If you're using an IDE like VS Code, simply open the folder and click Run.

# Tips While Running
Run the file directly (do not rename unless updated in import statements).

Always use numeric inputs when prompted (unless told otherwise).

If prompted to enter a command like "q" to quit, input lowercase q.

Carefully follow on-screen instructions to avoid invalid input errors.

If nothing happens when running, check you’re in the correct folder and file name is accurate: FIT1056_PST1_MSMS.py.

 ##-------Main Function Logic-------
Your main() function typically includes:

def main():
    # Displays menu and handles user input
    while True:
        print("1. Run Option 1")
        print("2. Run Option 2")
        print("q. Quit")
        choice = input("Enter your choice: ")
        if choice == '1':
            option_one()
        elif choice == '2':
            option_two()
        elif choice.lower() == 'q':
            break
        else:
            print("Invalid input. Try again.")



### Declaration:  I have used AI tools to improve my code fluenticity, and fix error, but the core function and coding was done individually.

            
