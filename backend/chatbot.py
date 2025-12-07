"""
Sentiment Analysis Chatbot
A modular chatbot with statement-level and conversation-level sentiment analysis.
"""

from typing import List, Dict, Tuple
from datetime import datetime
import re


class SentimentAnalyzer:
    """
    Performs sentiment analysis using a lexicon-based approach with contextual rules.
    """
    
    def __init__(self):
        # Positive sentiment keywords with weights
        self.positive_words = {
            'good': 1.0, 'great': 1.5, 'excellent': 2.0, 'amazing': 2.0,
            'wonderful': 1.5, 'fantastic': 2.0, 'love': 1.5, 'happy': 1.5,
            'pleased': 1.0, 'satisfied': 1.5, 'perfect': 2.0, 'best': 2.0,
            'better': 1.0, 'awesome': 1.5, 'brilliant': 1.5, 'impressed': 1.5,
            'thank': 0.8, 'thanks': 0.8, 'appreciate': 1.0, 'helpful': 1.0
        }
        
        # Negative sentiment keywords with weights
        self.negative_words = {
            'bad': -1.0, 'terrible': -2.0, 'awful': -2.0, 'horrible': -2.0,
            'poor': -1.0, 'disappoints': -1.5, 'disappointed': -1.5,
            'disappointing': -1.5, 'hate': -2.0, 'worst': -2.0, 'angry': -1.5,
            'frustrated': -1.5, 'unsatisfied': -1.5, 'dissatisfaction': -1.5,
            'problem': -0.8, 'issue': -0.8, 'concern': -0.8, 'complaint': -1.0,
            'never': -0.5, 'fail': -1.0, 'failed': -1.0, 'wrong': -1.0
        }
        
        # Negation words that flip sentiment
        self.negations = {'not', 'no', 'never', 'neither', 'nobody', 'nothing', "n't"}
        
        # Intensifiers that amplify sentiment
        self.intensifiers = {
            'very': 1.5, 'really': 1.5, 'extremely': 2.0, 'absolutely': 2.0,
            'completely': 1.8, 'totally': 1.8, 'so': 1.3, 'quite': 1.2
        }
    
    def preprocess(self, text: str) -> List[str]:
        """Tokenize and normalize text."""
        text = text.lower()
        # Split on word boundaries while preserving contractions
        tokens = re.findall(r"\b[\w']+\b", text)
        return tokens
    
    def analyze(self, text: str) -> Dict:
        """
        Perform sentiment analysis on a single statement.
        Returns: dict with sentiment label, score, and confidence.
        """
        tokens = self.preprocess(text)
        
        if not tokens:
            return {
                'label': 'Neutral',
                'score': 0.0,
                'confidence': 0.0,
                'raw_score': 0.0
            }
        
        score = 0.0
        sentiment_words_count = 0
        
        i = 0
        while i < len(tokens):
            token = tokens[i]
            
            # Check for intensifiers
            intensifier = 1.0
            if token in self.intensifiers:
                intensifier = self.intensifiers[token]
                i += 1
                if i >= len(tokens):
                    break
                token = tokens[i]
            
            # Check for negations (look back up to 3 words)
            is_negated = False
            for j in range(max(0, i-3), i):
                if tokens[j] in self.negations:
                    is_negated = True
                    break
            
            # Calculate sentiment contribution
            if token in self.positive_words:
                word_score = self.positive_words[token] * intensifier
                if is_negated:
                    word_score *= -0.5  # Negated positive becomes mildly negative
                score += word_score
                sentiment_words_count += 1
            
            elif token in self.negative_words:
                word_score = self.negative_words[token] * intensifier
                if is_negated:
                    word_score *= -0.5  # Negated negative becomes mildly positive
                score += word_score
                sentiment_words_count += 1
            
            i += 1
        
        # Normalize score
        if sentiment_words_count > 0:
            normalized_score = score / sentiment_words_count
        else:
            normalized_score = 0.0
        
        # Determine label and confidence
        confidence = min(abs(normalized_score) / 2.0, 1.0)  # Cap at 1.0
        
        if normalized_score > 0.3:
            label = 'Positive'
        elif normalized_score < -0.3:
            label = 'Negative'
        else:
            label = 'Neutral'
        
        return {
            'label': label,
            'score': normalized_score,
            'confidence': confidence,
            'raw_score': score
        }


