import math
import random
import os


###---------------------------------------------------------------Input Helpers (Error Handling)---------------------------------------------------------------
##---------------------Validated Whole Number Input---------------------
def get_int(prompt):
    valid = False
    while valid == False:
        try:
            number = int(input(prompt))
            valid = True
        except ValueError:
            print("Invalid entry, please enter a whole number.")
    return number


##---------------------Validated Decimal Number Input---------------------
def get_float(prompt):
    valid = False
    while valid == False:
        try:
            number = float(input(prompt))
            valid = True
        except ValueError:
            print("Invalid entry, please enter a number.")
    return number


###---------------------------------------------------------------Chapter 2---------------------------------------------------------------
##---------------------Basic print---------------------
def demonstrate_basic_print():
    print('Hello World')
    print("2024", "03", "15", sep="-")


##---------------------Escape Characters---------------------
def demonstrate_escape_characters():
    print('One\nTwo\nThree')             #\n new line
    print('Item\tPrice\tQty')            #\t tab
    print('Don\'t forget the receipt')   #\' single quote
    print("She said \"Thank you\"")      #\" double quote
    print('C:\\Users\\Logan')            #\\ backslash


##---------------------Assigning variable---------------------
def calculate_pizza_total():
    qtypizza = get_int("Enter the number of pizzas: ")
    while qtypizza < 0:
        print("The number of pizzas can not be negative.")
        qtypizza = get_int("Enter the number of pizzas: ")

    price_of_a_pizza = 12.99
    total_price = qtypizza * price_of_a_pizza
    print(total_price)


##---------------------Inputs---------------------
def record_inventory():
    product_name = input("Product Name:")
    unit_price = get_float("Unit Price: <Any positive number>")
    while unit_price <= 0:
        print("The price must be a positive number.")
        unit_price = get_float("Unit Price: <Any positive number>")
    quantity = get_int("Units purchased: <Any WHOLE number>")
    while quantity < 0:
        print("The quantity can not be negative.")
        quantity = get_int("Units purchased: <Any WHOLE number>")
    print("--- Inventory Record ---")
    print("Product:"     , product_name)
    print("Price:"     , unit_price)
    print("Stock:"     , quantity)


##---------------------Math 1---------------------
def demonstrate_math_operators():
    #Integer Division
    units = 50
    full_boxes = units // 12
    print(full_boxes)

    #Modulo
    leftovers = units % 12
    print(leftovers)

    #Exponent
    principle = 1000
    rate = 1.05
    years = 3
    interest = principle * rate**years
    print(interest)


##---------------------Named Constants---------------------
SALES_TAX_RATE = 0.0825   #Named constant (all caps by convention, never reassigned)

def calculate_sales_tax():
    purchase = 250.00
    tax = purchase * SALES_TAX_RATE
    print(f"Tax on ${purchase:,.2f} is ${tax:,.2f}")


##---------------------Concatenation---------------------
def demonstrate_concatenation():
    item = "Keyboard"
    price = 79.99
    sky = "KBD001"
    record = sky + " | " + item + " | " + str(price)
    print(record)


##---------------------F strings---------------------
def demonstrate_fstrings():
    #Precision and Floats and Spaces
    print(f"{3.14159:.2f}") # 3.14  (f means float and sig fig)

    print(f"{3.14159:.4g}")  #3.142 (4 significant digits)

    print(f"{'Python':.2}") #py 2 letters

    #Output layout
    print(f"{'hello':<6}") #left justified

    print(f"{'hello':>6}") #right justified

    print(f"{'hello':^6}") #center justified

    print(f"{'hi':*^7}") #center justified with an asterisk in blank spots

    print(f"{5:+}")

    print(f"{5:-}")
    print(f"{5: }")

    print(f"{10000000:,}") #Comma seperators

    print(f"{10000000:_}")

    output = f"{255:#x}" #hex
    print(output)

    print(f"{31141592681655218562:e}") #scientific not

    print(f"{0.25:%}") #percentages

    print(f"{3.14159=:.2f}") #the equals shows the step used to derive answer




###---------------------------------------------------------------Chapter 3---------------------------------------------------------------
##---------------------If statement---------------------
def check_reorder_threshold(product_name, current_quantity, reorder_level):
    if current_quantity <= reorder_level:
        print(f"REORDER ALERT: {product_name}")
        print(f"  Current stock: {current_quantity} units")
        print(f"  Reorder level: {reorder_level} units")
        print(f"  Action required: place purchase order")


def demonstrate_reorder_alerts():
    check_reorder_threshold("Printer Paper", 8, 25)
    check_reorder_threshold("Ink Pens", 50, 20)


##---------------------If else statement---------------------
def calculate_commission_rate(monthly_sales, quota):
    if monthly_sales>= quota:
        commission_rate = 0.10
    else:
        commission_rate = 0.05
    return commission_rate

##---------------------Comparing strings---------------------
def calculate_commission_rate(monthly_sales, quota):       #Checks if sales are over the quota to calculate commission rate
    if monthly_sales>= quota:
        commission_rate = 0.10
    else:
        commission_rate = 0.05
    return commission_rate

##---------------------Example if else usage case, calculating commission rate---------------------
def calculate_commission_rate(monthly_sales, quota):
    if monthly_sales>= quota:
        commission_rate = 0.10
    else:
        commission_rate = 0.05
    return commission_rate

def display_commissions(employee_name, monthly_sales, quota):
    rate = calculate_commission_rate(monthly_sales, quota)
    commission = monthly_sales * rate
    status = "Quota Met" if monthly_sales >= quota else "Below Quota"

    print(f"Employee:  {employee_name}")
    print(f"Sales:  ${monthly_sales:,.2f}")
    print(f"Status:  {status}")
    print(f"Rate:  {rate:.0%}")
    print(f"Commission:  ${commission:,.2f}")


def demonstrate_commissions():
    display_commissions("Steve", 10000, 5000)
    display_commissions("Jerry", 2000, 5000)


##---------------------Example alphabetical sorter---------------------
def sort_two_names_alphabetically(name_one, name_two):
    if name_one.lower() <= name_two.lower():
        print(name_one)
        print(name_two)
    else:
        print(name_two)
        print(name_one)


def sort_three_names_alphabetically(name_one, name_two, name_three) :
    a = name_one
    b = name_two
    c = name_three

    if a <= b:
        if b <= c:
            print(name_one)
            print(name_two)
            print(name_three)
        else:
            if a <= c:
                print(name_one)
                print(name_three)
                print(name_two)
            else:
                print(name_three)
                print(name_one)
                print(name_two)
    else:
        if a <= c:
            print(name_two)
            print(name_one)
            print(name_three)
        else:
            if b <= c:
                print(name_two)
                print(name_three)
                print(name_one)
            else:
                print(name_three)
                print(name_two)
                print(name_one)


