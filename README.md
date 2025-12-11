# AI Calling Agent

A dynamic AI calling agent that can conduct calls in multiple Indian languages with strict context adherence.

## ⚡ NEW: Realistic Incoming Call Experience!

```powershell
# Receive incoming calls with realistic UI
python receive_call.py
```

**Features:**
- 📞 Ringing animation with caller ID
- 📱 **Mobile number display** (NEW!)
- ✅ Accept/Reject call options  
- ⏱️ Live call timer
- 💬 Real-time conversation
- 📊 Complete call analytics

**Mobile Number Support:**
- Enter mobile numbers when creating custom calls
- Auto-formats Indian numbers (+91)
- Displays on caller ID screen
- All 5 scenarios include mobile numbers

See **[MOBILE_NUMBERS.md](MOBILE_NUMBERS.md)** for mobile number guide!  
See **[INCOMING_CALLS.md](INCOMING_CALLS.md)** for complete call guide!

## Features

- �🗣️ **Multi-language Support**: Hinglish, Hindi, English, Tamil, Kannada
- 📞 **Incoming Call Simulation**: Realistic call experience with ringing & caller ID
- 📋 **Context-driven**: Uses JSON context data exclusively
- 🎯 **Purpose-focused**: Stays on track with call objectives
- 📊 **Call Analytics**: Generates machine-readable summaries
- 🤖 **Natural Conversations**: Human-like, polite, short responses

## Quick Start

```powershell
# Install dependencies
pip install -r requirements.txt

# EASIEST: All-in-one launcher
python start.py

# Or choose specific mode:
python receive_call.py    # Incoming calls (RECOMMENDED ⭐)
python main.py            # Interactive chat
python tests\test_agent.py   # Run tests
```

### First Time? Try This!

```powershell
# Launch the all-in-one menu
python start.py
```

Select option 1 for the **realistic incoming call experience** with ringing animation!

## Usage

```python
from agent import AICallingAgent

# Initialize agent
agent = AICallingAgent(
    language_style="simple Hinglish",
    call_purpose="Schedule a follow-up appointment",
    context_json={
        "customer_name": "Rahul",
        "appointment_date": "2025-12-15",
        "service": "Health checkup"
    }
)

# Process conversation
response = agent.process_message("Hello?")
print(response)
```

## Project Structure

```
agent-project/
├── agent/                      # Core agent logic
│   ├── core.py                # Main AICallingAgent class (11.5 KB)
│   ├── language_handler.py   # Multi-language support (12.9 KB)
│   └── __init__.py            # Package initialization
├── examples/                   # Example scenarios
│   ├── appointment_example.py # Appointment demo
│   ├── payment_example.py     # Payment reminder demo
│   ├── interactive_example.py # Interactive session
│   └── scenarios.json         # Pre-configured scenarios
├── tests/                      # Test cases
│   └── test_agent.py          # Unit tests
├── main.py                     # Entry point (6.8 KB)
├── requirements.txt            # Dependencies
├── README.md                   # This file
├── USAGE.md                    # Detailed usage guide (9.5 KB)
├── CONFIGURATION.md            # Configuration reference (4.6 KB)
├── PROJECT.md                  # Complete project overview (12 KB)
├── CHANGELOG.md                # Version history (4.5 KB)
├── GETTING_STARTED.md          # Quick start guide (3.9 KB)
└── .gitignore                  # Git ignore rules
```

**Total**: 16 files, ~80 KB of code and documentation

## Call Flow

1. **Greet** - Use customer name if available
2. **Explain** - State call purpose
3. **Ask** - One question at a time
4. **Follow-up** - Based on user response
5. **Close** - Polite ending with summary

## Summary Format

```json
{
  "call_status": "completed | user_declined | disconnected",
  "user_intent": "string or null",
  "agreed_date": "YYYY-MM-DD or null",
  "user_sentiment": "positive | neutral | negative",
  "language_used": "simple Hinglish",
  "notes": "Short English summary"
}
```

## License

MIT
"# calling-agent" 