class ChatbotResponder:
    """
    Generates contextual responses based on sentiment and conversation history.
    """
    
    def __init__(self):
        self.response_templates = {
            'Positive': [
                "I'm glad to hear that! How else can I assist you today?",
                "That's wonderful! Is there anything else you'd like to discuss?",
                "Great! I'm here if you need anything else.",
                "I appreciate your positive feedback! What else can I help with?"
            ],
            'Negative': [
                "I understand your concern. Let me help address this issue.",
                "I'm sorry to hear that. I'll do my best to make things right.",
                "I apologize for any frustration. How can I improve your experience?",
                "I'll make sure your concern is addressed. Can you tell me more?"
            ],
            'Neutral': [
                "I see. How can I help you further?",
                "Understood. What would you like to know more about?",
                "Thank you for sharing. Is there anything specific I can assist with?",
                "Got it. What else can I do for you?"
            ]
        }
        self.response_index = {k: 0 for k in self.response_templates.keys()}
    
    def generate_response(self, user_message: str, sentiment: str, 
                         conversation_history: List[Dict]) -> str:
        """Generate contextually appropriate response."""
        templates = self.response_templates[sentiment]
        
        # Rotate through templates for variety
        response = templates[self.response_index[sentiment] % len(templates)]
        self.response_index[sentiment] += 1
        
        # Add specific context for certain keywords
        lower_msg = user_message.lower()
        if 'help' in lower_msg or 'assist' in lower_msg:
            response = "I'm here to help! " + response
        elif 'bye' in lower_msg or 'goodbye' in lower_msg:
            response = "Thank you for chatting with me. Have a great day!"
        
        return response


