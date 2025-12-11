"""
UNIFIED AI CALLING SYSTEM
One script for all categories - Healthcare, E-commerce, Real Estate
User selects language during the call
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

def load_all_scenarios():
    """Load all scenarios from unified JSON file"""
    try:
        with open('examples/scenarios.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('categories', {})
    except Exception as e:
        print(f"{Fore.RED}Error loading scenarios: {e}")
        return {}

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
        Aapki important call hai. Dhanyavaad aur namaste!
    </Say>
</Response>"""
    return twiml

def create_twiml_message(scenario, category, selected_language='hi-IN'):
    """Create TwiML message based on category and scenario"""
    context = scenario.get('context_json', {})
    purpose = scenario.get('call_purpose', '')
    customer_name = context.get('customer_name', 'Customer')
    
    lang_map = {'hi-IN': 'woman', 'en-IN': 'woman', 'ta-IN': 'woman', 'kn-IN': 'woman'}
    voice = lang_map.get(selected_language, 'woman')
    
    # Hinglish messages
    if selected_language == 'hi-IN':
        if category == 'Healthcare':
            if 'appointment' in purpose.lower():
                date = context.get('appointment_date', 'soon')
                service = context.get('service', 'appointment')
                doctor = context.get('doctor_name', 'doctor')
                message = f"Namaste {customer_name}! Aapki {service} appointment {date} ko {doctor} ke saath hai. Kya aap confirm kar sakte hain?"
                closing = "Dhanyavaad! Time par aayein aur apne documents saath rakhein."
            
            elif 'insurance' in purpose.lower():
                policy = context.get('policy_number', '')
                expiry = context.get('expiry_date', '')
                message = f"Namaste {customer_name}! Aapki insurance policy {policy} ki verification ke liye call kar rahi hoon. Expiry date {expiry} hai."
                closing = "Apne documents ready rakhein. Dhanyavaad!"
            
            else:
                message = f"Namaste {customer_name}! Aapki health se related important call hai."
                closing = "Dhanyavaad aur swasth rahein!"
        
        elif category == 'E-commerce':
            if 'order' in purpose.lower():
                order_id = context.get('order_id', '')
                product = context.get('product', 'product')
                delivery = context.get('delivery_date', 'soon')
                message = f"Namaste {customer_name}! Aapka order {order_id} confirm ho gaya hai. {product} ki delivery {delivery} ko hogi."
                closing = "Shopping ke liye dhanyavaad! Hum jaldi deliver karenge."
            
            elif 'payment' in purpose.lower():
                amount = context.get('amount', '0')
                due_date = context.get('due_date', 'soon')
                message = f"Namaste {customer_name}! Aapka payment reminder. Amount {amount} rupees, due date {due_date} hai."
                closing = "Time par payment karein. Dhanyavaad!"
            
            elif 'feedback' in purpose.lower():
                service = context.get('service', 'service')
                message = f"Namaste {customer_name}! Aapki {service} ke baare mein feedback lena chahte hain. Kaisa raha experience?"
                closing = "Aapke feedback ke liye dhanyavaad!"
            
            else:
                message = f"Namaste {customer_name}! Aapke order se related call hai."
                closing = "Dhanyavaad aur happy shopping!"
        
        elif category == 'Real Estate':
            if 'site visit' in purpose.lower():
                location = context.get('location', '')
                visit_date = context.get('visit_date', '')
                property_type = context.get('property_type', '')
                agent = context.get('agent_name', 'agent')
                message = f"Namaste {customer_name}! Main {agent} bol rahi hoon. Aapki {property_type} ki site visit {visit_date} ko {location} mein scheduled hai."
                closing = "Property dekhne ke liye milte hain. Dhanyavaad!"
            
            elif 'emi' in purpose.lower() or 'loan' in purpose.lower():
                amount = context.get('emi_amount', '0')
                due_date = context.get('due_date', '')
                message = f"Namaste {customer_name}! Aapka home loan EMI payment reminder. Amount {amount} rupees, due date {due_date} hai."
                closing = "Time par payment karein. Dhanyavaad!"
            
            elif 'handover' in purpose.lower():
                flat = context.get('flat_number', '')
                handover_date = context.get('handover_date', '')
                message = f"Namaste {customer_name}! Aapki flat {flat} ki handover {handover_date} ko scheduled hai. Keys mil jayengi!"
                closing = "Congratulations! Apne naye ghar mein swagat hai!"
            
            elif 'launch' in purpose.lower():
                project = context.get('project_name', '')
                launch_date = context.get('launch_date', '')
                location = context.get('location', '')
                message = f"Namaste {customer_name}! {project} ka grand launch {launch_date} ko {location} mein hai. Aap specially invited hain!"
                closing = "Pre-booking offers ke liye zaroor aayein. Dhanyavaad!"
            
            elif 'tax' in purpose.lower():
                tax_amount = context.get('tax_amount', '0')
                due_date = context.get('due_date', '')
                message = f"Namaste {customer_name}! Property tax payment reminder. Amount {tax_amount} rupees, due date {due_date} hai."
                closing = "Time par payment karein aur penalty se bachein!"
            
            else:
                message = f"Namaste {customer_name}! Aapki property se related important call hai."
                closing = "Dhanyavaad!"
        
        else:
            message = f"Namaste {customer_name}! Aapke liye important call hai."
            closing = "Dhanyavaad aur namaste!"
    
    # English messages
    elif selected_language == 'en-IN':
        if category == 'Healthcare':
            if 'appointment' in purpose.lower():
                date = context.get('appointment_date', 'soon')
                service = context.get('service', 'appointment')
                doctor = context.get('doctor_name', 'doctor')
                message = f"Hello {customer_name}! Your {service} appointment is scheduled on {date} with {doctor}. Can you please confirm?"
                closing = "Thank you! Please arrive on time with your documents."
            else:
                message = f"Hello {customer_name}! This is an important call regarding your health."
                closing = "Thank you and stay healthy!"
        
        elif category == 'E-commerce':
            if 'order' in purpose.lower():
                order_id = context.get('order_id', '')
                product = context.get('product', 'product')
                delivery = context.get('delivery_date', 'soon')
                message = f"Hello {customer_name}! Your order {order_id} is confirmed. {product} will be delivered on {delivery}."
                closing = "Thank you for shopping with us!"
            elif 'payment' in purpose.lower():
                amount = context.get('amount', '0')
                due_date = context.get('due_date', 'soon')
                message = f"Hello {customer_name}! Payment reminder. Amount {amount} rupees is due on {due_date}."
                closing = "Please pay on time. Thank you!"
            else:
                message = f"Hello {customer_name}! This is regarding your order."
                closing = "Thank you and happy shopping!"
        
        elif category == 'Real Estate':
            if 'site visit' in purpose.lower():
                location = context.get('location', '')
                visit_date = context.get('visit_date', '')
                property_type = context.get('property_type', '')
                message = f"Hello {customer_name}! Your site visit for {property_type} is scheduled on {visit_date} at {location}."
                closing = "Looking forward to showing you the property!"
            else:
                message = f"Hello {customer_name}! This is regarding your property."
                closing = "Thank you!"
        
        else:
            message = f"Hello {customer_name}! This is an important call."
            closing = "Thank you!"
    
    # Tamil messages (basic)
    elif selected_language == 'ta-IN':
        message = f"Vanakkam {customer_name}! Ungal appointment reminder."
        closing = "Nandri! Nallavazhthukal!"
    
    # Kannada messages (basic)
    elif selected_language == 'kn-IN':
        message = f"Namaskara {customer_name}! Nimma appointment reminder."
        closing = "Dhanyavadagalu!"
    
    else:
        message = f"Hello {customer_name}!"
        closing = "Thank you!"
    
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

