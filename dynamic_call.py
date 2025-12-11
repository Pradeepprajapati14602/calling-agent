"""
Dynamic Call System - Uses scenarios.json
Make calls with different scenarios dynamically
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

def load_scenarios():
    """Load scenarios from JSON file"""
    try:
        with open('examples/scenarios.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('scenarios', [])
    except Exception as e:
        print(f"{Fore.RED}Error loading scenarios: {e}")
        return []

def create_twiml_from_scenario(scenario, selected_language='hi-IN'):
    """Create TwiML from scenario data"""
    context = scenario.get('context_json', {})
    language = scenario.get('language_style', 'simple Hinglish')
    purpose = scenario.get('call_purpose', 'General inquiry')
    
    customer_name = context.get('customer_name', 'Customer')
    
    # Language mapping
    lang_map = {
        'hi-IN': 'woman',      # Hindi/Hinglish
        'en-IN': 'woman',      # English
        'ta-IN': 'woman',      # Tamil
        'kn-IN': 'woman'       # Kannada
    }
    
    voice = lang_map.get(selected_language, 'woman')
    
    # Create messages based on selected language
    if selected_language == 'hi-IN':
        # Hinglish/Hindi
        if 'appointment' in purpose.lower():
            date = context.get('appointment_date', 'soon')
            service = context.get('service', 'appointment')
            message = f"Namaste {customer_name}! Aapki {service} appointment {date} ko hai. Kya aap confirm kar sakte hain?"
        
        elif 'payment' in purpose.lower():
            amount = context.get('amount', '0')
            due_date = context.get('due_date', 'soon')
            message = f"Namaste {customer_name}! Aapka payment reminder hai. Amount {amount} rupees, due date {due_date}. Kripya payment kar dijiye."
        
        elif 'order' in purpose.lower():
            order_id = context.get('order_id', 'unknown')
            delivery_date = context.get('delivery_date', 'soon')
            message = f"Namaste {customer_name}! Aapka order {order_id} confirm ho gaya hai. Delivery {delivery_date} ko hogi."
        
        else:
            message = f"Namaste {customer_name}! Main aapki madad ke liye phone kar rahi hoon."
        
        closing = "Dhanyavaad! Aapka din shubh rahe. Namaste!"
    
    elif selected_language == 'en-IN':
        # English
        if 'appointment' in purpose.lower():
            date = context.get('appointment_date', 'soon')
            service = context.get('service', 'appointment')
            message = f"Hello {customer_name}! Your {service} appointment is scheduled for {date}. Can you please confirm?"
        
        elif 'payment' in purpose.lower():
            amount = context.get('amount', '0')
            due_date = context.get('due_date', 'soon')
            message = f"Hello {customer_name}! This is a payment reminder. Amount {amount} rupees is due on {due_date}. Please make the payment."
        
        elif 'order' in purpose.lower():
            order_id = context.get('order_id', 'unknown')
            delivery_date = context.get('delivery_date', 'soon')
            message = f"Hello {customer_name}! Your order {order_id} has been confirmed. Delivery will be on {delivery_date}."
        
        else:
            message = f"Hello {customer_name}! I am calling to assist you."
        
        closing = "Thank you! Have a great day!"
    
    elif selected_language == 'ta-IN':
        # Tamil
        message = f"Vanakkam {customer_name}! Ungal appointment nimidham."
        closing = "Nandri! Nallavazhthukal!"
    
    elif selected_language == 'kn-IN':
        # Kannada
        message = f"Namaskara {customer_name}! Nimma appointment reminder."
        closing = "Dhanyavadagalu! Dina shubhavagali!"
    
    else:
        # Default Hinglish
        message = f"Namaste {customer_name}! Main aapki madad ke liye phone kar rahi hoon."
        closing = "Dhanyavaad! Namaste!"
    
    twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Say language="{selected_language}" voice="{voice}">
        {message}
    </Say>
    <Pause length="2"/>
    <Say language="{selected_language}" voice="{voice}">
        {closing}
    </Say>
</Response>"""
    
    return twiml

def make_call(to_number, scenario, selected_language='hi-IN'):
    """Make a call using Twilio"""
    try:
        client = Client(ACCOUNT_SID, AUTH_TOKEN)
        
        # Create TwiML with selected language
        twiml = create_twiml_from_scenario(scenario, selected_language)
        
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
    print(f"{Fore.CYAN}{Style.BRIGHT}📞 DYNAMIC CALLING SYSTEM")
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
    
    # Language selection
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}")
    print(f"{Fore.CYAN}{Style.BRIGHT}🌐 SELECT LANGUAGE")
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}\n")
    
    print(f"{Fore.GREEN}1. {Fore.WHITE}Hinglish (Hindi + English)")
    print(f"{Fore.GREEN}2. {Fore.WHITE}English")
    print(f"{Fore.GREEN}3. {Fore.WHITE}Tamil (தமிழ்)")
    print(f"{Fore.GREEN}4. {Fore.WHITE}Kannada (ಕನ್ನಡ)\n")
    
    language_map = {
        '1': ('hi-IN', 'Hinglish'),
        '2': ('en-IN', 'English'),
        '3': ('ta-IN', 'Tamil'),
        '4': ('kn-IN', 'Kannada')
    }
    
    try:
        lang_choice = input(f"{Fore.YELLOW}Enter language number (1-4) [Default: 1]: {Fore.WHITE}").strip()
        
        if not lang_choice:
            lang_choice = '1'
        
        if lang_choice not in language_map:
            print(f"{Fore.RED}Invalid choice! Using Hinglish.\n")
            lang_choice = '1'
        
        selected_language, lang_name = language_map[lang_choice]
        print(f"\n{Fore.GREEN}✓ Language selected: {Fore.CYAN}{lang_name}\n")
    
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Cancelled!\n")
        return
    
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
        print(f"{Fore.WHITE}   Purpose: {purpose}")
        print(f"{Fore.WHITE}   Language: {scenario.get('language_style', 'N/A')}\n")
    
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
        print(f"\n{Fore.CYAN}Initiating call...")
        
        call = make_call(to_number, scenario, selected_language)
        
        if call:
            print(f"\n{Fore.GREEN}{Style.BRIGHT}✓✓✓ CALL INITIATED! ✓✓✓\n")
            print(f"{Fore.CYAN}Call SID: {Fore.YELLOW}{call.sid}")
            print(f"{Fore.CYAN}Status: {Fore.GREEN}{call.status}")
            print(f"{Fore.CYAN}To: {Fore.GREEN}{to_number}")
            print(f"{Fore.CYAN}Language: {Fore.GREEN}{lang_name}")
            print(f"\n{Fore.YELLOW}📱 Phone is ringing...")
            print(f"{Fore.WHITE}AI agent will speak in {lang_name}!\n")
        else:
            print(f"\n{Fore.RED}Failed to initiate call!\n")
    
    except ValueError:
        print(f"\n{Fore.RED}Invalid input!\n")
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Cancelled!\n")

if __name__ == "__main__":
    main()
    input(f"{Fore.CYAN}Press Enter to exit...")
