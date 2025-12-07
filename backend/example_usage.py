"""
Example usage script demonstrating chatbot capabilities.
This script runs a pre-programmed conversation for demonstration purposes.
"""

from chatbot import ConversationManager


def run_example_conversation():
    """Run a demonstration conversation showing all features."""
    
    print("="*70)
    print("SENTIMENT ANALYSIS CHATBOT - DEMONSTRATION")
    print("="*70)
    print("\nThis demo shows both Tier 1 and Tier 2 functionality:\n")
    
    manager = ConversationManager()
    
    # Example conversation from assignment
    demo_messages = [
        "Your service disappoints me",
        "Last experience was better",
        "I need help with my account",
        "The wait time is terrible",
        "Finally got through, thank you",
        "This resolution is acceptable"
    ]
    
    print("Starting conversation...\n")
    print("-"*70)
    
    for i, message in enumerate(demo_messages, 1):
        print(f"\n[Message {i}/{len(demo_messages)}]")
        print(f"User: \"{message}\"")
        
        # Process message (Tier 2: Statement-level analysis)
        bot_response, sentiment = manager.process_user_message(message)
        
        # Display sentiment analysis
        print(f"→ Sentiment: {sentiment['label']} "
              f"(Score: {sentiment['score']:.2f}, "
              f"Confidence: {sentiment['confidence']:.2f})")
        print(f"Chatbot: \"{bot_response}\"")
    
    print("\n" + "-"*70)
    print("\nConversation complete. Generating analysis...\n")
    
    # Tier 1: Conversation-level analysis
    print(manager.generate_summary_report())
    
    # Additional insights
    print("\n" + "="*70)
    print("DEMONSTRATION HIGHLIGHTS")
    print("="*70)
    print("\n✅ Tier 1 Features Demonstrated:")
    print("   • Full conversation history maintained")
    print("   • Conversation-level sentiment calculated")
    print("   • Overall emotional direction identified")
    
    print("\n✅ Tier 2 Features Demonstrated:")
    print("   • Statement-level sentiment for each message")
    print("   • Real-time sentiment display")
    print("   • Sentiment trend analysis (Improving/Declining/Stable)")
    print("   • Sentiment distribution percentage")
    
    print("\n✅ Bonus Features Demonstrated:")
    print("   • Confidence scoring for each prediction")
    print("   • Contextual response generation")
    print("   • Negation handling ('not good' vs 'good')")
    print("   • Weighted sentiment words")
    print("   • Comprehensive reporting with interpretation")
    
    print("\n" + "="*70)


def run_custom_conversation():
    """Run an interactive custom conversation."""
    
    print("\n" + "="*70)
    print("CUSTOM CONVERSATION MODE")
    print("="*70)
    print("\nNow you can chat with the bot yourself!")
    print("Type your messages below (or 'done' to finish):\n")
    
    manager = ConversationManager()
    
    while True:
        user_input = input("You: ").strip()
        
        if not user_input:
            continue
        
        if user_input.lower() in ['done', 'finish', 'quit']:
            break
        
        bot_response, sentiment = manager.process_user_message(user_input)
        
        print(f"[Sentiment: {sentiment['label']} - Score: {sentiment['score']:.2f}]")
        print(f"Chatbot: {bot_response}\n")
    
    if manager.history:
        print("\nGenerating your conversation analysis...\n")
        print(manager.generate_summary_report())


def show_sentiment_analysis_examples():
    """Show specific examples of sentiment detection."""
    
    print("\n" + "="*70)
    print("SENTIMENT ANALYSIS EXAMPLES")
    print("="*70)
    print("\nHere are examples showing the sentiment engine's capabilities:\n")
    
    from chatbot import SentimentAnalyzer
    analyzer = SentimentAnalyzer()
    
    examples = [
        # Basic sentiment
        "This is great!",
        "This is terrible",
        "It's okay",
        
        # Negation handling
        "This is good",
        "This is not good",
        "This is not bad",
        
        # Intensifiers
        "Very happy with the service",
        "Extremely disappointed",
        "Absolutely wonderful experience",
        
        # Mixed sentiment
        "Good service but slow response",
        "Fast delivery but poor quality",
        
        # Complex expressions
        "I really love this, it's amazing!",
        "Not impressed at all, very disappointed",
    ]
    
    for example in examples:
        result = analyzer.analyze(example)
        print(f"Text: \"{example}\"")
        print(f"  → {result['label']} (Score: {result['score']:.2f}, "
              f"Confidence: {result['confidence']:.2f})\n")


def main():
    """Main demonstration runner."""
    
    print("\n" + "="*70)
    print(" "*15 + "SENTIMENT CHATBOT DEMONSTRATION")
    print("="*70)
    
    while True:
        print("\nChoose a demonstration mode:")
        print("1. Run example conversation (recommended)")
        print("2. Try your own conversation")
        print("3. See sentiment analysis examples")
        print("4. Exit")
        
        choice = input("\nEnter choice (1-4): ").strip()
        
        if choice == '1':
            run_example_conversation()
        elif choice == '2':
            run_custom_conversation()
        elif choice == '3':
            show_sentiment_analysis_examples()
        elif choice == '4':
            print("\nThank you for trying the Sentiment Analysis Chatbot!")
            print("="*70 + "\n")
            break
        else:
            print("Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()