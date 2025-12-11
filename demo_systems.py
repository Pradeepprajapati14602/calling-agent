"""
Quick Demo - Shows both calling methods
"""
from colorama import init, Fore, Style

init(autoreset=True)

print(f"\n{Fore.GREEN}{Style.BRIGHT}{'='*70}")
print(f"{Fore.GREEN}{Style.BRIGHT}   ✅ TWO CALLING SYSTEMS READY!")
print(f"{Fore.GREEN}{Style.BRIGHT}{'='*70}\n")

print(f"{Fore.CYAN}{Style.BRIGHT}METHOD 1: Direct Call (Simple & Fast) ⚡\n")
print(f"{Fore.YELLOW}Command:")
print(f"{Fore.WHITE}  python direct_call.py\n")
print(f"{Fore.GREEN}Features:")
print(f"{Fore.WHITE}  ✓ Single hardcoded call")
print(f"{Fore.WHITE}  ✓ Fastest execution")
print(f"{Fore.WHITE}  ✓ Good for testing")
print(f"{Fore.WHITE}  ✓ Currently calls: Pradeep (+91 9004523829)\n")

print(f"{Fore.MAGENTA}{'─'*70}\n")

print(f"{Fore.CYAN}{Style.BRIGHT}METHOD 2: Dynamic Call (Flexible) 🎯\n")
print(f"{Fore.YELLOW}Command:")
print(f"{Fore.WHITE}  python dynamic_call.py\n")
print(f"{Fore.GREEN}Features:")
print(f"{Fore.WHITE}  ✓ Uses scenarios.json")
print(f"{Fore.WHITE}  ✓ Multiple pre-configured scenarios")
print(f"{Fore.WHITE}  ✓ Custom call option")
print(f"{Fore.WHITE}  ✓ Dynamic message generation")
print(f"{Fore.WHITE}  ✓ 6 scenarios available:\n")

print(f"{Fore.CYAN}     1. {Fore.WHITE}Rahul - Appointment")
print(f"{Fore.CYAN}     2. {Fore.WHITE}Priya - Payment reminder")
print(f"{Fore.CYAN}     3. {Fore.WHITE}Amit - Feedback (English)")
print(f"{Fore.CYAN}     4. {Fore.WHITE}Sneha - Order confirmation")
print(f"{Fore.CYAN}     5. {Fore.WHITE}राज कुमार - Insurance (Hindi)")
print(f"{Fore.CYAN}     6. {Fore.WHITE}Pradeep - Health checkup")
print(f"{Fore.CYAN}     7. {Fore.WHITE}Custom - Any number\n")

print(f"{Fore.MAGENTA}{'='*70}")
print(f"{Fore.MAGENTA}{Style.BRIGHT}QUICK START:")
print(f"{Fore.MAGENTA}{'='*70}\n")

print(f"{Fore.YELLOW}For Quick Test:")
print(f"{Fore.CYAN}  python direct_call.py")
print(f"{Fore.WHITE}  → Calls Pradeep immediately\n")

print(f"{Fore.YELLOW}For Multiple Scenarios:")
print(f"{Fore.CYAN}  python dynamic_call.py")
print(f"{Fore.WHITE}  → Choose from 6 scenarios or custom\n")

print(f"{Fore.GREEN}{Style.BRIGHT}BOTH METHODS WORK! Choose what you need! 🎉\n")

print(f"{Fore.CYAN}Project Structure:")
print(f"{Fore.WHITE}├── {Fore.GREEN}direct_call.py {Fore.CYAN}← Quick single call")
print(f"{Fore.WHITE}├── {Fore.GREEN}dynamic_call.py {Fore.CYAN}← Multiple scenarios")
print(f"{Fore.WHITE}├── {Fore.YELLOW}.env {Fore.CYAN}← Twilio config")
print(f"{Fore.WHITE}├── agent/ {Fore.CYAN}← AI engine (for future)")
print(f"{Fore.WHITE}└── examples/scenarios.json {Fore.CYAN}← Dynamic scenarios\n")

print(f"{Fore.MAGENTA}Try them both! Simple and powerful! 🚀\n")
