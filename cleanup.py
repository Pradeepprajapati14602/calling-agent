"""
Clean Up Unused Files
Removes all unnecessary files, keeps only essentials
"""
import os
from colorama import init, Fore, Style

init(autoreset=True)

print(f"\n{Fore.CYAN}{Style.BRIGHT}{'='*70}")
print(f"{Fore.CYAN}{Style.BRIGHT}🧹 CLEANING UNUSED FILES")
print(f"{Fore.CYAN}{Style.BRIGHT}{'='*70}\n")

# Files to DELETE
unused_files = [
    'realtime_calling.py',
    'call_client.py', 
    'simple_calling_server.py',
    'simple_call_client.py',
    'incoming_call.py',
    'receive_call.py',
    'pradeep_demo.py',
    'show_mobile_demo.py',
    'start_ngrok.py',
    'start_ngrok_simple.py',
    'set_ngrok_token.py',
    'set_token_simple.py',
    'where_is_token.py',
    'how_to_get_ngrok_url.py',
    'download_ngrok_manually.py',
    'ngrok_setup_done.py',
    'show_config_guide.py',
    'show_realtime_setup.py',
    'ngrok_success.py',
    'ngrok_restarted.py',
    'server_running.py',
    'start_server_help.py',
    'fix_status.py',
    'launcher_ready.py',
    'how_to_run.py',
    'START_ALL.bat',
    'start_all.py',
    'QUICK_START.bat',
    'START_SERVER.bat',
    'start_server.bat',
    'start_ngrok.bat',
    'setup_realtime.bat',
    'call_pradeep_real.bat',
    'pradeep_start.bat',
    'get_token_guide.bat',
    'get_ngrok_url_guide.bat',
    'twilio_config_guide.bat',
    'config.py',
    'requirements-realtime.txt',
    'REALTIME_CALLING_SETUP.md',
    'MOBILE_NUMBERS.md'
]

# Files to KEEP
keep_files = [
    'direct_call.py',  # Main calling script
    '.env',  # Configuration
    'agent/core.py',  # AI agent
    'agent/language_handler.py',  # Languages
    'agent/__init__.py',  # Agent module
    'examples/scenarios.json',  # Scenarios
    'README.md',  # Documentation
    'requirements.txt',  # Dependencies
    'tests/test_agent.py',  # Tests
]

deleted_count = 0
not_found = 0

print(f"{Fore.YELLOW}Deleting unused files...\n")

for file in unused_files:
    try:
        if os.path.exists(file):
            os.remove(file)
            print(f"{Fore.RED}✗ Deleted: {Fore.WHITE}{file}")
            deleted_count += 1
        else:
            not_found += 1
    except Exception as e:
        print(f"{Fore.YELLOW}⚠️  Could not delete {file}: {e}")

print(f"\n{Fore.GREEN}{Style.BRIGHT}{'='*70}")
print(f"{Fore.GREEN}{Style.BRIGHT}CLEANUP COMPLETE!")
print(f"{Fore.GREEN}{Style.BRIGHT}{'='*70}\n")

print(f"{Fore.CYAN}Deleted: {Fore.YELLOW}{deleted_count} files")
print(f"{Fore.CYAN}Not found: {Fore.WHITE}{not_found} files\n")

print(f"{Fore.GREEN}{Style.BRIGHT}KEPT FILES (Essential):\n")
for file in keep_files:
    if os.path.exists(file):
        print(f"{Fore.GREEN}✓ {file}")

print(f"\n{Fore.MAGENTA}{'='*70}")
print(f"{Fore.MAGENTA}{Style.BRIGHT}SIMPLE STRUCTURE NOW:")
print(f"{Fore.MAGENTA}{'='*70}\n")

print(f"{Fore.CYAN}agent-project/")
print(f"{Fore.WHITE}├── {Fore.GREEN}direct_call.py {Fore.CYAN}(Main script - run this!)")
print(f"{Fore.WHITE}├── {Fore.YELLOW}.env {Fore.CYAN}(Configuration)")
print(f"{Fore.WHITE}├── agent/")
print(f"{Fore.WHITE}│   ├── core.py")
print(f"{Fore.WHITE}│   └── language_handler.py")
print(f"{Fore.WHITE}├── examples/")
print(f"{Fore.WHITE}│   └── scenarios.json")
print(f"{Fore.WHITE}└── README.md\n")

print(f"{Fore.GREEN}{Style.BRIGHT}TO MAKE A CALL:")
print(f"{Fore.YELLOW}  python direct_call.py\n")

print(f"{Fore.GREEN}Clean and simple! 🎉\n")
