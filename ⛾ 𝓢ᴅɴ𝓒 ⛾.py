import random
import time
import re  
import sys  

cache = {}  # Dictionary to store results by cleaned phone number

def validate_phone_number(number):
    """Validates if the number has an area code or country code (+55)."""

    cleaned_number = re.sub(r'[^\d+]', '', number.strip())

    if cleaned_number.startswith('+55'):
        if len(cleaned_number) >= 13:
            return True
    elif len(cleaned_number) >= 10:  
        return True
    return False

def generate_response():
    """Generates and returns a random CPF, CNPJ, and address (as simple strings)."""

    cpf = ''.join(str(random.randint(0, 9)) for _ in range(11))
    formatted_cpf = f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"

    cnpj = ''.join(str(random.randint(0, 9)) for _ in range(14))
    formatted_cnpj = f"{cnpj[:2]}.{cnpj[2:5]}.{cnpj[5:8]}/{cnpj[8:12]}-{cnpj[12:]}"

    address = ''.join(str(random.randint(0, 9)) for _ in range(8))
    formatted_address = f"{address[:5]}-{address[5:]}"

    return {
        "CPF": formatted_cpf,
        "CNPJ": formatted_cnpj,
        "Address (ZIP Code)": formatted_address
    }

def loading_animation(duration_seconds=8, message="Consulting data..."):
    """Displays a spinner animation during the wait time."""
    spinner = ['|', '/', '-', '\\']
    for i in range(duration_seconds * 2):  

        sys.stdout.write(f"\r{message} {spinner[i % 4]}")
        sys.stdout.flush()
        time.sleep(0.5) 
    sys.stdout.write("\r" + " " * (len(message) + 2) + "\r")  

loading_animation(10, "ִֶָ⛾ 𝓢ᴅɴ𝓒 ⛾")
print("="  * 50 ) 
time.sleep(0.10)
print("         ⛾ 𝓢ᴅɴ𝓒 ⛾")
print("=" * 50 )
loading_animation(8, "ִֶָ𓂃 ࣪˖ ִֶָ🐇་༘࿐...")
print("𝐖𝐄𝐋𝐂𝐎𝐌𝐄 to the 𝐂𝐎𝐍𝐒𝐔𝐋𝐓𝐀𝐓𝐈𝐎𝐍 𝐒𝐘𝐒𝐓𝐄𝐌♘♘♘!")
print("- CPF (Individual Taxpayer ID)")
print("- CNPJ (National Registry of Legal Entities)")
print("- Address (Simple ZIP Code)")
print("Enter a number to start. Example: 11987654321 or +5511987654321")
print("=" * 50)

while True:

    entered_number = input("Enter a number: ")
    cleaned_number = re.sub(r'[^\d+]', '', entered_number.strip())
    print(f"You entered: {entered_number}")


    if not validate_phone_number(entered_number):
        print("The number is not valid (does not have a valid area code or country code).")
    else:
        if cleaned_number in cache:
            results = cache[cleaned_number]
        else:
            results = generate_response()
            cache[cleaned_number] = results

        loading_animation(8, "𓂃 ࣪˖ ִֶָ🐇་༘࿐......")

        print("\nGenerated results:")
        for key, value in results.items():
            print(f"{key}: {value}")

    while True:
        option = input("\nDo you want to consult another number? (y/n): ").strip().lower()
        if option in ['y', 'yes']:
            print("\n" + "=" * 50) 
            loading_animation(8, "𓂃 ࣪˖ ִֶָ🐇་༘࿐......")
            break  
        elif option in ['n', 'no']:
            loading_animation(8, "𓂃 ࣪˖ ִֶָ🐇་༘࿐......")
            print("Thank you for using the system! Goodbye.")
            exit()  
        else:
            print("Invalid option. Type 'y' for yes or 'n' for no.")
