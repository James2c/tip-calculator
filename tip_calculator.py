def main():
    print("Welcome to the tip calculator!")
    try:
        bill = float(input("Enter the total bill amount: $"))
        tip_percent = float(input("Enter the desired tip percentage: ").replace("%", ""))
        people = int(input("Enter the number of people splitting the bill: "))

        if bill <= 0 or tip_percent <= 0 or people <= 0:
            print("Please enter positive values")

        tip = bill * (tip_percent / 100)
        bill_summary = bill + tip
        per_person = bill_summary / people


        print(f"Bill Total: ${bill_summary:.2f}")
        print(f"Per Person: ${per_person:.2f}")

    
    except ValueError:
        print("Invalid input. Please enter numeric values.")



if __name__ == "__main__":
    main()