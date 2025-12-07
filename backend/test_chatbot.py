"""
Unit tests for Sentiment Analysis Chatbot
Run with: pytest test_chatbot.py -v
"""

import pytest
from chatbot import SentimentAnalyzer, ConversationManager, ChatbotResponder


class TestSentimentAnalyzer:
    """Test cases for sentiment analysis functionality."""
    
    def setup_method(self):
        """Initialize analyzer before each test."""
        self.analyzer = SentimentAnalyzer()
    
    def test_positive_sentiment(self):
        """Test detection of positive sentiment."""
        result = self.analyzer.analyze("This service is excellent and wonderful!")
        assert result['label'] == 'Positive'
        assert result['score'] > 0
    
    def test_negative_sentiment(self):
        """Test detection of negative sentiment."""
        result = self.analyzer.analyze("Your service disappoints me")
        assert result['label'] == 'Negative'
        assert result['score'] < 0
    
    def test_neutral_sentiment(self):
        """Test detection of neutral sentiment."""
        result = self.analyzer.analyze("I am here today")
        assert result['label'] == 'Neutral'
        assert abs(result['score']) < 0.3
    
    def test_negation_handling(self):
        """Test that negations flip sentiment correctly."""
        positive = self.analyzer.analyze("This is good")
        negated = self.analyzer.analyze("This is not good")
        
        assert positive['label'] == 'Positive'
        assert negated['label'] == 'Negative' or negated['label'] == 'Neutral'
        assert negated['score'] < positive['score']
    
    def test_intensifier_handling(self):
        """Test that intensifiers amplify sentiment."""
        normal = self.analyzer.analyze("This is good")
        intensified = self.analyzer.analyze("This is very good")
        
        assert intensified['score'] > normal['score']
    
    def test_empty_input(self):
        """Test handling of empty input."""
        result = self.analyzer.analyze("")
        assert result['label'] == 'Neutral'
        assert result['score'] == 0.0
    
    def test_mixed_sentiment(self):
        """Test handling of mixed sentiment."""
        result = self.analyzer.analyze("The service was good but the wait was terrible")
        # Should calculate average of positive and negative
        assert result is not None
        assert 'label' in result
    
    def test_confidence_scoring(self):
        """Test that confidence scores are calculated."""
        result = self.analyzer.analyze("This is absolutely amazing!")
        assert 0 <= result['confidence'] <= 1.0
        assert result['confidence'] > 0  # Strong statement should have confidence


class TestChatbotResponder:
    """Test cases for response generation."""
    
    def setup_method(self):
        """Initialize responder before each test."""
        self.responder = ChatbotResponder()
    
    def test_positive_response(self):
        """Test response generation for positive sentiment."""
        response = self.responder.generate_response(
            "I love this!", 'Positive', []
        )
        assert isinstance(response, str)
        assert len(response) > 0
    
    def test_negative_response(self):
        """Test response generation for negative sentiment."""
        response = self.responder.generate_response(
            "This is terrible", 'Negative', []
        )
        assert isinstance(response, str)
        assert len(response) > 0
    
    def test_neutral_response(self):
        """Test response generation for neutral sentiment."""
        response = self.responder.generate_response(
            "Tell me more", 'Neutral', []
        )
        assert isinstance(response, str)
        assert len(response) > 0
    
    def test_response_variety(self):
        """Test that responses vary to avoid repetition."""
        responses = set()
        for _ in range(10):
            response = self.responder.generate_response(
                "Test message", 'Positive', []
            )
            responses.add(response)
        
        # Should have multiple different responses
        assert len(responses) > 1


