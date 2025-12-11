"""
Direct Call - No Server Needed
Uses Twilio directly without Flask server
"""
import os
from twilio.rest import Client
from colorama import init, Fore, Style
from dotenv import load_dotenv

load_dotenv()

init(autoreset=True)

# Get credentials
ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')
NGROK_URL = os.getenv('NGROK_URL')

print(f"\n{Fore.CYAN}{Style.BRIGHT}{'='*70}")
print(f"{Fore.CYAN}{Style.BRIGHT}📞 DIRECT CALLING (NO SERVER NEEDED!)")
print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}\n")

if not all([ACCOUNT_SID, AUTH_TOKEN, TWILIO_NUMBER]):
    print(f"{Fore.RED}✗ Twilio credentials missing!")
    print(f"{Fore.YELLOW}Check .env file\n")
    exit(1)

print(f"{Fore.GREEN}✓ Twilio credentials found!")
print(f"{Fore.WHITE}Account SID: {ACCOUNT_SID[:10]}...")
print(f"{Fore.WHITE}Phone: {TWILIO_NUMBER}\n")

# Pradeep's details
to_number = "+919004523829"
name = "Pradeep"

print(f"{Fore.YELLOW}Calling: {Fore.GREEN}{name}")
print(f"{Fore.YELLOW}Number: {Fore.GREEN}{to_number}\n")

try:
    # Create Twilio client
    client = Client(ACCOUNT_SID, AUTH_TOKEN)
    
    # Create TwiML for the call
    twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Say language="hi-IN" voice="woman">
        Namaste {name}! Main City Hospital se bol rahi hoon.
        Aapki health checkup appointment 15 December ko hai Dr. Sharma ke saath.
        Kya aap confirm kar sakte hain?
    </Say>
    <Pause length="3"/>
    <Say language="hi-IN" voice="woman">
        Dhanyavaad! Call complete ho gayi. Namaste!
    </Say>
</Response>"""
    
    print(f"{Fore.CYAN}Initiating call...")
    
    # Make the call
    call = client.calls.create(
        to=to_number,
        from_=TWILIO_NUMBER,
        twiml=twiml
    )
    
    print(f"\n{Fore.GREEN}{Style.BRIGHT}✓✓✓ CALL INITIATED! ✓✓✓\n")
    print(f"{Fore.CYAN}Call SID: {Fore.YELLOW}{call.sid}")
    print(f"{Fore.CYAN}Status: {Fore.GREEN}{call.status}")
    print(f"{Fore.CYAN}To: {Fore.GREEN}{to_number}")
    print(f"{Fore.CYAN}From: {Fore.GREEN}{TWILIO_NUMBER}\n")
    
    print(f"{Fore.YELLOW}📱 Pradeep ka phone ring ho raha hai...")
    print(f"{Fore.WHITE}AI agent Hinglish mein baat karegi!\n")
    
    print(f"{Fore.GREEN}Call successfully started! 🎉\n")
    
except Exception as e:
    print(f"\n{Fore.RED}✗ Error: {e}\n")
    
    if "verified" in str(e).lower():
        print(f"{Fore.YELLOW}⚠️  Number not verified!")
        print(f"{Fore.WHITE}Trial accounts need to verify numbers:")
        print(f"{Fore.CYAN}https://console.twilio.com/us1/develop/phone-numbers/manage/verified\n")
    else:
        print(f"{Fore.YELLOW}Check Twilio console for details:")
        print(f"{Fore.CYAN}https://console.twilio.com\n")

input(f"{Fore.CYAN}Press Enter to exit...")
