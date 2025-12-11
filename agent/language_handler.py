"""
Language Handler Module
Provides multi-language support for the AI calling agent
"""

from typing import Dict, Any, Optional


class LanguageHandler:
    """Handles language-specific responses"""
    
    def __init__(self, language_style: str):
        """
        Initialize language handler
        
        Args:
            language_style: Language style (e.g., "simple Hinglish", "pure Hindi")
        """
        self.language_style = language_style.lower()
        
    def get_greeting(self, customer_name: Optional[str] = None) -> str:
        """Generate greeting message"""
        if "hinglish" in self.language_style:
            if customer_name:
                return f"Namaste {customer_name} ji, main aapki kaise madad kar sakta hoon?"
            return "Namaste, main aapki kaise madad kar sakta hoon?"
        
        elif "hindi" in self.language_style:
            if customer_name:
                return f"नमस्ते {customer_name} जी, मैं आपकी कैसे मदद कर सकता हूँ?"
            return "नमस्ते, मैं आपकी कैसे मदद कर सकता हूँ?"
        
        elif "tamil" in self.language_style:
            if customer_name:
                return f"Vanakkam {customer_name}, naan ungalukku eppadi uthavi seiya mudiyum?"
            return "Vanakkam, naan ungalukku eppadi uthavi seiya mudiyum?"
        
        elif "kannada" in self.language_style:
            if customer_name:
                return f"Namaskara {customer_name}, naanu nimage hegae sahaya maadabeku?"
            return "Namaskara, naanu nimage hegae sahaya maadabeku?"
        
        else:  # Indian English
            if customer_name:
                return f"Hello {customer_name}, how may I help you today?"
            return "Hello, how may I help you today?"
    
    def get_purpose_explanation(self, call_purpose: str, context: Dict[str, Any]) -> str:
        """Explain the call purpose"""
        if "hinglish" in self.language_style:
            return f"Main aapko {call_purpose} ke bare mein baat karne ke liye call kiya hai."
        
        elif "hindi" in self.language_style:
            return f"मैं आपको {call_purpose} के बारे में बात करने के लिए कॉल किया है।"
        
        elif "tamil" in self.language_style:
            return f"Naan ungalai {call_purpose} pattri pesuvatharkaga azhaikkiraen."
        
        elif "kannada" in self.language_style:
            return f"Naanu nimmannu {call_purpose} bagge maatanaaduvakke call maadide."
        
        else:  # Indian English
            return f"I'm calling to discuss {call_purpose} with you."
    
    def get_main_question(self, call_purpose: str, context: Dict[str, Any]) -> str:
        """Generate main question based on purpose"""
        # Check for common purposes and generate appropriate question
        purpose_lower = call_purpose.lower()
        
        if "appointment" in purpose_lower or "schedule" in purpose_lower:
            date = context.get("appointment_date") or context.get("date")
            if date:
                return self._appointment_question(date)
            return self._generic_confirmation()
        
        elif "confirm" in purpose_lower or "verification" in purpose_lower:
            return self._confirmation_question(context)
        
        elif "payment" in purpose_lower or "bill" in purpose_lower:
            return self._payment_question(context)
        
        elif "feedback" in purpose_lower or "review" in purpose_lower:
            return self._feedback_question(context)
        
        else:
            return self._generic_question(call_purpose, context)
    
    def _appointment_question(self, date: str) -> str:
        """Generate appointment confirmation question"""
        if "hinglish" in self.language_style:
            return f"Kya aap {date} ko appointment confirm karna chahenge?"
        elif "hindi" in self.language_style:
            return f"क्या आप {date} को अपॉइंटमेंट कन्फर्म करना चाहेंगे?"
        elif "tamil" in self.language_style:
            return f"{date} anru appointment confirm seiyya virumbukiringala?"
        elif "kannada" in self.language_style:
            return f"{date} andhu appointment confirm maadbeka?"
        else:
            return f"Would you like to confirm your appointment on {date}?"
    
    def _confirmation_question(self, context: Dict[str, Any]) -> str:
        """Generate confirmation question"""
        if "hinglish" in self.language_style:
            return "Kya aap apni details confirm kar sakte hain?"
        elif "hindi" in self.language_style:
            return "क्या आप अपनी विवरण कन्फर्म कर सकते हैं?"
        elif "tamil" in self.language_style:
            return "Ungal vivarangalai confirm seiya mudiyuma?"
        elif "kannada" in self.language_style:
            return "Nimage vivaranegalannu confirm maadabahuda?"
        else:
            return "Could you please confirm your details?"
    
    def _payment_question(self, context: Dict[str, Any]) -> str:
        """Generate payment question"""
        amount = context.get("amount") or context.get("bill_amount")
        if "hinglish" in self.language_style:
            if amount:
                return f"Aapka pending payment ₹{amount} hai. Kya aap yeh clear karna chahenge?"
            return "Kya aap payment ke bare mein baat karna chahenge?"
        elif "hindi" in self.language_style:
            if amount:
                return f"आपका लंबित भुगतान ₹{amount} है। क्या आप इसे क्लियर करना चाहेंगे?"
            return "क्या आप भुगतान के बारे में बात करना चाहेंगे?"
        elif "tamil" in self.language_style:
            if amount:
                return f"Ungal pending payment ₹{amount}. Idhai clear seiya virumbukiringala?"
            return "Payment pattri pesalama?"
        elif "kannada" in self.language_style:
            if amount:
                return f"Nimma pending payment ₹{amount} ide. Idannu clear maadabeka?"
            return "Payment bagge maatanaadona?"
        else:
            if amount:
                return f"Your pending payment is ₹{amount}. Would you like to clear it?"
            return "Would you like to discuss the payment?"
    
    def _feedback_question(self, context: Dict[str, Any]) -> str:
        """Generate feedback question"""
        if "hinglish" in self.language_style:
            return "Aapka experience kaisa raha? Kya aap feedback share karna chahenge?"
        elif "hindi" in self.language_style:
            return "आपका अनुभव कैसा रहा? क्या आप फीडबैक शेयर करना चाहेंगे?"
        elif "tamil" in self.language_style:
            return "Ungal anubavam eppadi irundhadhu? Feedback share seiya virumbukiringala?"
        elif "kannada" in self.language_style:
            return "Nimma anubhava hegittu? Feedback share maadabeka?"
        else:
            return "How was your experience? Would you like to share feedback?"
    
    def _generic_question(self, call_purpose: str, context: Dict[str, Any]) -> str:
        """Generate generic question"""
        if "hinglish" in self.language_style:
            return f"{call_purpose} ke liye aap kya kehna chahenge?"
        elif "hindi" in self.language_style:
            return f"{call_purpose} के लिए आप क्या कहना चाहेंगे?"
        elif "tamil" in self.language_style:
            return f"{call_purpose} pathri enna solluveergal?"
        elif "kannada" in self.language_style:
            return f"{call_purpose} bagge neeru yenu helbeku?"
        else:
            return f"Regarding {call_purpose}, what would you like to say?"
    
    def _generic_confirmation(self) -> str:
        """Generic confirmation question"""
        if "hinglish" in self.language_style:
            return "Kya aap isse confirm karna chahenge?"
        elif "hindi" in self.language_style:
            return "क्या आप इसे कन्फर्म करना चाहेंगे?"
        elif "tamil" in self.language_style:
            return "Idhai confirm seiya virumbukiringala?"
        elif "kannada" in self.language_style:
            return "Idannu confirm maadabeka?"
        else:
            return "Would you like to confirm this?"
    
    def get_follow_up_question(
        self,
        call_purpose: str,
        context: Dict[str, Any],
        previous_response: str
    ) -> str:
        """Generate follow-up question"""
        if "hinglish" in self.language_style:
            return "Kya aap thoda aur detail de sakte hain?"
        elif "hindi" in self.language_style:
            return "क्या आप थोड़ा और विस्तार से बता सकते हैं?"
        elif "tamil" in self.language_style:
            return "Konjam detail-a solluvingala?"
        elif "kannada" in self.language_style:
            return "Thumba detail-alli helbahuda?"
        else:
            return "Could you provide more details please?"
    
    def get_closing(self, call_purpose: str, context: Dict[str, Any]) -> str:
        """Generate closing message"""
        if "hinglish" in self.language_style:
            return "Dhanyavaad! Aapka din shubh rahe."
        elif "hindi" in self.language_style:
            return "धन्यवाद! आपका दिन शुभ रहे।"
        elif "tamil" in self.language_style:
            return "Nandri! Ungal naal nalladhaaga irukkatum."
        elif "kannada" in self.language_style:
            return "Dhanyavaadagalu! Nimma dina chennagi irabeku."
        else:
            return "Thank you! Have a great day."
    
    def get_decline_response(self) -> str:
        """Generate response when user declines"""
        if "hinglish" in self.language_style:
            return "Koi baat nahi. Agar zarurat ho toh hume call karen. Dhanyavaad!"
        elif "hindi" in self.language_style:
            return "कोई बात नहीं। अगर ज़रूरत हो तो हमें कॉल करें। धन्यवाद!"
        elif "tamil" in self.language_style:
            return "Paravaillai. Thevai pattaal engalai azhaiyungal. Nandri!"
        elif "kannada" in self.language_style:
            return "Thumba beda. Aavashyakate iddare nammannu call maadi. Dhanyavaadagalu!"
        else:
            return "No problem. Feel free to call us if needed. Thank you!"
    
    def get_confusion_response(self) -> str:
        """Generate response when agent is confused"""
        if "hinglish" in self.language_style:
            return "Mere system me ye information abhi nahi dikh rahi hai."
        elif "hindi" in self.language_style:
            return "मेरे सिस्टम में यह जानकारी अभी नहीं दिख रही है।"
        elif "tamil" in self.language_style:
            return "En system-il indha information ippo theriyavillai."
        elif "kannada" in self.language_style:
            return "Nanna system-alli ee vishaya ippatu kanisuttilla."
        else:
            return "I don't have this information in my system right now."
    
    def get_missing_info_response(self) -> str:
        """Generate response when information is missing from context"""
        if "hinglish" in self.language_style:
            return "Mere system me ye information abhi nahi dikh rahi hai, isliye main confirm nahi kar pa raha."
        elif "hindi" in self.language_style:
            return "मेरे सिस्टम में यह जानकारी अभी नहीं दिख रही है, इसलिए मैं कन्फर्म नहीं कर पा रहा।"
        elif "tamil" in self.language_style:
            return "En system-il indha information ippo illai, adhanaala naan confirm seiya mudiyaadhu."
        elif "kannada" in self.language_style:
            return "Nanna system-alli ee vishaya ippatu illa, andukke naanu confirm maadalu saadhya illa."
        else:
            return "I don't have this information in my system, so I cannot confirm it."
