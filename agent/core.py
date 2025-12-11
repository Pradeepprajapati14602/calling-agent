"""
AI Calling Agent Core Module
Handles conversation state, JSON validation, and core agent logic
"""

import json
from typing import Dict, Any, Optional, List
from enum import Enum
from datetime import datetime


class CallStatus(Enum):
    """Call status states"""
    ACTIVE = "active"
    COMPLETED = "completed"
    USER_DECLINED = "user_declined"
    DISCONNECTED = "disconnected"


class ConversationState(Enum):
    """Conversation flow states"""
    INITIAL = "initial"
    GREETING = "greeting"
    PURPOSE_EXPLAINED = "purpose_explained"
    QUESTIONING = "questioning"
    FOLLOW_UP = "follow_up"
    CLOSING = "closing"
    ENDED = "ended"


class UserSentiment(Enum):
    """User sentiment analysis"""
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"


class AICallingAgent:
    """
    Dynamic AI calling agent with multi-language support and strict context adherence
    """
    
    def __init__(
        self,
        language_style: str,
        call_purpose: str,
        context_json: Dict[str, Any]
    ):
        """
        Initialize the AI calling agent
        
        Args:
            language_style: Language style (e.g., "simple Hinglish", "pure Hindi")
            call_purpose: Main objective of the call
            context_json: Call-specific information
        """
        self.language_style = language_style
        self.call_purpose = call_purpose
        self.context_json = context_json
        
        # Conversation state
        self.state = ConversationState.INITIAL
        self.call_status = CallStatus.ACTIVE
        self.conversation_history: List[Dict[str, str]] = []
        
        # Summary data
        self.user_intent: Optional[str] = None
        self.agreed_date: Optional[str] = None
        self.user_sentiment = UserSentiment.NEUTRAL
        self.notes: List[str] = []
        
        # Question tracking
        self.main_question_asked = False
        self.follow_up_count = 0
        self.max_follow_ups = 3
        
    def process_message(self, user_message: str) -> str:
        """
        Process user message and generate appropriate response
        
        Args:
            user_message: User's input message
            
        Returns:
            Agent's response
        """
        # Store in history
        self.conversation_history.append({
            "role": "user",
            "message": user_message,
            "timestamp": datetime.now().isoformat()
        })
        
        # Analyze sentiment
        self._analyze_sentiment(user_message)
        
        # Generate response based on state
        response = self._generate_response(user_message)
        
        # Store response in history
        self.conversation_history.append({
            "role": "agent",
            "message": response,
            "timestamp": datetime.now().isoformat()
        })
        
        return response
    
    def _generate_response(self, user_message: str) -> str:
        """Generate response based on current state and user message"""
        user_message_lower = user_message.lower().strip()
        
        # Check for disconnection signals
        if self._is_disconnect_signal(user_message_lower):
            return self._handle_disconnect()
        
        # Check for decline signals
        if self._is_decline_signal(user_message_lower):
            return self._handle_decline()
        
        # State-based response
        if self.state == ConversationState.INITIAL:
            return self._handle_greeting()
        
        elif self.state == ConversationState.GREETING:
            return self._handle_purpose_explanation()
        
        elif self.state == ConversationState.PURPOSE_EXPLAINED:
            return self._handle_main_question()
        
        elif self.state == ConversationState.QUESTIONING:
            return self._handle_user_answer(user_message)
        
        elif self.state == ConversationState.FOLLOW_UP:
            return self._handle_follow_up(user_message)
        
        elif self.state == ConversationState.CLOSING:
            return self._handle_closing()
        
        return self._get_default_response()
    
    def _handle_greeting(self) -> str:
        """Handle initial greeting"""
        from agent.language_handler import LanguageHandler
        handler = LanguageHandler(self.language_style)
        
        customer_name = self.context_json.get("customer_name") or self.context_json.get("name")
        greeting = handler.get_greeting(customer_name)
        
        self.state = ConversationState.GREETING
        return greeting
    
    def _handle_purpose_explanation(self) -> str:
        """Explain the call purpose"""
        from agent.language_handler import LanguageHandler
        handler = LanguageHandler(self.language_style)
        
        explanation = handler.get_purpose_explanation(self.call_purpose, self.context_json)
        
        self.state = ConversationState.PURPOSE_EXPLAINED
        return explanation
    
    def _handle_main_question(self) -> str:
        """Ask the main question"""
        from agent.language_handler import LanguageHandler
        handler = LanguageHandler(self.language_style)
        
        question = handler.get_main_question(self.call_purpose, self.context_json)
        
        self.main_question_asked = True
        self.state = ConversationState.QUESTIONING
        return question
    
    def _handle_user_answer(self, user_message: str) -> str:
        """Handle user's answer to the main question"""
        # Extract intent and key information
        self._extract_user_intent(user_message)
        
        # Check if we need follow-up
        if self._needs_follow_up(user_message):
            self.state = ConversationState.FOLLOW_UP
            return self._handle_follow_up(user_message)
        
        # If answer is complete, move to closing
        self.state = ConversationState.CLOSING
        return self._handle_closing()
    
    def _handle_follow_up(self, user_message: str) -> str:
        """Handle follow-up questions"""
        from agent.language_handler import LanguageHandler
        handler = LanguageHandler(self.language_style)
        
        self.follow_up_count += 1
        
        # If we've asked too many follow-ups, close
        if self.follow_up_count >= self.max_follow_ups:
            self.state = ConversationState.CLOSING
            return self._handle_closing()
        
        # Generate follow-up question
        follow_up = handler.get_follow_up_question(
            self.call_purpose,
            self.context_json,
            user_message
        )
        
        return follow_up
    
    def _handle_closing(self) -> str:
        """Handle call closing"""
        from agent.language_handler import LanguageHandler
        handler = LanguageHandler(self.language_style)
        
        closing = handler.get_closing(self.call_purpose, self.context_json)
        
        self.state = ConversationState.ENDED
        self.call_status = CallStatus.COMPLETED
        
        return closing
    
    def _handle_disconnect(self) -> str:
        """Handle disconnection"""
        self.call_status = CallStatus.DISCONNECTED
        self.state = ConversationState.ENDED
        self.notes.append("User disconnected")
        return ""
    
    def _handle_decline(self) -> str:
        """Handle user decline"""
        from agent.language_handler import LanguageHandler
        handler = LanguageHandler(self.language_style)
        
        self.call_status = CallStatus.USER_DECLINED
        self.state = ConversationState.ENDED
        self.notes.append("User declined")
        
        return handler.get_decline_response()
    
    def _get_default_response(self) -> str:
        """Get default response when confused"""
        from agent.language_handler import LanguageHandler
        handler = LanguageHandler(self.language_style)
        return handler.get_confusion_response()
    
    def _analyze_sentiment(self, message: str) -> None:
        """Analyze user sentiment from message"""
        positive_words = ["yes", "haan", "ok", "sure", "good", "great", "thik", "achha"]
        negative_words = ["no", "nahi", "not", "can't", "won't", "bad", "mat"]
        
        message_lower = message.lower()
        
        positive_count = sum(1 for word in positive_words if word in message_lower)
        negative_count = sum(1 for word in negative_words if word in message_lower)
        
        if positive_count > negative_count:
            self.user_sentiment = UserSentiment.POSITIVE
        elif negative_count > positive_count:
            self.user_sentiment = UserSentiment.NEGATIVE
        else:
            self.user_sentiment = UserSentiment.NEUTRAL
    
    def _extract_user_intent(self, message: str) -> None:
        """Extract user intent from message"""
        # Store the user's main intent
        if not self.user_intent:
            self.user_intent = message.strip()
        
        # Try to extract date if present
        self._extract_date(message)
    
    def _extract_date(self, message: str) -> None:
        """Extract date from message"""
        # Simple date extraction (can be enhanced)
        import re
        
        # Pattern: YYYY-MM-DD
        date_pattern = r'\d{4}-\d{2}-\d{2}'
        match = re.search(date_pattern, message)
        
        if match:
            self.agreed_date = match.group(0)
    
    def _needs_follow_up(self, message: str) -> bool:
        """Determine if follow-up question is needed"""
        # If message is too short or vague
        if len(message.strip()) < 3:
            return True
        
        # If no clear confirmation
        unclear_responses = ["maybe", "shayad", "pata nahi", "not sure", "don't know"]
        message_lower = message.lower()
        
        return any(phrase in message_lower for phrase in unclear_responses)
    
    def _is_disconnect_signal(self, message: str) -> bool:
        """Check if message signals disconnection"""
        disconnect_signals = ["bye", "goodbye", "hang up", "disconnect", ""]
        return message in disconnect_signals
    
    def _is_decline_signal(self, message: str) -> bool:
        """Check if message signals decline"""
        decline_signals = ["no thanks", "nahi chahiye", "not interested", "interested nahi"]
        return any(signal in message for signal in decline_signals)
    
    def get_summary(self) -> Dict[str, Any]:
        """
        Generate final call summary
        
        Returns:
            Dictionary containing call summary
        """
        return {
            "call_status": self.call_status.value,
            "user_intent": self.user_intent,
            "agreed_date": self.agreed_date,
            "user_sentiment": self.user_sentiment.value,
            "language_used": self.language_style,
            "notes": " | ".join(self.notes) if self.notes else "Call completed successfully"
        }
    
    def get_summary_json(self) -> str:
        """
        Get summary as formatted JSON string
        
        Returns:
            JSON string of call summary
        """
        return json.dumps(self.get_summary(), indent=2, ensure_ascii=False)
    
    def is_call_ended(self) -> bool:
        """Check if call has ended"""
        return self.state == ConversationState.ENDED
