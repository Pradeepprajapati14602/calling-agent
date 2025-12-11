"""
IVR Call System - Language selection during the call
Caller presses a number to select language
"""
import os
import json
from twilio.rest import Client
from colorama import init, Fore, Style
from dotenv import load_dotenv

load_dotenv()
init(autoreset=True)

# Get credentials
ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')
NGROK_URL = os.getenv('NGROK_URL', '')

def load_scenarios():
    """Load scenarios from JSON file"""
    try:
        with open('examples/scenarios.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('scenarios', [])
    except Exception as e:
        print(f"{Fore.RED}Error loading scenarios: {e}")
        return []

def create_language_menu_twiml():
    """Create TwiML with language selection menu"""
    twiml = """<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Say language="hi-IN" voice="woman">
        Namaste! Apni bhasha chunne ke liye button dabayein.
    </Say>
    <Pause length="1"/>
    <Say language="hi-IN" voice="woman">
        Hinglish ke liye 1 dabayein.
    </Say>
    <Say language="en-IN" voice="woman">
        Press 2 for English.
    </Say>
    <Say language="ta-IN" voice="woman">
        Tamil-ku 3 azhutthavum.
    </Say>
    <Say language="kn-IN" voice="woman">
        Kannada-ge 4 anutti.
    </Say>
    <Pause length="2"/>
    <Say language="hi-IN" voice="woman">
        Kripya 1, 2, 3, ya 4 dabayein.
    </Say>
    <Pause length="5"/>
    <Say language="hi-IN" voice="woman">
        Koi input nahi mila. Default Hinglish mein continue kar rahe hain.
    </Say>
    <Pause length="1"/>
    <Say language="hi-IN" voice="woman">
        Aapki appointment ki reminder hai. Dhanyavaad aur namaste!
    </Say>
</Response>"""
    return twiml

def create_simple_message_twiml(scenario, language='hi-IN'):
    """Create simple TwiML message for selected language"""
    context = scenario.get('context_json', {})
    purpose = scenario.get('call_purpose', 'General inquiry')
    customer_name = context.get('customer_name', 'Customer')
    
    # Language-specific messages
    if language == 'hi-IN':
        # Hinglish
        if 'appointment' in purpose.lower():
            date = context.get('appointment_date', 'soon')
            service = context.get('service', 'appointment')
            message = f"Namaste {customer_name}! Aapki {service} appointment {date} ko hai. Kya aap confirm kar sakte hain?"
            closing = "Dhanyavaad! Aapka din shubh rahe."
        
        elif 'payment' in purpose.lower():
            amount = context.get('amount', '0')
            due_date = context.get('due_date', 'soon')
            message = f"Namaste {customer_name}! Aapka payment reminder. Amount {amount} rupees, due date {due_date}."
            closing = "Kripya jaldi payment kar dijiye. Dhanyavaad!"
        
        else:
            message = f"Namaste {customer_name}! Aapki call reminder hai."
            closing = "Dhanyavaad aur namaste!"
    
    elif language == 'en-IN':
        # English
        if 'appointment' in purpose.lower():
            date = context.get('appointment_date', 'soon')
            service = context.get('service', 'appointment')
            message = f"Hello {customer_name}! Your {service} appointment is on {date}."
            closing = "Thank you and have a great day!"
        
        elif 'payment' in purpose.lower():
            amount = context.get('amount', '0')
            due_date = context.get('due_date', 'soon')
            message = f"Hello {customer_name}! Payment reminder. Amount {amount} rupees is due on {due_date}."
            closing = "Please make the payment soon. Thank you!"
        
        else:
            message = f"Hello {customer_name}! This is your call reminder."
            closing = "Thank you!"
    
    elif language == 'ta-IN':
        # Tamil
        message = f"Vanakkam {customer_name}! Ungal appointment reminder."
        closing = "Nandri! Nallavazhthukal!"
    
    elif language == 'kn-IN':
        # Kannada
        message = f"Namaskara {customer_name}! Nimma appointment reminder."
        closing = "Dhanyavadagalu!"
    
    else:
        message = f"Hello {customer_name}!"
        closing = "Thank you!"
    
    twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Say language="{language}" voice="woman">
        {message}
    </Say>
    <Pause length="2"/>
    <Say language="{language}" voice="woman">
        {closing}
    </Say>
</Response>"""
    
    return twiml

def make_call_with_language_menu(to_number, scenario):
    """Make call with language selection menu"""
    try:
        client = Client(ACCOUNT_SID, AUTH_TOKEN)
        
        # Create TwiML with language menu
        twiml = create_language_menu_twiml()
        
        # Make the call
        call = client.calls.create(
            to=to_number,
            from_=TWILIO_NUMBER,
            twiml=twiml
        )
        
        return call
    
    except Exception as e:
        print(f"{Fore.RED}Error: {e}")
        return None

def main():
    """Main function"""
    print(f"\n{Fore.CYAN}{Style.BRIGHT}{'='*70}")
    print(f"{Fore.CYAN}{Style.BRIGHT}📞 IVR CALLING SYSTEM - Language Selection on Call")
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}\n")
    
    if not all([ACCOUNT_SID, AUTH_TOKEN, TWILIO_NUMBER]):
        print(f"{Fore.RED}✗ Twilio credentials missing!")
        print(f"{Fore.YELLOW}Check .env file\n")
        return
    
    # Load scenarios
    scenarios = load_scenarios()
    
    if not scenarios:
        print(f"{Fore.RED}No scenarios found!")
        return
    
    print(f"{Fore.GREEN}✓ Loaded {len(scenarios)} scenarios\n")
    
    # Display scenarios
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}")
    print(f"{Fore.CYAN}{Style.BRIGHT}📋 AVAILABLE SCENARIOS")
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}\n")
    
    for i, scenario in enumerate(scenarios, 1):
        context = scenario.get('context_json', {})
        name = context.get('customer_name', 'Unknown')
        phone = context.get('phone', 'N/A')
        purpose = scenario.get('call_purpose', 'N/A')
        
        print(f"{Fore.CYAN}{i}. {Fore.GREEN}{name}")
        print(f"{Fore.WHITE}   Phone: {phone}")
        print(f"{Fore.WHITE}   Purpose: {purpose}\n")
    
    print(f"{Fore.CYAN}{len(scenarios) + 1}. {Fore.YELLOW}Custom call")
    print(f"{Fore.CYAN}{len(scenarios) + 2}. {Fore.RED}Exit\n")
    
    # Get choice
    try:
        choice = int(input(f"{Fore.YELLOW}Select scenario (1-{len(scenarios) + 2}): {Fore.WHITE}"))
        
        if choice == len(scenarios) + 2:
            print(f"\n{Fore.GREEN}Goodbye!\n")
            return
        
        if choice == len(scenarios) + 1:
            # Custom call
            print(f"\n{Fore.CYAN}Custom Call:\n")
            to_number = input(f"{Fore.YELLOW}Enter phone number (+91XXXXXXXXXX): {Fore.WHITE}").strip()
            name = input(f"{Fore.YELLOW}Enter name: {Fore.WHITE}").strip()
            
            if not to_number.startswith("+"):
                to_number = "+91" + to_number.replace(" ", "").replace("-", "")
            
            # Create simple scenario
            scenario = {
                "language_style": "simple Hinglish",
                "call_purpose": "General inquiry",
                "context_json": {
                    "customer_name": name,
                    "phone": to_number
                }
            }
        
        elif 1 <= choice <= len(scenarios):
            scenario = scenarios[choice - 1]
            to_number = scenario.get('context_json', {}).get('phone', '')
            
            if not to_number:
                print(f"{Fore.RED}No phone number in scenario!")
                return
        
        else:
            print(f"{Fore.RED}Invalid choice!")
            return
        
        # Make the call
        print(f"\n{Fore.CYAN}Initiating call with language menu...")
        print(f"{Fore.YELLOW}📱 Caller will hear language options and can press:")
        print(f"{Fore.WHITE}   1 = Hinglish")
        print(f"{Fore.WHITE}   2 = English")
        print(f"{Fore.WHITE}   3 = Tamil")
        print(f"{Fore.WHITE}   4 = Kannada\n")
        
        call = make_call_with_language_menu(to_number, scenario)
        
        if call:
            print(f"\n{Fore.GREEN}{Style.BRIGHT}✓✓✓ CALL INITIATED! ✓✓✓\n")
            print(f"{Fore.CYAN}Call SID: {Fore.YELLOW}{call.sid}")
            print(f"{Fore.CYAN}Status: {Fore.GREEN}{call.status}")
            print(f"{Fore.CYAN}To: {Fore.GREEN}{to_number}")
            print(f"\n{Fore.YELLOW}📱 Phone is ringing...")
            print(f"{Fore.WHITE}AI will ask caller to select language!\n")
            print(f"{Fore.YELLOW}Note: {Fore.WHITE}Full IVR with dynamic responses requires a webhook server.")
            print(f"{Fore.WHITE}This demo plays the language menu as a basic example.\n")
        else:
            print(f"\n{Fore.RED}Failed to initiate call!\n")
    
    except ValueError:
        print(f"\n{Fore.RED}Invalid input!\n")
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Cancelled!\n")

if __name__ == "__main__":
    main()
    input(f"{Fore.CYAN}Press Enter to exit...")