class ConversationManager:
    """
    Manages conversation flow, history, and aggregated sentiment analysis.
    """
    
    def __init__(self):
        self.history: List[Dict] = []
        self.analyzer = SentimentAnalyzer()
        self.responder = ChatbotResponder()
        self.start_time = datetime.now()
    
    def add_message(self, role: str, message: str, sentiment: Dict = None):
        """Add a message to conversation history."""
        entry = {
            'timestamp': datetime.now(),
            'role': role,
            'message': message,
            'sentiment': sentiment
        }
        self.history.append(entry)
    
    def process_user_message(self, message: str) -> Tuple[str, Dict]:
        """
        Process user message: analyze sentiment and generate response.
        Returns: (bot_response, sentiment_analysis)
        """
        # Tier 2: Statement-level sentiment analysis
        sentiment = self.analyzer.analyze(message)
        self.add_message('user', message, sentiment)
        
        # Generate contextual response
        bot_response = self.responder.generate_response(
            message, sentiment['label'], self.history
        )
        self.add_message('bot', bot_response)
        
        return bot_response, sentiment
    
    def get_conversation_sentiment(self) -> Dict:
        """
        Tier 1: Conversation-level sentiment analysis.
        Analyzes overall sentiment from all user messages.
        """
        user_messages = [
            entry for entry in self.history 
            if entry['role'] == 'user' and entry['sentiment']
        ]
        
        if not user_messages:
            return {
                'overall_label': 'Neutral',
                'overall_score': 0.0,
                'message_count': 0,
                'sentiment_distribution': {},
                'trend': 'Stable'
            }
        
        # Calculate overall sentiment
        total_score = sum(msg['sentiment']['score'] for msg in user_messages)
        avg_score = total_score / len(user_messages)
        
        # Determine overall label
        if avg_score > 0.3:
            overall_label = 'Positive'
        elif avg_score < -0.3:
            overall_label = 'Negative'
        else:
            overall_label = 'Neutral'
        
        # Calculate sentiment distribution
        sentiment_counts = {'Positive': 0, 'Neutral': 0, 'Negative': 0}
        for msg in user_messages:
            sentiment_counts[msg['sentiment']['label']] += 1
        
        # Analyze trend (Tier 2 enhancement)
        trend = self._analyze_sentiment_trend(user_messages)
        
        return {
            'overall_label': overall_label,
            'overall_score': avg_score,
            'message_count': len(user_messages),
            'sentiment_distribution': sentiment_counts,
            'trend': trend,
            'duration': (datetime.now() - self.start_time).total_seconds()
        }
    
    def _analyze_sentiment_trend(self, user_messages: List[Dict]) -> str:
        """
        Tier 2 Enhancement: Analyze sentiment trend over conversation.
        """
        if len(user_messages) < 2:
            return 'Insufficient data'
        
        # Split conversation into first and second half
        mid = len(user_messages) // 2
        first_half = user_messages[:mid]
        second_half = user_messages[mid:]
        
        first_avg = sum(m['sentiment']['score'] for m in first_half) / len(first_half)
        second_avg = sum(m['sentiment']['score'] for m in second_half) / len(second_half)
        
        diff = second_avg - first_avg
        
        if diff > 0.5:
            return 'Improving'
        elif diff < -0.5:
            return 'Declining'
        else:
            return 'Stable'
    
    def generate_summary_report(self) -> str:
        """Generate comprehensive conversation summary."""
        conv_sentiment = self.get_conversation_sentiment()
        
        report = "\n" + "="*60 + "\n"
        report += "CONVERSATION SUMMARY REPORT\n"
        report += "="*60 + "\n\n"
        
        report += f"Duration: {conv_sentiment['duration']:.1f} seconds\n"
        report += f"Total User Messages: {conv_sentiment['message_count']}\n\n"
        
        report += "STATEMENT-LEVEL ANALYSIS:\n"
        report += "-"*60 + "\n"
        
        for entry in self.history:
            if entry['role'] == 'user':
                sentiment = entry['sentiment']
                report += f"\nUser: \"{entry['message']}\"\n"
                report += f"→ Sentiment: {sentiment['label']} "
                report += f"(Score: {sentiment['score']:.2f}, "
                report += f"Confidence: {sentiment['confidence']:.2f})\n"
        
        report += "\n" + "="*60 + "\n"
        report += "CONVERSATION-LEVEL ANALYSIS:\n"
        report += "="*60 + "\n\n"
        
        report += f"Overall Sentiment: {conv_sentiment['overall_label']}\n"
        report += f"Average Score: {conv_sentiment['overall_score']:.2f}\n"
        report += f"Sentiment Trend: {conv_sentiment['trend']}\n\n"
        
        report += "Sentiment Distribution:\n"
        for sentiment, count in conv_sentiment['sentiment_distribution'].items():
            percentage = (count / conv_sentiment['message_count']) * 100
            report += f"  {sentiment}: {count} ({percentage:.1f}%)\n"
        
        # Generate interpretation
        report += "\nInterpretation:\n"
        if conv_sentiment['overall_label'] == 'Negative':
            report += "The conversation indicates general dissatisfaction or concern.\n"
        elif conv_sentiment['overall_label'] == 'Positive':
            report += "The conversation reflects positive engagement and satisfaction.\n"
        else:
            report += "The conversation maintains a neutral or mixed emotional tone.\n"
        
        if conv_sentiment['trend'] == 'Improving':
            report += "Sentiment improved over the course of the conversation.\n"
        elif conv_sentiment['trend'] == 'Declining':
            report += "Sentiment declined over the course of the conversation.\n"
        
        report += "="*60 + "\n"
        
        return report


def main():
    """Main chatbot interface."""
    print("="*60)
    print("SENTIMENT ANALYSIS CHATBOT")
    print("="*60)
    print("\nWelcome! I'm here to chat and understand your sentiment.")
    print("Type 'quit' or 'exit' to end the conversation.\n")
    
    manager = ConversationManager()
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
                print("\nChatbot: Thank you for the conversation!")
                break
            
            # Process message and get response
            bot_response, sentiment = manager.process_user_message(user_input)
            
            # Display sentiment analysis (Tier 2)
            print(f"[Sentiment: {sentiment['label']} - "
                  f"Score: {sentiment['score']:.2f}]")
            print(f"Chatbot: {bot_response}\n")
            
        except KeyboardInterrupt:
            print("\n\nConversation interrupted.")
            break
        except Exception as e:
            print(f"Error: {e}")
            break
    
    # Generate and display final report (Tier 1 & 2)
    if manager.history:
        print(manager.generate_summary_report())


if __name__ == "__main__":
    main()