"""
Unit tests for AI Calling Agent
Run with: python -m pytest tests/
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agent import AICallingAgent, CallStatus, ConversationState, UserSentiment


def test_agent_initialization():
    """Test agent initialization"""
    agent = AICallingAgent(
        language_style="simple Hinglish",
        call_purpose="Test purpose",
        context_json={"customer_name": "Test User"}
    )
    
    assert agent.language_style == "simple Hinglish"
    assert agent.call_purpose == "Test purpose"
    assert agent.context_json["customer_name"] == "Test User"
    assert agent.state == ConversationState.INITIAL
    assert agent.call_status == CallStatus.ACTIVE


def test_conversation_flow():
    """Test basic conversation flow"""
    agent = AICallingAgent(
        language_style="simple Hinglish",
        call_purpose="Schedule appointment",
        context_json={
            "customer_name": "Rahul",
            "appointment_date": "2025-12-15"
        }
    )
    
    # Initial greeting
    response1 = agent.process_message("Hello")
    assert "Rahul" in response1 or "namaste" in response1.lower()
    
    # Should progress through states
    response2 = agent.process_message("Haan")
    assert len(response2) > 0
    
    # Confirm
    response3 = agent.process_message("Yes, confirm")
    assert len(response3) > 0


def test_sentiment_analysis():
    """Test sentiment analysis"""
    agent = AICallingAgent(
        language_style="simple Hinglish",
        call_purpose="Test",
        context_json={}
    )
    
    # Positive
    agent.process_message("Yes, that's great!")
    assert agent.user_sentiment == UserSentiment.POSITIVE
    
    # Negative
    agent2 = AICallingAgent(
        language_style="simple Hinglish",
        call_purpose="Test",
        context_json={}
    )
    agent2.process_message("No, I don't want this")
    assert agent2.user_sentiment == UserSentiment.NEGATIVE


def test_call_summary():
    """Test call summary generation"""
    agent = AICallingAgent(
        language_style="Indian English",
        call_purpose="Test call",
        context_json={"customer_name": "Test"}
    )
    
    agent.process_message("Hello")
    agent.process_message("Yes")
    
    summary = agent.get_summary()
    
    assert "call_status" in summary
    assert "user_sentiment" in summary
    assert "language_used" in summary
    assert summary["language_used"] == "Indian English"


def test_decline_handling():
    """Test decline handling"""
    agent = AICallingAgent(
        language_style="simple Hinglish",
        call_purpose="Test",
        context_json={}
    )
    
    agent.process_message("Hello")
    response = agent.process_message("Not interested")
    
    assert agent.call_status == CallStatus.USER_DECLINED
    assert agent.is_call_ended()


def test_multi_language():
    """Test multiple language styles"""
    languages = ["simple Hinglish", "pure Hindi", "Indian English", "Tamil", "Kannada"]
    
    for lang in languages:
        agent = AICallingAgent(
            language_style=lang,
            call_purpose="Test",
            context_json={"customer_name": "User"}
        )
        
        response = agent.process_message("Hello")
        assert len(response) > 0
        assert agent.language_style == lang


if __name__ == "__main__":
    print("Running tests...")
    
    test_agent_initialization()
    print("✓ Agent initialization test passed")
    
    test_conversation_flow()
    print("✓ Conversation flow test passed")
    
    test_sentiment_analysis()
    print("✓ Sentiment analysis test passed")
    
    test_call_summary()
    print("✓ Call summary test passed")
    
    test_decline_handling()
    print("✓ Decline handling test passed")
    
    test_multi_language()
    print("✓ Multi-language test passed")
    
    print("\n✅ All tests passed!")
