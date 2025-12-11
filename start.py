"""
Quick Start Script
Run this to see all available options
"""

from colorama import init, Fore, Back, Style
import sys

init(autoreset=True)


def show_welcome():
    """Show welcome screen"""
    print("\n" * 2)
    print(f"{Back.CYAN}{Fore.BLACK}{Style.BRIGHT}" + "=" * 70)
    print(f"{Back.CYAN}{Fore.BLACK}{Style.BRIGHT}{'🎉 AI CALLING AGENT - COMPLETE SYSTEM 🎉':^70}")
    print(f"{Back.CYAN}{Fore.BLACK}{Style.BRIGHT}" + "=" * 70)
    print(Style.RESET_ALL)
    print()


def show_menu():
    """Show main menu"""
    print(f"{Fore.YELLOW}{Style.BRIGHT}What would you like to do?\n")
    
    print(f"{Fore.GREEN}{Style.BRIGHT}📞 INCOMING CALL EXPERIENCE (RECOMMENDED)")
    print(f"{Fore.WHITE}   1. Receive Incoming Calls - Realistic UI with ringing!")
    print(f"{Fore.CYAN}      • Ringing animation")
    print(f"{Fore.CYAN}      • Caller ID display")
    print(f"{Fore.CYAN}      • Accept/Reject options")
    print(f"{Fore.CYAN}      • Live call timer")
    print()
    
    print(f"{Fore.GREEN}{Style.BRIGHT}💬 INTERACTIVE MODES")
    print(f"{Fore.WHITE}   2. Interactive Chat - Choose scenario & chat")
    print(f"{Fore.WHITE}   3. Quick Demo - Pre-configured appointment call")
    print()
    
    print(f"{Fore.GREEN}{Style.BRIGHT}🧪 TESTING & EXAMPLES")
    print(f"{Fore.WHITE}   4. Run All Tests - Verify system works")
    print(f"{Fore.WHITE}   5. Appointment Example - Healthcare scenario")
    print(f"{Fore.WHITE}   6. Payment Example - Payment reminder")
    print()
    
    print(f"{Fore.GREEN}{Style.BRIGHT}📚 DOCUMENTATION")
    print(f"{Fore.WHITE}   7. Show Quick Start Guide")
    print(f"{Fore.WHITE}   8. Show All Documentation Files")
    print()
    
    print(f"{Fore.RED}   9. Exit")
    print()


def run_choice(choice):
    """Run selected option"""
    import subprocess
    import os
    
    if choice == "1":
        print(f"\n{Fore.GREEN}🚀 Launching Incoming Call Receiver...")
        print(f"{Fore.YELLOW}Tip: Select a scenario and experience realistic incoming calls!\n")
        subprocess.run(["python", "receive_call.py"])
        
    elif choice == "2":
        print(f"\n{Fore.GREEN}🚀 Launching Interactive Chat...")
        subprocess.run(["python", "main.py"])
        
    elif choice == "3":
        print(f"\n{Fore.GREEN}🚀 Running Quick Demo...")
        subprocess.run(["python", "-c", 
                       "import sys; sys.stdin = open('nul'); import main; main.run_demo()"])
        
    elif choice == "4":
        print(f"\n{Fore.GREEN}🧪 Running All Tests...\n")
        subprocess.run(["python", "tests\\test_agent.py"])
        
    elif choice == "5":
        print(f"\n{Fore.GREEN}🚀 Running Appointment Example...\n")
        subprocess.run(["python", "examples\\appointment_example.py"])
        
    elif choice == "6":
        print(f"\n{Fore.GREEN}🚀 Running Payment Example...\n")
        subprocess.run(["python", "examples\\payment_example.py"])
        
    elif choice == "7":
        show_quick_guide()
        
    elif choice == "8":
        show_docs()
        
    elif choice == "9":
        print(f"\n{Fore.GREEN}Thanks for using AI Calling Agent! 👋\n")
        sys.exit(0)
        
    else:
        print(f"\n{Fore.RED}Invalid choice! Please select 1-9.\n")


def show_quick_guide():
    """Show quick start guide"""
    print(f"\n{Fore.CYAN}{Style.BRIGHT}{'='*70}")
    print(f"{Fore.CYAN}{Style.BRIGHT}QUICK START GUIDE")
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}\n")
    
    print(f"{Fore.YELLOW}🎯 RECOMMENDED: Try Incoming Calls First!")
    print(f"{Fore.WHITE}   python receive_call.py\n")
    
    print(f"{Fore.YELLOW}📞 5 Pre-loaded Scenarios:")
    print(f"{Fore.WHITE}   1. Healthcare Appointment (Hinglish)")
    print(f"{Fore.WHITE}   2. Payment Reminder (Hinglish)")
    print(f"{Fore.WHITE}   3. Service Feedback (English)")
    print(f"{Fore.WHITE}   4. Order Status (Hinglish)")
    print(f"{Fore.WHITE}   5. Insurance Verification (Hindi)\n")
    
    print(f"{Fore.YELLOW}🗣️ Supported Languages:")
    print(f"{Fore.WHITE}   • Hinglish, Hindi, English, Tamil, Kannada\n")
    
    print(f"{Fore.YELLOW}📚 Key Documentation:")
    print(f"{Fore.WHITE}   • INCOMING_CALLS.md - Incoming call guide")
    print(f"{Fore.WHITE}   • USAGE.md - Code examples")
    print(f"{Fore.WHITE}   • COMPLETE_GUIDE.md - Everything!\n")
    
    input(f"{Fore.CYAN}Press ENTER to continue...")


def show_docs():
    """Show documentation files"""
    print(f"\n{Fore.CYAN}{Style.BRIGHT}{'='*70}")
    print(f"{Fore.CYAN}{Style.BRIGHT}DOCUMENTATION FILES")
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}\n")
    
    docs = [
        ("README.md", "Main overview and quick start"),
        ("COMPLETE_GUIDE.md", "Complete project summary"),
        ("INCOMING_CALLS.md", "Incoming call guide (Hinglish)"),
        ("INCOMING_CALL_SYSTEM.md", "Technical documentation"),
        ("USAGE.md", "Usage guide with examples"),
        ("CONFIGURATION.md", "Configuration reference"),
        ("PROJECT.md", "Complete project documentation"),
        ("GETTING_STARTED.md", "Step-by-step guide"),
        ("CHANGELOG.md", "Version history")
    ]
    
    for filename, description in docs:
        print(f"{Fore.GREEN}📄 {filename}")
        print(f"{Fore.WHITE}   {description}\n")
    
    input(f"{Fore.CYAN}Press ENTER to continue...")


def main():
    """Main function"""
    try:
        while True:
            show_welcome()
            show_menu()
            
            choice = input(f"{Fore.YELLOW}Enter your choice (1-9): {Fore.WHITE}").strip()
            
            if choice:
                run_choice(choice)
                
                if choice != "9":
                    print()
                    input(f"{Fore.CYAN}Press ENTER to return to menu...")
    
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Interrupted. Goodbye! 👋\n")
    except Exception as e:
        print(f"\n{Fore.RED}Error: {e}\n")


if __name__ == "__main__":
    main()