def make_call(to_number):
    """Make call with language menu"""
    try:
        client = Client(ACCOUNT_SID, AUTH_TOKEN)
        twiml = create_language_menu_twiml()
        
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
    print(f"{Fore.CYAN}{Style.BRIGHT}📞 UNIFIED AI CALLING SYSTEM")
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}\n")
    
    if not all([ACCOUNT_SID, AUTH_TOKEN, TWILIO_NUMBER]):
        print(f"{Fore.RED}✗ Twilio credentials missing!")
        print(f"{Fore.YELLOW}Check .env file\n")
        return
    
    # Load all scenarios
    categories = load_all_scenarios()
    
    if not categories:
        print(f"{Fore.RED}No scenarios found!")
        return
    
    # Count total scenarios
    total_scenarios = sum(len(scenarios) for scenarios in categories.values())
    print(f"{Fore.GREEN}✓ Loaded {total_scenarios} scenarios across {len(categories)} categories\n")
    
    # Language info
    print(f"{Fore.YELLOW}📱 Caller will hear language menu and can select:")
    print(f"{Fore.WHITE}   Press 1 = Hinglish")
    print(f"{Fore.WHITE}   Press 2 = English")
    print(f"{Fore.WHITE}   Press 3 = Tamil")
    print(f"{Fore.WHITE}   Press 4 = Kannada\n")
    
    # Display categories
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}")
    print(f"{Fore.CYAN}{Style.BRIGHT}📋 SELECT CATEGORY")
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}\n")
    
    category_list = list(categories.keys())
    for i, category in enumerate(category_list, 1):
        count = len(categories[category])
        icon = "🏥" if category == "healthcare" else "🛒" if category == "ecommerce" else "🏠"
        print(f"{Fore.CYAN}{i}. {icon} {Fore.GREEN}{category.upper():<15} {Fore.WHITE}({count} scenarios)")
    
    print(f"{Fore.CYAN}{len(category_list) + 1}. {Fore.YELLOW}View all scenarios")
    print(f"{Fore.CYAN}{len(category_list) + 2}. {Fore.RED}Exit\n")
    
    try:
        cat_choice = int(input(f"{Fore.YELLOW}Select category (1-{len(category_list) + 2}): {Fore.WHITE}"))
        
        if cat_choice == len(category_list) + 2:
            print(f"\n{Fore.GREEN}Goodbye!\n")
            return
        
        # Collect all scenarios to display
        all_scenarios = []
        
        if cat_choice == len(category_list) + 1:
            # View all
            for cat_name, scenarios in categories.items():
                for scenario in scenarios:
                    scenario['_category'] = cat_name
                    all_scenarios.append(scenario)
        elif 1 <= cat_choice <= len(category_list):
            # Selected category
            selected_cat = category_list[cat_choice - 1]
            for scenario in categories[selected_cat]:
                scenario['_category'] = selected_cat
                all_scenarios.append(scenario)
        else:
            print(f"{Fore.RED}Invalid choice!")
            return
        
        # Display scenarios
        print(f"\n{Fore.CYAN}{Style.BRIGHT}{'='*70}")
        print(f"{Fore.CYAN}{Style.BRIGHT}📞 AVAILABLE SCENARIOS")
        print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}\n")
        
        for i, scenario in enumerate(all_scenarios, 1):
            context = scenario.get('context_json', {})
            name = context.get('customer_name', 'Unknown')
            phone = context.get('phone', 'N/A')
            purpose = scenario.get('call_purpose', 'N/A')
            category = scenario.get('_category', '').upper()
            
            icon = "🏥" if 'health' in category.lower() else "🛒" if 'commerce' in category.lower() else "🏠"
            
            print(f"{Fore.CYAN}{i}. {icon} {Fore.GREEN}{name:<20} {Fore.YELLOW}[{category}]")
            print(f"{Fore.WHITE}   📱 {phone}")
            print(f"{Fore.WHITE}   📝 {purpose}")
            
            # Show key details
            if 'location' in context:
                print(f"{Fore.YELLOW}   📍 {context['location']}")
            if 'property_type' in context:
                print(f"{Fore.YELLOW}   🏠 {context['property_type']}")
            if 'order_id' in context:
                print(f"{Fore.YELLOW}   📦 Order: {context['order_id']}")
            if 'appointment_date' in context:
                print(f"{Fore.YELLOW}   📅 {context['appointment_date']}")
            print()
        
        print(f"{Fore.CYAN}{len(all_scenarios) + 1}. {Fore.YELLOW}Custom call")
        print(f"{Fore.CYAN}{len(all_scenarios) + 2}. {Fore.RED}Back\n")
        
        # Get scenario choice
        choice = int(input(f"{Fore.YELLOW}Select scenario (1-{len(all_scenarios) + 2}): {Fore.WHITE}"))
        
        if choice == len(all_scenarios) + 2:
            print(f"\n{Fore.YELLOW}Going back...\n")
            return
        
        if choice == len(all_scenarios) + 1:
            # Custom call
            print(f"\n{Fore.CYAN}Custom Call:\n")
            to_number = input(f"{Fore.YELLOW}Enter phone number (+91XXXXXXXXXX): {Fore.WHITE}").strip()
            name = input(f"{Fore.YELLOW}Enter name: {Fore.WHITE}").strip()
            
            if not to_number.startswith("+"):
                to_number = "+91" + to_number.replace(" ", "").replace("-", "")
        
        elif 1 <= choice <= len(all_scenarios):
            scenario = all_scenarios[choice - 1]
            to_number = scenario.get('context_json', {}).get('phone', '')
            name = scenario.get('context_json', {}).get('customer_name', 'Customer')
            
            if not to_number:
                print(f"{Fore.RED}No phone number in scenario!")
                return
        
        else:
            print(f"{Fore.RED}Invalid choice!")
            return
        
        # Make the call
        print(f"\n{Fore.CYAN}Initiating call with language menu...")
        print(f"{Fore.YELLOW}📱 {name} will be asked to select language!\n")
        
        call = make_call(to_number)
        
        if call:
            print(f"\n{Fore.GREEN}{Style.BRIGHT}✓✓✓ CALL INITIATED! ✓✓✓\n")
            print(f"{Fore.CYAN}Call SID: {Fore.YELLOW}{call.sid}")
            print(f"{Fore.CYAN}Status: {Fore.GREEN}{call.status}")
            print(f"{Fore.CYAN}To: {Fore.GREEN}{to_number}")
            print(f"{Fore.CYAN}Name: {Fore.GREEN}{name}")
            print(f"\n{Fore.YELLOW}📱 Phone is ringing...")
            print(f"{Fore.WHITE}Caller will hear:")
            print(f"{Fore.WHITE}  • Language selection menu (1-4)")
            print(f"{Fore.WHITE}  • Message in selected language")
            print(f"\n{Fore.GREEN}✓ Call successfully placed!\n")
        else:
            print(f"\n{Fore.RED}Failed to initiate call!\n")
    
    except ValueError:
        print(f"\n{Fore.RED}Invalid input!\n")
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Cancelled!\n")

if __name__ == "__main__":
    main()
    input(f"{Fore.CYAN}Press Enter to exit...")
