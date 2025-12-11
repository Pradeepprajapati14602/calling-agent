"""
Real Estate Calling System - Uses real_estate_scenarios.json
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
    """Load real estate scenarios from JSON file"""
    try:
        with open('examples/real_estate_scenarios.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('scenarios', [])
    except Exception as e:
        print(f"{Fore.RED}Error loading scenarios: {e}")
        return []

def create_language_menu_twiml():
    """Create IVR menu for language selection"""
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
    <Pause length="3"/>
    <Say language="hi-IN" voice="woman">
        Kripya 1, 2, 3, ya 4 dabayein.
    </Say>
    <Pause length="5"/>
    <Say language="hi-IN" voice="woman">
        Koi input nahi mila. Default Hinglish mein continue kar rahe hain.
    </Say>
    <Pause length="1"/>
    <Say language="hi-IN" voice="woman">
        Aapki property se related important call hai. Dhanyavaad aur namaste!
    </Say>
</Response>"""
    return twiml

def create_twiml_from_scenario(scenario, selected_language='hi-IN'):
    """Create TwiML from real estate scenario"""
    context = scenario.get('context_json', {})
    purpose = scenario.get('call_purpose', '')
    customer_name = context.get('customer_name', 'Customer')
    
    # Language mapping
    lang_map = {
        'hi-IN': 'woman',
        'en-IN': 'woman',
        'ta-IN': 'woman',
        'kn-IN': 'woman'
    }
    
    voice = lang_map.get(selected_language, 'woman')
    
    # Create messages based on scenario and language
    if selected_language == 'hi-IN':
        # Hinglish
        if 'site visit' in purpose.lower():
            location = context.get('location', '')
            visit_date = context.get('visit_date', '')
            property_type = context.get('property_type', '')
            message = f"Namaste {customer_name}! Main {context.get('agent_name', 'agent')} bol rahi hoon. Aapki {property_type} ki site visit {visit_date} ko {location} mein scheduled hai. Kya aap confirm kar sakte hain?"
            closing = "Dhanyavaad! Property dekhne ke liye milte hain."
        
        elif 'emi' in purpose.lower() or 'payment' in purpose.lower():
            amount = context.get('emi_amount', context.get('maintenance_amount', '0'))
            due_date = context.get('due_date', '')
            message = f"Namaste {customer_name}! Aapka EMI payment reminder hai. Amount {amount} rupees, due date {due_date} hai. Kripya time par payment kar dijiye."
            closing = "Dhanyavaad aur delay se bachne ke liye time par payment karein!"
        
        elif 'documentation' in purpose.lower() or 'registration' in purpose.lower():
            registration_date = context.get('registration_date', '')
            location = context.get('location', '')
            message = f"Namaste {customer_name}! {location} ki property registration {registration_date} ko hai. Kripya apne documents ready rakhein."
            closing = "Documents ki list SMS kar di jayegi. Dhanyavaad!"
        
        elif 'handover' in purpose.lower():
            handover_date = context.get('handover_date', '')
            flat_number = context.get('flat_number', '')
            message = f"Namaste {customer_name}! Aapki flat {flat_number} ki handover {handover_date} ko scheduled hai. Keys mil jayengi."
            closing = "Congratulations aur apne naye ghar mein swagat hai!"
        
        elif 'renewal' in purpose.lower():
            current_rent = context.get('current_rent', '0')
            new_rent = context.get('new_rent', '0')
            message = f"Namaste {customer_name}! Aapka rental agreement renewal ka time aa gaya hai. Naya rent {new_rent} rupees hoga."
            closing = "Agreement papers tayar kar diye jayenge. Dhanyavaad!"
        
        elif 'tax' in purpose.lower():
            tax_amount = context.get('tax_amount', '0')
            due_date = context.get('due_date', '')
            discount = context.get('discount_available', '')
            message = f"Namaste {customer_name}! Property tax payment reminder hai. Amount {tax_amount} rupees, due date {due_date}. {discount}"
            closing = "Time par payment karein aur penalty se bachein. Dhanyavaad!"
        
        elif 'launch' in purpose.lower():
            project_name = context.get('project_name', '')
            launch_date = context.get('launch_date', '')
            location = context.get('location', '')
            message = f"Namaste {customer_name}! {project_name} ka grand launch {launch_date} ko {location} mein hai. Aap specially invited hain!"
            closing = "Pre-booking ke liye special offers hain. Zaroor aayein!"
        
        elif 'valuation' in purpose.lower():
            valuation_date = context.get('valuation_date', '')
            bank_name = context.get('bank_name', '')
            message = f"Namaste {customer_name}! Aapki property ki valuation {valuation_date} ko {bank_name} ke liye scheduled hai. Kripya ghar par rahein."
            closing = "Valuer aapko call karke aayega. Dhanyavaad!"
        
        elif 'investment' in purpose.lower():
            property_type = context.get('property_type', '')
            location = context.get('location', '')
            price = context.get('price', '')
            message = f"Namaste {customer_name}! {location} mein {property_type} investment opportunity hai. Price {price}, excellent returns!"
            closing = "Details discuss karne ke liye meeting schedule karein. Dhanyavaad!"
        
        else:
            message = f"Namaste {customer_name}! Main aapki property se related call kar rahi hoon."
            closing = "Dhanyavaad! Aapka din shubh rahe."
    
    elif selected_language == 'en-IN':
        # English
        if 'site visit' in purpose.lower():
            location = context.get('location', '')
            visit_date = context.get('visit_date', '')
            property_type = context.get('property_type', '')
            message = f"Hello {customer_name}! This is {context.get('agent_name', 'agent')} calling. Your site visit for {property_type} is scheduled on {visit_date} at {location}. Can you please confirm?"
            closing = "Thank you! Looking forward to showing you the property."
        
        elif 'emi' in purpose.lower() or 'payment' in purpose.lower():
            amount = context.get('emi_amount', context.get('maintenance_amount', '0'))
            due_date = context.get('due_date', '')
            message = f"Hello {customer_name}! This is a payment reminder. Amount {amount} rupees is due on {due_date}. Please make the payment on time."
            closing = "Thank you and avoid late payment charges!"
        
        else:
            message = f"Hello {customer_name}! This is regarding your property."
            closing = "Thank you and have a great day!"
    
    else:
        # Default Hinglish
        message = f"Namaste {customer_name}! Aapki property se related important call hai."
        closing = "Dhanyavaad!"
    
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
    print(f"{Fore.CYAN}{Style.BRIGHT}🏠 REAL ESTATE CALLING SYSTEM")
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
    
    print(f"{Fore.GREEN}✓ Loaded {len(scenarios)} real estate scenarios\n")
    
    # Display scenarios
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}")
    print(f"{Fore.CYAN}{Style.BRIGHT}�️ REAL ESTATE SCENARIOS")
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}\n")
    
    print(f"{Fore.YELLOW}📱 Caller will hear language menu and can select:")
    print(f"{Fore.WHITE}   Press 1 = Hinglish")
    print(f"{Fore.WHITE}   Press 2 = English")
    print(f"{Fore.WHITE}   Press 3 = Tamil")
    print(f"{Fore.WHITE}   Press 4 = Kannada\n")
    
    for i, scenario in enumerate(scenarios, 1):
        context = scenario.get('context_json', {})
        name = context.get('customer_name', 'Unknown')
        phone = context.get('phone', 'N/A')
        purpose = scenario.get('call_purpose', 'N/A')
        
        print(f"{Fore.CYAN}{i}. {Fore.GREEN}{name}")
        print(f"{Fore.WHITE}   Phone: {phone}")
        print(f"{Fore.WHITE}   Purpose: {purpose}")
        
        # Show key property details
        if 'location' in context:
            print(f"{Fore.YELLOW}   📍 {context['location']}")
        if 'property_type' in context:
            print(f"{Fore.YELLOW}   🏠 {context['property_type']}")
        print()
    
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
                "call_purpose": "General property inquiry",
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
        
        # Make the call with language menu
        print(f"\n{Fore.CYAN}Initiating real estate call with language menu...")
        print(f"{Fore.YELLOW}📱 Caller will be asked to select language on the call!\n")
        
        call = make_call_with_language_menu(to_number, scenario)
        
        if call:
            print(f"\n{Fore.GREEN}{Style.BRIGHT}✓✓✓ CALL INITIATED! ✓✓✓\n")
            print(f"{Fore.CYAN}Call SID: {Fore.YELLOW}{call.sid}")
            print(f"{Fore.CYAN}Status: {Fore.GREEN}{call.status}")
            print(f"{Fore.CYAN}To: {Fore.GREEN}{to_number}")
            print(f"\n{Fore.YELLOW}📱 Phone is ringing...")
            print(f"{Fore.WHITE}Caller will hear language options (1=Hinglish, 2=English, 3=Tamil, 4=Kannada)!")
            print(f"{Fore.YELLOW}Note: {Fore.WHITE}This is a basic IVR demo with language menu.\n")
        else:
            print(f"\n{Fore.RED}Failed to initiate call!\n")
    
    except ValueError:
        print(f"\n{Fore.RED}Invalid input!\n")
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Cancelled!\n")

if __name__ == "__main__":
    main()
    input(f"{Fore.CYAN}Press Enter to exit...")