##---------------------If, Elif, Else---------------------
def determine_commission_tier(monthly_sales) :
    PLATINUM_THRESHOLD = 100000
    GOLD_THRESHOLD = 75000
    SILVER_THRESHOLD = 50000
    STANDARD_THRESHOLD = 25000

    if monthly_sales >= PLATINUM_THRESHOLD:
        commission_rate = 0.15
        tier_name = "Platinum"
    elif monthly_sales >= GOLD_THRESHOLD:
        commission_rate = 0.12
        tier_name = "Gold"
    elif monthly_sales >= SILVER_THRESHOLD:
        commission_rate = 0.09
        tier_name = "Silver"
    elif monthly_sales >= STANDARD_THRESHOLD:
        commission_rate = 0.06
        tier_name = "Standard"
    else:
        commission_rate = 0.03
        tier_name = "Developing"

    return tier_name, commission_rate


def demonstrate_commission_tier():
    tier_name, commission_rate = determine_commission_tier(78000)
    print(tier_name)
    print(commission_rate)
    print(commission_rate * 78000)


##---------------------Logical Operators--------------------
def demonstrate_logical_operators():
    temperature = 15
    minutes = 15

    #And operator
    if temperature < 20 and minutes > 12:
        print('The temperature is in the danger zone.')

    #Or operator
    if temperature < 20 or temperature > 100:
        print('The temperature is too extreme')

    #Not operator
    if not(temperature > 100):
        print('This is below the maximum temperature.')


##---------------------Boolean Variables---------------------
def demonstrate_boolean_variable():
    sales = 60000.0
    if sales >= 50000.0:
        sales_quota_met = True
    else:
        sales_quota_met = False
    print(sales_quota_met)




###---------------------------------------------------------------Chapter 4---------------------------------------------------------------
##---------------------While Loops (condition-controlled)---------------------
MAX_TEMP = 102.5 #(Global Constant)

def calculate_commissions_loop():
    keep_going = "y"
    while keep_going == 'y':
        sales = get_float("Enter the sales amount (dollars and cents, no symbols): ")
        comm_rate = get_float("What is the rate of commission:  ")
        commission = sales * (comm_rate/100)
        print(f'The commission is ${commission:,.2f}')
        keep_going = input("Do you want to keep going? (y or n): ").strip().lower()


def check_temperature_loop():
    temperature = get_float("Enter the celsius temperature: ")
    while temperature > MAX_TEMP:
        print("Too high")
        print("Turn it down and wait five minutes")
        temperature = get_float("Enter the current celsius temperature: ")

    print('Temperature is fine.')


def demonstrate_while_loop():
    keep_going = 'y'
    count = 0

    while keep_going == 'y':
        count = count + 1
        print(f"{count}")
        keep_going = input("Run again? (y/n)").strip().lower()

    print("While loop exited gracefully.")



##---------------------For Loops (count-controlled)---------------------
def demonstrate_for_lists():
    #Prints values in a list
    for num in [1, 2, 3, 4, 5]:
        print(num)

    for name in ['Ted',
                 'Will',
                 'Matt',]:
        print(name)


def demonstrate_for_ranges():
    #Prints values in a range
    for x in range(5):
        print(f'Step: {x}')
    for x in range(1,5):
        print(f'Step: {x}')
    for x in range(1,6):
        print(f'Step: {x}')
    for x in range(1,10,2):
        print(f'Step: {x}')
    for x in range(5, 0, -1):
        print(f'Step: {x}')


def demonstrate_for_range_single():
    print("Starting Count:")
    for value in range(10): #assumes start from 0
        print(f"Value: {value}")

    print("Starting Count:")
    for value in range(10, 0, -1): #assumes start from 0
        print(f"Value: {value}")


def demonstrate_for_range_double():
    print("Starting Doubles Count:")
    for value in range (1, 11):
        print(f"Value: {value}")


def demonstrate_for_range_triple():
    print("Starting Triple Count:")
    for value in range(1, 11, 1):
          print(f"Value: {value}")

    for value in range(10, 0, -1):
          print(f"Value: {value}")

    for value in range(0, 1100, 5):
          print(f"Value: {value}")


#Calculates conversion from kph to mph in a set range
START_SPEED = 60
END_SPEED = 681
INCREMENT = 10
CONVERSION_FACTOR = 0.6214

def convert_kph_to_mph():
    for kph in range(START_SPEED,END_SPEED,INCREMENT):
        mph = kph * CONVERSION_FACTOR
        print(f'{kph}\t{mph:.1f}')


def count_down_from_five():
    #Prints numbers down from 5 to 1
    for num in range(5, 0, -1):
        print(num)


##---------------------Accumulators---------------------
MAX = 5

def demonstrate_accumulator():
    total = 0.0

    for counter in range(MAX):
        number = get_float('Enter a number: ')
        total = total + number
        print(number)

    print(f'Total is {total}')