class TestConversationManager:
    """Test cases for conversation management."""
    
    def setup_method(self):
        """Initialize manager before each test."""
        self.manager = ConversationManager()
    
    def test_add_message(self):
        """Test adding messages to history."""
        self.manager.add_message('user', 'Hello', None)
        assert len(self.manager.history) == 1
        assert self.manager.history[0]['role'] == 'user'
        assert self.manager.history[0]['message'] == 'Hello'
    
    def test_process_user_message(self):
        """Test processing user message returns response and sentiment."""
        response, sentiment = self.manager.process_user_message("Great service!")
        
        assert isinstance(response, str)
        assert isinstance(sentiment, dict)
        assert 'label' in sentiment
        assert 'score' in sentiment
        assert len(self.manager.history) == 2  # User message + bot response
    
    def test_conversation_sentiment_empty(self):
        """Test conversation sentiment with no messages."""
        result = self.manager.get_conversation_sentiment()
        assert result['overall_label'] == 'Neutral'
        assert result['message_count'] == 0
    
    def test_conversation_sentiment_single_message(self):
        """Test conversation sentiment with one message."""
        self.manager.process_user_message("This is excellent!")
        result = self.manager.get_conversation_sentiment()
        
        assert result['message_count'] == 1
        assert result['overall_label'] == 'Positive'
    
    def test_conversation_sentiment_multiple_messages(self):
        """Test conversation sentiment with multiple messages."""
        self.manager.process_user_message("Great service!")
        self.manager.process_user_message("Very helpful")
        self.manager.process_user_message("Thank you")
        
        result = self.manager.get_conversation_sentiment()
        assert result['message_count'] == 3
        assert result['overall_label'] == 'Positive'
    
    def test_sentiment_distribution(self):
        """Test sentiment distribution calculation."""
        self.manager.process_user_message("Great!")
        self.manager.process_user_message("Terrible")
        self.manager.process_user_message("Okay")
        
        result = self.manager.get_conversation_sentiment()
        dist = result['sentiment_distribution']
        
        assert 'Positive' in dist
        assert 'Negative' in dist
        assert 'Neutral' in dist
        assert sum(dist.values()) == 3
    
    def test_sentiment_trend_improving(self):
        """Test detection of improving sentiment trend."""
        # Start negative, end positive
        self.manager.process_user_message("This is terrible")
        self.manager.process_user_message("This is awful")
        self.manager.process_user_message("Getting better")
        self.manager.process_user_message("This is great!")
        
        result = self.manager.get_conversation_sentiment()
        # Trend should be improving or stable
        assert result['trend'] in ['Improving', 'Stable']
    
    def test_sentiment_trend_declining(self):
        """Test detection of declining sentiment trend."""
        # Start positive, end negative
        self.manager.process_user_message("This is excellent!")
        self.manager.process_user_message("This is great")
        self.manager.process_user_message("Getting worse")
        self.manager.process_user_message("This is terrible")
        
        result = self.manager.get_conversation_sentiment()
        # Trend should be declining or stable
        assert result['trend'] in ['Declining', 'Stable']
    
    def test_summary_report_generation(self):
        """Test that summary report is generated correctly."""
        self.manager.process_user_message("Hello")
        self.manager.process_user_message("This is great!")
        
        report = self.manager.generate_summary_report()
        
        assert isinstance(report, str)
        assert len(report) > 0
        assert 'CONVERSATION SUMMARY REPORT' in report
        assert 'STATEMENT-LEVEL ANALYSIS' in report
        assert 'CONVERSATION-LEVEL ANALYSIS' in report


class TestIntegration:
    """Integration tests for complete workflows."""
    
    def test_complete_conversation_flow(self):
        """Test a complete conversation from start to finish."""
        manager = ConversationManager()
        
        # Simulate a conversation
        messages = [
            "Your service disappoints me",
            "Last experience was better",
            "Can you help me?",
            "Thank you for your assistance"
        ]
        
        for msg in messages:
            response, sentiment = manager.process_user_message(msg)
            assert response is not None
            assert sentiment is not None
        
        # Check final analysis
        final_sentiment = manager.get_conversation_sentiment()
        assert final_sentiment['message_count'] == len(messages)
        assert final_sentiment['overall_label'] in ['Positive', 'Negative', 'Neutral']
        
        # Generate report
        report = manager.generate_summary_report()
        assert 'disappoints' in report
        assert 'better' in report
    
    def test_edge_case_special_characters(self):
        """Test handling of special characters."""
        manager = ConversationManager()
        response, sentiment = manager.process_user_message("Great!!! 😊 #happy")
        
        assert response is not None
        assert sentiment['label'] in ['Positive', 'Negative', 'Neutral']
    
    def test_edge_case_very_long_message(self):
        """Test handling of very long messages."""
        manager = ConversationManager()
        long_message = "This is great " * 100
        response, sentiment = manager.process_user_message(long_message)
        
        assert response is not None
        assert sentiment['label'] == 'Positive'


if __name__ == "__main__":
    pytest.main([__file__, '-v'])