##---------------------Advanced Operators---------------------
def demonstrate_augmented_operators():
    total = 0
    new_value = 5
    x = 10
    y = 10
    z = 10
    a = 10
    b = 4
    c = 10

    total = total + new_value
    total += new_value

    x = (x + 5)
    x += 5

    y = (y - 2)
    y -= 2

    z = (z * 10)
    z *= 10

    a = (a / b)
    a /= b

    c = (c % 3)
    c %= 3

    x = (x // 3)
    x //= 3

    y = (y ** 2)
    y **= 2


##---------------------Sentinel---------------------
MAX_WEIGHTS = 10   #safety limit so the loop always ends

def demonstrate_sentinel():
    print("enter weight in lbs. (number), enter 0 to stop")
    total_weight = 0.0
    total_number = 0

    weight = get_float("First Weight please: ") #priming the loop
    while weight >0 and total_number < MAX_WEIGHTS:
        total_weight += weight
        total_number += 1
        weight = get_float("Next weight please: ")

    if total_number > 0:
        avg_weight = total_weight / total_number
        print(f"{total_weight} / {total_number} = {avg_weight}")
    else:
        print("You didnt do anything")


##---------------------Input Validation Loops---------------------
def get_validated_score():
    score = get_float("Enter exam score (0-100): ")
    while score < 0 or score > 100:
        print("Score outside of range, must be between 0 and 100")
        score = get_float("Re enter the score: ")
    return score


##---------------------Nested Loops---------------------
#Nested Matrix
def demonstrate_nested_matrix():
    print("Rendering a 3x4")
    for row in range (1, 4):
        print(f"Row! {row}: ", end="")
        for column in range (1,5) :
            print(f"[{row}, {column}]", end="")
        print()
    print()


#Simulated Clock
def simulated_clock():
    for hours in range(24):
        for minutes in range(60):
            for seconds in range(60):
                print(hours, ':', minutes, ':', seconds)




###---------------------------------------------------------------Chapter 5---------------------------------------------------------------
##---------------------Functions---------------------
def message():
    print('I am Arthur,')
    print('King of the Britons.')


##---------------------Functions---------------------
def greet_user():
    name = get_name()
    print(f'Hello {name}.')      # name is returned by get_name()

def get_name():
    name = input('Enter your name: ')
    return name


##---------------------Passing Arguments to Functions---------------------
# This program demonstrates an argument being passed to a function.
def demonstrate_show_double():
    value = 5
    show_double(value)

# The show_double function accepts an argument and displays double its value.
def show_double(number):
    result = number * 2
    print(result)


#Passing Multiple Arguments
# This program demonstrates a function that accepts two arguments.
def demonstrate_show_sum():
    print('The sum of 12 and 45 is')
    show_sum(12, 45)

# The show_sum function accepts two arguments and displays their sum.
def show_sum(num1, num2):
    result = num1 + num2
    print(result)


#Keyword Arguments
# The show_interest function is called with arguments matched by name instead of position.
def show_interest(principal, rate, periods):
    interest = principal * rate * periods
    print(f"Simple interest: ${interest:,.2f}")

def demonstrate_keyword_arguments():
    show_interest(rate=0.01, periods=10, principal=10000.0)  #all keyword arguments, any order
    show_interest(10000.0, rate=0.01, periods=10)            #positional first, then keyword


##---------------------Global Variables---------------------
call_count = 0   #Global variable

def add_call():
    global call_count   #lets the function change the global variable
    call_count += 1
    print(f"add_call has been called {call_count} times")


##---------------------Generating Random Numbers (Value-Returning Functions)---------------------
#Randomness functions
def roll_die():
    return random.randint(1,6)

def choose_multiple_of_ten():
    return random.randrange(10,51,10)

def get_probability_number():
    return random.random()

def choose_measurement():
    return random.uniform(1.0, 5.0)

def display_results(die, multiple, probability, measurement):
    print(f"Die roll: {die}")
    print(f"Multiple of ten: {multiple}")
    print(f"Number from 0 to below 1: {probability:.4f}")
    print(f"Measurement: {measurement:.2f}")

def demonstrate_random_numbers():
    die = roll_die()
    multiple = choose_multiple_of_ten()
    probability = get_probability_number()
    measurement = choose_measurement()
    display_results(die, multiple, probability, measurement)


#Deck of Cards
def cards():
    draw = random.randint(1,13)
    if draw == 1:
        card = "Ace of"
    elif draw == 2:
        card = "Two of"
    elif draw == 3:
        card = "Three of"
    elif draw == 4:
        card = "Four of"
    elif draw == 5:
        card = "Five of"
    elif draw == 6:
        card = "Six of"
    elif draw == 7:
        card = "Seven of"
    elif draw == 8:
        card = "Eight of"
    elif draw == 9:
        card = "Nine of"
    elif draw == 10:
        card = "Ten of"
    elif draw == 11:
        card = "Jack of"
    elif draw == 12:
        card = "Queen of"
    else:
        card = "King of"

    suit = random.randint(1,4)
    if suit == 1:
        card_suit = "Spades"
    elif suit == 2:
        card_suit = "Clubs"
    elif suit == 3:
        card_suit = "Hearts"
    else:
        card_suit = "Diamonds"

    print(card,card_suit)

def draw_seeded_card():
    random.seed(50)
    cards()


##---------------------Returning Boolean Values---------------------
def is_even(number):
    if (number % 2) == 0:
        status = True
    else:
        status = False
    return status

def check_even_or_odd():
    number = get_int('Enter a number: ')
    if is_even(number):
        print('The number is even.')
    else:
        print('The number is odd.')


##---------------------Returning None---------------------
def find_phone(name):
    if name == 'Chris':
        return '555-1111'
    else:
        return None   #signals that nothing was found

def demonstrate_none_check():
    result = find_phone('Katie')
    if result is None:
        print('No phone number found for Katie')

    result = find_phone('Chris')
    if result is not None:
        print(f'Phone number for Chris: {result}')


##---------------------Math Module---------------------
def demonstrate_basic_arithmetic():
    #round up
    ceil_result = math.ceil(4.15)
    print(ceil_result)

    #Round down
    floor_result = math.floor(4.89)
    print(floor_result)

    #Truncation
    trunc_result = math.trunc(-3.78)
    print(trunc_result)

    #absolute value
    abs_result = math.fabs(-25.5)
    print(abs_result)

    #greatest common demoninator
    gcd_result = math.gcd(48, 18)
    print(gcd_result)

    #least common multiple
    lcm_result = math.lcm(4, 6)
    print(lcm_result)

    fmod_result = math.fmod(10.5, 3.0)
    print(fmod_result)


def demonstrate_powers_and_logs():
    power_result = math.pow(2, 5)
    print(power_result)

    sqrt_result = math.sqrt(64)
    print(sqrt_result)

    isqrt_result = math.isqrt(10)
    print(isqrt_result)

    ln_result = math.log(7.3891)
    print(ln_result)

    log2_custom = math.log(16, 2)
    print(log2_custom)

    log10_result = math.log10(1000)
    print(log10_result)


#Additional Functions
def demonstrate_additional_math():
    a = 3
    b = 4
    x = 0.5
    test = math.hypot(a,b)
    test = math.acos(x)
    test = math.asin(x)
    test = math.atan(x)
    test = math.degrees(x)
    test = math.cos(x)
    test = math.exp(x)
    test = math.radians(x)
    test = math.sin(x)
    test = math.tan(x)


#Base Package Variables
def show_math_constants():
    print(math.pi)
    print(math.e)


###---------------------------------------------------------------Scientific Calculator---------------------------------------------------------------
#The goal is to create a series of loops that ask for an input of numbers as well as the operator required


#Give the user a list of usable operators
OPERATORS = ["Add", "Subtract", "Multiply", "Divide",
             "Power", "NaturalLog", "Logarithm", "SquareRoot",
             "Sine", "Cosine", "Tangent", "ASine",
             "ACosine", "ATangent", "Radians", "Degrees"]

def choose_operator():
    valid = False
    while valid != True:
        print("List of Valid Operators:")
        for position in range(len(OPERATORS)):
            print(f"{position + 1}. {OPERATORS[position]}")
        choice = input("\nWhich operation would you like to solve? (name or number):" ).strip()
        if choice.isdigit() and int(choice) >= 1 and int(choice) <= len(OPERATORS):
            operator = OPERATORS[int(choice) - 1]
            valid = True
        else:
            for name in OPERATORS:
                if choice.lower() == name.lower():
                    operator = name
                    valid = True
        if valid != True:
            print("Invalid operator, please choose a valid operator!\n")
    return operator


#Ask the user to pick numbers to use in that operator
def choose_numbers(operator):
    num_one = None
    num_two = None
    if operator == "Add":
        print("Which two numbers would you like to add?:" )
        num_one = get_float("First Number: ")
        num_two = get_float("Second Number: ")
    elif operator == "Subtract":
        print("Which two numbers would you like to subtract? (First minus Second):" )
        num_one = get_float("First Number: ")
        num_two = get_float("Second Number: ")
    elif operator == "Multiply":
        print("Which two numbers would you like to multiply?:" )
        num_one = get_float("First Number: ")
        num_two = get_float("Second Number: ")
    elif operator == "Divide":
        print("Which two numbers would you like to divide? (First number divided by Second):" )
        num_one = get_float("First Number: ")
        num_two = get_float("Second Number: ")
        while num_two == 0:
            num_two = get_float("Second Number cant be 0, try again: ")
    elif operator == "Power":
        print("Which two numbers would you like to use the power operator on? (First number to the power of the Second number):" )
        num_one = get_float("First Number: ")
        num_two = get_float("Second Number: ")
    elif operator == "NaturalLog":
        print("Which number would you like to use the Natural Log operator on?:" )
        num_one = get_float("First Number: ")
        while num_one <= 0:
            num_one = get_float("Number can not be negative or 0 for this operation, try again: ")
    elif operator == "Logarithm":
        print("Which two numbers would you like to use the logarithm operator on? (Second number is the base of the logarithm):" )
        num_one = get_float("First Number: ")
        num_two = get_float("Second Number: ")
        while num_one <= 0:
            num_one = get_float("First number must be greater than 0 for this operation, try again: ")
        while num_two <= 0 or num_two == 1:
            num_two = get_float("Base must be greater than 0 and can not be 1, try again: ")
    elif operator == "SquareRoot":
        print("Which number would you like to find the square root of?:" )
        num_one = get_float("First Number: ")
        while num_one < 0:
            num_one = get_float("Number can not be negative for this operation, try again: ")
    elif operator == "Sine":
        print("Which number would you like to find the sine of?:" )
        num_one = get_float("First Number: ")
    elif operator == "Cosine":
        print("Which number would you like to find the cosine of?:" )
        num_one = get_float("First Number: ")
    elif operator == "Tangent":
        print("Which number would you like to find the tangent of?:" )
        num_one = get_float("First Number: ")
    elif operator == "Degrees":
        print("Which number would you like to convert to degrees:" )
        num_one = get_float("First Number: ")
    elif operator == "Radians":
        print("Which number would you like to convert to radians?:" )
        num_one = get_float("First Number: ")
    elif operator == "ASine":
        print("Which number would you like to find the arcsine of?:" )
        num_one = get_float("First Number: ")
        while num_one > 1 or num_one < -1:
            num_one = get_float("Number can not be greater than 1 or less than -1 for this operation, try again: ")
    elif operator == "ACosine":
        print("Which number would you like to find the arccosine of?:" )
        num_one = get_float("First Number: ")
        while num_one > 1 or num_one < -1:
            num_one = get_float("Number can not be greater than 1 or less than -1 for this operation, try again: ")
    elif operator == "ATangent":
        print("Which number would you like to find the arctangent of?:" )
        num_one = get_float("First Number: ")
    else:
        print("Invalid operator, please choose a valid operator!")
    return num_one, num_two

#Actually execute the operation

def run_operation(operator, first_number, second_number):
    try:
        solution = calculate_solution(operator, first_number, second_number)
        print(solution)
    except Exception as err:
        print(f"The calculation could not be completed: {err}")

def calculate_solution(operator, first_number, second_number):
    if operator == "Add":
        solution = (first_number + second_number)
    elif operator == "Subtract":
        solution = (first_number - second_number)
    elif operator == "Multiply":
        solution = (first_number * second_number)
    elif operator == "Divide":
        solution = (first_number / second_number)
    elif operator == "Power":
        solution = (first_number ** second_number)
    elif operator == "NaturalLog":
        solution = math.log(first_number)
    elif operator == "Logarithm":
        solution = math.log(first_number, second_number)
    elif operator == "SquareRoot":
        solution = math.sqrt(first_number)
    elif operator == "Sine":
        solution = math.sin(first_number)
    elif operator == "Cosine":
        solution = math.cos(first_number)
    elif operator == "Tangent":
        solution = math.tan(first_number)
    elif operator == "Degrees":
        solution = math.degrees(first_number)
    elif operator == "Radians":
        solution = math.radians(first_number)
    elif operator == "ASine":
        solution = math.asin(first_number)
    elif operator == "ACosine":
        solution = math.acos(first_number)
    elif operator == "ATangent":
        solution = math.atan(first_number)
    else:
        solution = None
        print("You have errored at some point, please restart")
    return solution


def run_scientific_calculator():
    operator = choose_operator()
    first_number, second_number = choose_numbers(operator)
    run_operation(operator, first_number, second_number)


###---------------------------------------------------------------Grade Report (Short Test)---------------------------------------------------------------
#Logan Conry Short Test
#grade_report.py

#Ask for input, validate number, and save as variable that gets returned
def get_count():
    number = get_int("How many students are in the class?")
    while number > 10 or number < 1:
        print("Invalid number of students, must be 1-10")
        print("Enter a valid number of students")
        number = get_int("How many students are in the class?")
    return number

#Ask for score, validate, and return score variable
def get_score(number):
        score = get_float("What is the student's score?")
        while (score > 100) or (score < 0):
            print(f"Students can not have a score outside of the valid range!!!")
            print(f"Re-enter a valid score")
            score = get_float("What is the student's score?")
        return score

#Assign letter grade to score ranges
def letter_grade(score):
    if score >= 90:
        letter = "A"
    elif score >= 80:
        letter = "B"
    elif score >= 70:
        letter = "C"
    elif score >= 60:
        letter = "D"
    else:
        letter = "F"
    return letter
#Print the result, formatted
def show_result(number, score, letter):
    print(f"Student {number}: {score:6.1f}  {letter}")

#Call get_count and accumulate total and calculate average
#Also call other funcions and display results
def run_grade_report():
    number = get_count()
    total = 0.0
    for number in range(1, number+1):
        score = get_score(number)
        letter = letter_grade(score)
        show_result(number, score, letter)
        total = total + score
    average = (total/number)
    print(f"The average score is {average:.1f}")




###---------------------------------------------------------------Chapter 6---------------------------------------------------------------
##---------------------Writing to a File---------------------
def write_colors():
    outfile = open('colors.txt', 'w')

    outfile.write('Blue\n')
    outfile.write('Red\n')
    outfile.write('Green\n')

    outfile.close()
    print('Colors have been written to colors.txt')


##---------------------Appending to a File---------------------
def append_colors():

    outfile = open('colors.txt', 'a')

    outfile.write('Orange\n')
    outfile.write('Purple\n')

    outfile.close()
    print('Colors have been written to colors.txt')


##---------------------Reading a File with readline---------------------
def read_colors():
    try:
        infile = open('colors.txt', 'r')

        color1 = infile.readline().rstrip('\n')
        color2 = infile.readline().rstrip('\n')
        color3 = infile.readline().rstrip('\n')
        color4 = infile.readline().rstrip('\n')
        color5 = infile.readline().rstrip('\n')

        infile.close()

        print(color1)
        print(color2)
        print(color3)
        print(color4)
        print(color5)
    except IOError:
        print('ERROR: colors.txt could not be read.')


##---------------------Reading a File with a While Loop (end of file)---------------------
def read_with_while():
    try:
        infile = open('colors.txt', 'r')

        line = infile.readline() #readfile

        while line != '':
            print('Line:', line.rstrip('\n'))
            line = infile.readline()

        infile.close()
    except IOError:
        print('ERROR: colors.txt could not be read.')


##---------------------Reading a File with a For Loop---------------------
def read_with_for():
    try:
        infile = open('colors.txt', 'r')

        for line in infile:
            print('Line:', line.rstrip('\n'))
        infile.close()
    except IOError:
        print('ERROR: colors.txt could not be read.')


##---------------------Records (writing and reading fields)---------------------
def save_pets():
    outfile = open('pets.txt', 'w')

    outfile.write('Milo\n')
    outfile.write('3\n')
    outfile.write('Luna\n')
    outfile.write('5\n')

    outfile.close()

    print('Pet Records saved')

def display_pets():
    try:
        infile = open('pets.txt', 'r')

        name = infile.readline()

        while name != '':
            age = int(infile.readline())
            clean_name = name.rstrip('\n')
            print(f"Pet: {clean_name}, Age: {age}")
            name = infile.readline()
        infile.close()
    except IOError:
        print('ERROR: pets.txt could not be read.')
    except ValueError:
        print('ERROR: pets.txt has an age that is not a whole number.')


##---------------------Modifying a Record (temporary file)---------------------
def update_pet_Age():
    try:
        target_name = 'Luna'
        new_age = 6

        infile = open('pets.txt', 'r')
        temp_file = open('temp.txt', 'w')

        name = infile.readline()

        while name != '':
            age = infile.readline().rstrip('\n')
            clean_name = name.rstrip('\n')

            if clean_name == target_name:
                temp_file.write(f"{clean_name}\n")
                temp_file.write(f"{new_age}\n")
            else:
                temp_file.write(f"{clean_name}\n")
                temp_file.write(f"{age}\n")
            name = infile.readline()

        infile.close()
        temp_file.close()
        os.remove('pets.txt')
        os.rename('temp.txt', 'pets.txt')
        print('Record updated.')
    except IOError:
        print('ERROR: pets.txt could not be updated.')


##---------------------Exception Handling: IOError (from final project)---------------------
def list_csv_files(input_folder):
    file_list = []
    try:
        files = os.listdir(input_folder)
        for file in files:
            if file.lower().endswith('.csv'):
                file_list.append(file)
        file_list.sort()
        print(f'CSV Files in {input_folder}')
        for position in range(len(file_list)):
            adjpos = position + 1
            print(f'{adjpos}. {file_list[position]}')
    except IOError:
        print("Error detected, input folder not found or invalid")
    return file_list


##---------------------Exception Handling: ValueError (from final project)---------------------
def get_percent():
    valid = "no"
    while valid != "yes":
        percent = input("What percent do you want? 0-100")
        try:
            margin = float(percent)
            if margin > 0 and margin <= 100:
                valid = "yes"
            else:
                print("Out of Range")
        except ValueError:
            print("Invalid percent, what percent do you want?")
    return margin


##---------------------Reading an Entire File with read()---------------------
def read_whole_file():
    try:
        infile = open('colors.txt', 'r')
        file_contents = infile.read()   #reads everything into one string
        infile.close()
        print(file_contents)
    except IOError:
        print('ERROR: colors.txt could not be read.')


##---------------------Writing and Reading Numbers---------------------
def write_sales():
    outfile = open('sales.txt', 'w')
    daily_sales = [1250.50, 980.25, 1430.00, 1105.75]
    for amount in daily_sales:
        outfile.write(str(amount) + '\n')   #numbers must be converted to strings to be written
    outfile.close()
    print('Sales have been written to sales.txt')

def total_sales():
    try:
        infile = open('sales.txt', 'r')
        total = 0.0
        count = 0
        for line in infile:
            amount = float(line)   #convert the text back into a number
            total += amount
            count += 1
        infile.close()
        print(f'{count} days of sales totaled ${total:,.2f}')
    except IOError:
        print('ERROR: sales.txt could not be read.')
    except ValueError:
        print('ERROR: sales.txt has data that is not a number.')


##---------------------Deleting a Record (temporary file)---------------------
def delete_pet():
    try:
        target_name = 'Milo'
        found = False

        infile = open('pets.txt', 'r')
        temp_file = open('temp.txt', 'w')

        name = infile.readline()

        while name != '':
            age = infile.readline().rstrip('\n')
            clean_name = name.rstrip('\n')

            if clean_name == target_name:
                found = True   #skip writing this record so it is deleted
            else:
                temp_file.write(f"{clean_name}\n")
                temp_file.write(f"{age}\n")
            name = infile.readline()

        infile.close()
        temp_file.close()
        os.remove('pets.txt')
        os.rename('temp.txt', 'pets.txt')

        if found:
            print(f'{target_name} was deleted.')
        else:
            print(f'{target_name} was not found.')
    except IOError:
        print('ERROR: pets.txt could not be updated.')


##---------------------Raw String File Paths---------------------
def show_raw_path():
    normal_path = 'C:\\Users\\Logan\\sales.txt'   #each backslash has to be escaped
    raw_path = r'C:\Users\Logan\sales.txt'        #r means backslashes are read as plain text
    print(normal_path)
    print(raw_path)


##---------------------Exception Handling: ZeroDivisionError---------------------
def divide_numbers(numerator, denominator):
    try:
        result = numerator / denominator
        print(f'{numerator} / {denominator} = {result}')
    except ZeroDivisionError:
        print('ERROR: Cannot divide by zero.')


##---------------------Exception Handling: Multiple except Clauses---------------------
def write_scores_file():
    outfile = open('scores.txt', 'w')
    outfile.write('88\n')
    outfile.write('92\n')
    outfile.write('ninety\n')   #bad data on purpose
    outfile.close()

def total_scores(filename):
    total = 0.0
    try:
        infile = open(filename, 'r')
        for line in infile:
            total += float(line)
        infile.close()
        print(f'Total of scores: {total}')
    except IOError:
        print(f'ERROR: {filename} could not be opened.')
    except ValueError:
        print(f'ERROR: {filename} has data that is not a number.')


##---------------------Exception Handling: Catching All Exceptions---------------------
def catch_any_error():
    try:
        value = int('twelve')
        print(value)
    except:
        print('An error occurred.')


##---------------------Exception Handling: Displaying the Error Message (as)---------------------
def show_error_message():
    try:
        infile = open('does_not_exist.txt', 'r')
        infile.close()
    except Exception as err:
        print(f'The error message was: {err}')


##---------------------Exception Handling: else and finally---------------------
def convert_with_else_finally(text):
    try:
        number = float(text)
    except ValueError:
        print(f'"{text}" is not a number.')
    else:
        print(f'"{text}" converted to {number}')   #runs only if there was no exception
    finally:
        print('Conversion attempt finished.')    #always runs




###---------------------------------------------------------------Chapter 7---------------------------------------------------------------
##---------------------Creating Lists---------------------
def demonstrate_list_creation():
    scores = [95, 88, 72, 1]
    grid_row = [0] * 50 #makes a list with 50 0s
    print(scores)
    print(grid_row)


##---------------------Indexing Lists---------------------
def demonstrate_list_indexing():
    numbers = list(range(5))   #[0, 1, 2, 3, 4]
    print(numbers)

    prices = [19.99, 5.49, 3.25]
    print(prices[0])    #first item
    print(prices[-1])   #last item
    prices[1] = 4.99    #lists are mutable, items can be changed
    print(prices)

    try:
        print(prices[10])
    except IndexError:
        print('ERROR: index 10 is out of range')


##---------------------Concatenating Lists---------------------
def demonstrate_list_concatenation():
    morning = ['Ted', 'Will']
    evening = ['Matt', 'Julie']
    all_staff = morning + evening
    print(all_staff)

    morning += ['April']
    print(morning)


##---------------------Built-in Functions and Looping Over Lists---------------------
def demonstrate_list_functions():
    scores = [88, 92, 75, 100, 64]
    print(f'Count: {len(scores)}')
    print(f'Lowest: {min(scores)}')
    print(f'Highest: {max(scores)}')

    #Loop by value
    for score in scores:
        print(score)

    #Loop by index
    for index in range(len(scores)):
        print(f'Score #{index + 1}: {scores[index]}')


##---------------------Finding Items with in and not in---------------------
def search_inventory(item):
    inventory = ['Keyboard', 'Mouse', 'Monitor']
    if item in inventory:
        print(f'{item} is in stock.')
    if item not in inventory:
        print(f'{item} is not in stock.')


##---------------------Slicing Lists---------------------
def demonstrate_list_slicing():
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    print(months[1:4])    #Feb to Apr (end index is not included)
    print(months[:3])     #start to Mar
    print(months[3:])     #Apr to end
    print(months[:])      #whole list
    print(months[::2])    #every other month
    print(months[-3:-1])  #Apr and May, counted from the end


##---------------------List Methods---------------------
def demonstrate_list_methods():
    names = ['Steve', 'Jerry']
    names.append('Kayla')       #add to the end
    names.insert(0, 'April')    #add at index 0
    print(names)

    names.sort()                #alphabetical order
    print(names)
    names.reverse()             #reverse order
    print(names)

    position = names.index('Jerry')
    print(f'Jerry is at index {position}')

    names.remove('Steve')       #remove by value
    del names[0]                #remove by index
    print(names)

    try:
        names.remove('Bob')
    except ValueError:
        print('ERROR: Bob is not in the list')

    try:
        names.index('Bob')
    except ValueError:
        print('ERROR: Bob has no index because he is not in the list')


##---------------------Copying Lists---------------------
def demonstrate_list_copying():
    original = [1, 2, 3]

    same_list = original     #both names point to the SAME list
    copy_list = original[:]  #a separate copy

    original.append(4)
    print(f'same_list: {same_list}')   #changed with the original
    print(f'copy_list: {copy_list}')   #not changed

    another_copy = [] + original       #another way to copy
    print(f'another_copy: {another_copy}')


##---------------------List Comprehensions---------------------
def demonstrate_list_comprehensions():
    numbers = [1, 2, 3, 4, 5, 6]

    copied = [n for n in numbers]
    squares = [n ** 2 for n in numbers]
    evens = [n for n in numbers if n % 2 == 0]
    print(copied)
    print(squares)
    print(evens)

    names = ['Ted', 'Will', 'Matt']
    name_lengths = [len(name) for name in names]   #calls a function on each item
    print(name_lengths)


##---------------------Writing and Reading Lists with Files---------------------
def save_and_load_cities():
    try:
        cities = ['Dallas\n', 'Austin\n', 'Houston\n']
        outfile = open('cities.txt', 'w')
        outfile.writelines(cities)   #writes every string in the list
        outfile.close()

        infile = open('cities.txt', 'r')
        loaded = infile.readlines()  #reads every line into a list
        infile.close()

        for index in range(len(loaded)):
            loaded[index] = loaded[index].rstrip('\n')
        print(loaded)
    except IOError:
        print('ERROR: cities.txt could not be written or read.')


##---------------------Random Items from a List---------------------
def demonstrate_random_list_picks():
    prizes = ['Mug', 'Shirt', 'Hat', 'Sticker', 'Pen']
    print(random.choice(prizes))         #one item
    print(random.choices(prizes, k=3))   #three items, repeats allowed
    print(random.sample(prizes, k=3))    #three items, no repeats


##---------------------Two-Dimensional Lists---------------------
def demonstrate_two_dimensional_list():
    #rows are stores, columns are quarters
    sales = [[100, 200, 150, 175],
             [300, 250, 275, 325],
             [125, 140, 160, 180]]

    print(sales[1][2])   #row 1, column 2

    for row in range(len(sales)):
        store_total = 0
        for column in range(len(sales[row])):
            store_total += sales[row][column]
        print(f'Store {row + 1} total: {store_total}')


##---------------------Tuples---------------------
def demonstrate_tuples():
    location = (32.78, -96.80)   #tuple
    single = (5,)                #a tuple with one item needs the comma
    empty = ()
    print(location)
    print(single)
    print(empty)

    print(location[0])
    for value in location:
        print(value)

    as_list = list(location)     #tuple to list
    as_tuple = tuple([1, 2, 3])  #list to tuple
    print(as_list)
    print(as_tuple)

    try:
        location[0] = 0
    except TypeError:
        print('ERROR: tuples cannot be changed')




###---------------------------------------------------------------Chapter 8---------------------------------------------------------------
##---------------------Splitting and Stripping a CSV Line (from final project)---------------------
def parse_csv_line(line):
    value = line.strip()
    value = value.split(',')
    for position in range(len(value)):
        value[position] = value[position].strip()
    return value


##---------------------Indexing and Looping Over Strings---------------------
def demonstrate_string_indexing():
    word = 'Python'
    print(word[0])    #first character
    print(word[-1])   #last character

    for ch in word:
        print(ch)

    try:
        print(word[20])
    except IndexError:
        print('ERROR: index 20 is out of range')


##---------------------String Length, Concatenation, and Repetition---------------------
def demonstrate_string_operators():
    first = 'Logan'
    last = 'Conry'
    full_name = first + ' ' + last
    print(full_name)
    print(len(full_name))

    greeting = 'Hello'
    greeting += ', World'
    print(greeting)

    print('=' * 20)


##---------------------Slicing Strings---------------------
def demonstrate_string_slicing():
    phone = '214-555-1234'
    print(phone[0:3])    #area code
    print(phone[:7])     #start through the first 7 characters
    print(phone[4:])     #index 4 to the end
    print(phone[:])      #whole string
    print(phone[::2])    #every other character
    print(phone[-4:])    #last four digits


##---------------------Searching with in and not in---------------------
def check_email(email):
    if '@' in email:
        print(f'{email} contains an @')
    if ' ' not in email:
        print(f'{email} has no spaces')


##---------------------String Testing Methods---------------------
def test_string(text):
    print(f'Testing "{text}"')
    print(f'  isalnum: {text.isalnum()}')
    print(f'  isalpha: {text.isalpha()}')
    print(f'  isdigit: {text.isdigit()}')
    print(f'  islower: {text.islower()}')
    print(f'  isspace: {text.isspace()}')
    print(f'  isupper: {text.isupper()}')


##---------------------Changing Case---------------------
def demonstrate_case_methods():
    product = 'Keyboard'
    print(product.lower())
    print(product.upper())

    answer = 'YES'
    if answer.lower() == 'yes':
        print('The answer was yes (case ignored)')


##---------------------Stripping Characters---------------------
def demonstrate_strip_methods():
    padded = '   spaces   '
    print(f'[{padded.lstrip()}]')   #leading spaces removed
    print(f'[{padded.rstrip()}]')   #trailing spaces removed
    print(f'[{padded.strip()}]')    #both ends

    price = '$$49.99$$'
    print(price.lstrip('$'))
    print(price.rstrip('$'))
    print(price.strip('$'))


##---------------------Searching and Replacing---------------------
def demonstrate_search_and_replace():
    filename = 'report_2024.csv'
    print(filename.startswith('report'))
    print(filename.endswith('.csv'))

    print(filename.find('2024'))   #index where it starts
    print(filename.find('2025'))   #-1 means not found

    new_name = filename.replace('2024', '2025')
    print(new_name)


##---------------------Splitting Strings---------------------
def demonstrate_split():
    sentence = 'The quick brown fox'
    words = sentence.split()   #splits on spaces
    print(words)

    date = '12/07/2026'
    parts = date.split('/')
    month = int(parts[0])      #split pieces are strings, convert to use as numbers
    day = int(parts[1])
    year = int(parts[2])
    print(f'Month: {month}, Day: {day}, Year: {year}')


##---------------------Strings Are Immutable---------------------
def demonstrate_string_immutability():
    name = 'bill'
    try:
        name[0] = 'B'
    except TypeError:
        print('ERROR: strings cannot be changed in place')

    name = 'B' + name[1:]   #build a new string instead
    print(name)




###---------------------------------------------------------------Chapter 9---------------------------------------------------------------
##---------------------Creating Dictionaries---------------------
def demonstrate_dictionary_creation():
    empty_run = {} #Blank dictionary

    phonebook = {'Chris': '555-1111',
                 'Katie': '555-2222',
                 'Joanne': '555-3333'}
    student = {'name': 'Kayla', 'id': 12345, 'scores': [88,92,100]}

    print(empty_run)
    print(phonebook)
    print(student['name'])


##---------------------Creating Sets---------------------
def demonstrate_set_creation():
    empty_set = set()

    numbers = set([1,2,2,3,4,4])

    print(empty_set)
    print(numbers) #duplicates are removed


##---------------------Counting Values with a Dictionary (from final project)---------------------
def count_values(items):
    counts = {}
    for item in items:
        if item in counts:
            counts[item] = counts[item]+1
        else:
            counts[item] = 1
    return counts


##---------------------Dictionary Operations---------------------
def demonstrate_dictionary_operations():
    prices = {'Keyboard': 79.99, 'Mouse': 24.99}

    prices['Monitor'] = 199.99   #add a new key
    prices['Mouse'] = 19.99      #replace a value
    print(prices)
    print(len(prices))

    del prices['Keyboard']
    print(prices)

    if 'Keyboard' not in prices:
        print('Keyboard has been removed')

    try:
        print(prices['Webcam'])
    except KeyError:
        print('ERROR: Webcam is not a key in the dictionary')


##---------------------Looping Over a Dictionary---------------------
def demonstrate_dictionary_loops():
    stock = {'Pens': 50, 'Paper': 8, 'Staples': 20}

    for key in stock:
        print(key)

    for key, value in stock.items():
        print(f'{key}: {value}')


##---------------------Dictionary Methods---------------------
def demonstrate_dictionary_methods():
    phonebook = {'Chris': '555-1111', 'Katie': '555-2222', 'Joanne': '555-3333'}

    print(phonebook.get('Chris'))
    print(phonebook.get('Bob'))                    #None when missing
    print(phonebook.get('Bob', 'Not found'))       #default when missing

    print(phonebook.keys())
    print(phonebook.values())
    print(phonebook.items())

    removed = phonebook.pop('Katie')
    print(f'Popped: {removed}')
    print(phonebook.pop('Bob', 'Bob was not there'))

    last_pair = phonebook.popitem()   #removes the last pair added
    print(f'Popitem: {last_pair}')

    phonebook.clear()
    print(phonebook)


##---------------------Dictionary Comprehensions---------------------
def demonstrate_dictionary_comprehensions():
    prices = {'Keyboard': 79.99, 'Mouse': 24.99, 'Monitor': 199.99}

    sale_prices = {item: price * 0.9 for item, price in prices.items()}
    print(sale_prices)

    expensive = {item: price for item, price in prices.items() if price > 50}
    print(expensive)


##---------------------Set Methods---------------------
def demonstrate_set_methods():
    letters = set('abc')   #each character becomes an item
    print(letters)

    colors = set()
    colors.add('Red')
    colors.update(['Blue', 'Green'])
    print(colors)
    print(len(colors))

    colors.discard('Purple')   #no error if missing
    try:
        colors.remove('Purple')
    except KeyError:
        print('ERROR: remove fails when the item is missing')

    colors.remove('Red')
    for color in colors:
        print(color)

    if 'Blue' in colors:
        print('Blue is in the set')
    if 'Red' not in colors:
        print('Red is not in the set')

    colors.clear()
    print(colors)


##---------------------Set Operations---------------------
def demonstrate_set_operations():
    monday = set(['Ted', 'Will', 'Matt'])
    tuesday = set(['Matt', 'Julie'])

    print(monday.union(tuesday))
    print(monday | tuesday)

    print(monday.intersection(tuesday))
    print(monday & tuesday)

    print(monday.difference(tuesday))
    print(monday - tuesday)

    print(monday.symmetric_difference(tuesday))
    print(monday ^ tuesday)

    managers = set(['Matt'])
    print(managers.issubset(monday))
    print(managers <= monday)
    print(monday.issuperset(managers))
    print(monday >= managers)




###---------------------------------------------------------------Chapter 10---------------------------------------------------------------
##---------------------Classes, __init__, and Hidden Attributes---------------------
class Product:
    def __init__(self, name, price, quantity):
        self.name = name                #public attribute
        self.__price = price            #hidden attribute (two underscores)
        self.__quantity = quantity

##---------------------Accessor and Mutator Methods---------------------
    def get_price(self):
        return self.__price

    def set_price(self, price):
        if price > 0:
            self.__price = price
        else:
            print('ERROR: price must be greater than 0')

    def get_quantity(self):
        return self.__quantity

##---------------------Methods That Do Work---------------------
    def restock(self, amount):
        if amount > 0:
            self.__quantity += amount
        else:
            print('ERROR: restock amount must be greater than 0')

    def sell(self, amount):
        if amount <= 0:
            print('ERROR: sale amount must be greater than 0')
        elif amount <= self.__quantity:
            self.__quantity -= amount
            print(f'Sold {amount} {self.name}. Sale total: ${self.get_sale_total(amount):,.2f}')
        else:
            print(f'ERROR: only {self.__quantity} {self.name} in stock')

    def get_sale_total(self, amount):
        return amount * self.__price

    def get_inventory_value(self):
        return self.__price * self.__quantity

##---------------------The __str__ Method---------------------
    def __str__(self):
        return f'{self.name}: ${self.__price:,.2f}, {self.__quantity} in stock'


##---------------------Creating and Using Objects---------------------
def demonstrate_product_object():
    keyboard = Product('Keyboard', 79.99, 10)
    print(keyboard)             #uses __str__
    print(keyboard.name)        #public attribute
    print(keyboard.get_price()) #hidden attribute through an accessor

    keyboard.set_price(69.99)
    keyboard.set_price(-5)      #rejected by the mutator
    keyboard.restock(5)
    keyboard.sell(3)            #sell calls get_sale_total with self
    keyboard.sell(50)
    print(keyboard)


##---------------------Passing Objects to Functions and Lists of Objects---------------------
def show_inventory_value(product):
    print(f'{product.name} inventory value: ${product.get_inventory_value():,.2f}')

def demonstrate_object_list():
    inventory = [Product('Mouse', 24.99, 30),
                 Product('Monitor', 199.99, 4),
                 Product('Webcam', 49.99, 12)]

    total = 0.0
    for product in inventory:
        show_inventory_value(product)
        total += product.get_inventory_value()
    print(f'Total inventory value: ${total:,.2f}')




###---------------------------------------------------------------Main---------------------------------------------------------------
def main():
    #Chapter 2
    demonstrate_basic_print()
    demonstrate_escape_characters()
    calculate_pizza_total()
    record_inventory()
    demonstrate_math_operators()
    calculate_sales_tax()
    demonstrate_concatenation()
    demonstrate_fstrings()

    #Chapter 3
    demonstrate_reorder_alerts()
    demonstrate_commissions()
    sort_two_names_alphabetically("april","julie")
    sort_three_names_alphabetically("Julie", "April", "Bob")
    demonstrate_commission_tier()
    demonstrate_logical_operators()
    demonstrate_boolean_variable()

    #Chapter 4
    calculate_commissions_loop()
    check_temperature_loop()
    demonstrate_while_loop()
    demonstrate_for_lists()
    demonstrate_for_ranges()
    demonstrate_for_range_single()
    demonstrate_for_range_double()
    demonstrate_for_range_triple()
    convert_kph_to_mph()
    count_down_from_five()
    demonstrate_accumulator()
    demonstrate_augmented_operators()
    demonstrate_sentinel()
    score = get_validated_score()
    print(f"Validated score: {score}")
    demonstrate_nested_matrix()
    #simulated_clock()   #Not called: prints 86,400 lines

    #Chapter 5
    message()
    greet_user()
    demonstrate_show_double()
    demonstrate_show_sum()
    demonstrate_keyword_arguments()
    add_call()
    add_call()
    demonstrate_random_numbers()
    draw_seeded_card()
    check_even_or_odd()
    demonstrate_none_check()
    demonstrate_basic_arithmetic()
    demonstrate_powers_and_logs()
    demonstrate_additional_math()
    show_math_constants()

    #Scientific Calculator
    run_scientific_calculator()

    #Grade Report (Short Test)
    run_grade_report()

    #Chapter 6
    write_colors()
    append_colors()
    read_colors()
    read_with_while()
    read_with_for()
    save_pets()
    display_pets()
    update_pet_Age()
    display_pets()
    list_csv_files("0_input")
    percent = get_percent()
    print(f"Percent chosen: {percent}")
    read_whole_file()
    write_sales()
    total_sales()
    delete_pet()
    display_pets()
    show_raw_path()
    divide_numbers(10, 4)
    divide_numbers(10, 0)
    write_scores_file()
    total_scores('scores.txt')
    total_scores('missing_scores.txt')
    catch_any_error()
    show_error_message()
    convert_with_else_finally('42.5')
    convert_with_else_finally('abc')

    #Chapter 7
    demonstrate_list_creation()
    demonstrate_list_indexing()
    demonstrate_list_concatenation()
    demonstrate_list_functions()
    search_inventory('Mouse')
    search_inventory('Webcam')
    demonstrate_list_slicing()
    demonstrate_list_methods()
    demonstrate_list_copying()
    demonstrate_list_comprehensions()
    save_and_load_cities()
    demonstrate_random_list_picks()
    demonstrate_two_dimensional_list()
    demonstrate_tuples()

    #Chapter 8
    print(parse_csv_line("  Kayla , 12345 , A  \n"))
    demonstrate_string_indexing()
    demonstrate_string_operators()
    demonstrate_string_slicing()
    check_email('logan@example.com')
    test_string('Python3')
    test_string('ABC')
    test_string('   ')
    demonstrate_case_methods()
    demonstrate_strip_methods()
    demonstrate_search_and_replace()
    demonstrate_split()
    demonstrate_string_immutability()

    #Chapter 9
    demonstrate_dictionary_creation()
    demonstrate_set_creation()
    print(count_values(['red', 'blue', 'red', 'green', 'red']))
    demonstrate_dictionary_operations()
    demonstrate_dictionary_loops()
    demonstrate_dictionary_methods()
    demonstrate_dictionary_comprehensions()
    demonstrate_set_methods()
    demonstrate_set_operations()

    #Chapter 10
    demonstrate_product_object()
    demonstrate_object_list()


if __name__ == '__main__':
    try:
        main()
    except EOFError:
        print("\nInput ended before the program finished.")
