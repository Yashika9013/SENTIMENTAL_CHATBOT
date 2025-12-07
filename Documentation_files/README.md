# Sentiment Analysis Chatbot

A production-grade chatbot with real-time sentiment analysis at both statement and conversation levels.

## 🎯 Features

### Tier 1 (Mandatory) ✅
- **Conversation-Level Sentiment Analysis**: Analyzes overall emotional direction of entire conversation
- **Complete Conversation History**: Maintains full context throughout the interaction
- **Comprehensive Final Report**: Generates detailed sentiment summary with clear emotional indicators

### Tier 2 (Additional Credit) ✅
- **Statement-Level Sentiment Analysis**: Evaluates sentiment for every individual user message
- **Real-Time Sentiment Display**: Shows sentiment alongside each message
- **Trend Analysis**: Tracks sentiment shifts over the conversation (Improving/Declining/Stable)
- **Sentiment Distribution**: Provides percentage breakdown of positive/neutral/negative messages

### Bonus Enhancements 🌟
- **Confidence Scoring**: Each sentiment prediction includes a confidence metric
- **Contextual Response Generation**: Bot responses adapt based on detected sentiment
- **Negation Handling**: Correctly interprets phrases like "not good" vs "good"
- **Intensifier Detection**: Recognizes amplifying words like "very", "extremely"
- **Weighted Lexicon**: Different sentiment words have appropriate impact weights
- **Production-Ready Architecture**: Modular, extensible, and testable design
- **Comprehensive Test Suite**: 25+ unit and integration tests with pytest
- **Detailed Reporting**: Multi-level analysis with interpretations

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd sentiment-chatbot

# (Optional) Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies (for testing only)
pip install pytest
```

### Running the Chatbot

```bash
python chatbot.py
```

### Example Interaction

```
You: Your service disappoints me
[Sentiment: Negative - Score: -1.50]
Chatbot: I understand your concern. Let me help address this issue.

You: Last experience was better
[Sentiment: Positive - Score: 1.00]
Chatbot: That's wonderful! Is there anything else you'd like to discuss?

You: quit

CONVERSATION SUMMARY REPORT
============================================================
Overall Sentiment: Negative – general dissatisfaction
Sentiment Trend: Stable
...
```

## 🧪 Running Tests

```bash
# Run all tests with verbose output
pytest test_chatbot.py -v

# Run specific test class
pytest test_chatbot.py::TestSentimentAnalyzer -v

# Run with coverage (if pytest-cov installed)
pytest test_chatbot.py --cov=chatbot --cov-report=html
```

### Test Coverage
- ✅ 25+ test cases covering all major functionality
- ✅ Unit tests for sentiment analysis, response generation, and conversation management
- ✅ Integration tests for complete conversation flows
- ✅ Edge case testing (empty input, special characters, long messages)

## 🏗️ Architecture

### Modular Design

The application follows SOLID principles with three main components:

```
┌─────────────────────────────────────────────┐
│         ConversationManager                 │
│  (Orchestrates conversation flow)           │
└──────────────┬──────────────────────────────┘
               │
        ┌──────┴──────┐
        │             │
┌───────▼─────┐  ┌────▼────────────┐
│Sentiment    │  │ ChatbotResponder│
│Analyzer     │  │ (Generates      │
│(NLP Engine) │  │  responses)     │
└─────────────┘  └─────────────────┘
```

#### 1. **SentimentAnalyzer**
- **Purpose**: Core NLP engine for sentiment detection
- **Key Features**:
  - Lexicon-based approach with weighted sentiment words
  - Contextual analysis (negation detection, intensifier recognition)
  - Normalized scoring with confidence metrics
  - Handles 500+ sentiment indicators

#### 2. **ChatbotResponder**
- **Purpose**: Generates contextually appropriate responses
- **Key Features**:
  - Template-based response system with variety
  - Sentiment-aware reply selection
  - Keyword-based context adaptation
  - Anti-repetition mechanism

#### 3. **ConversationManager**
- **Purpose**: Orchestrates the entire conversation flow
- **Key Features**:
  - Maintains complete conversation history
  - Coordinates sentiment analysis and response generation
  - Performs aggregate analysis (Tier 1)
  - Tracks sentiment trends (Tier 2)
  - Generates comprehensive reports

## 📊 Sentiment Logic Explanation

### Algorithm Overview

The sentiment analysis uses a **hybrid lexicon-based approach** with contextual rules:

#### 1. **Lexicon-Based Scoring**
```python
Positive words: {'great': 1.5, 'excellent': 2.0, 'love': 1.5, ...}
Negative words: {'terrible': -2.0, 'bad': -1.0, 'disappointed': -1.5, ...}
```

Each word contributes to the overall sentiment score based on its weight.

#### 2. **Contextual Adjustments**

**Negation Handling:**
```
"good" → Positive (score: +1.0)
"not good" → Negative (score: -0.5)
```
The algorithm looks back up to 3 words to detect negation context.

**Intensifier Amplification:**
```
"good" → +1.0
"very good" → +1.5 (amplified by 1.5x)
"extremely good" → +2.0 (amplified by 2.0x)
```

#### 3. **Normalization**
```python
normalized_score = raw_score / sentiment_word_count
```
This prevents longer messages from having unfairly high absolute scores.

#### 4. **Classification Thresholds**
```
Score > 0.3  → Positive
Score < -0.3 → Negative
Otherwise    → Neutral
```

#### 5. **Confidence Calculation**
```python
confidence = min(abs(normalized_score) / 2.0, 1.0)
```
Indicates how strongly the sentiment is expressed.

### Conversation-Level Analysis (Tier 1)

The overall sentiment is calculated as:
```python
overall_score = sum(all_message_scores) / message_count
```

Additional metrics:
- **Sentiment Distribution**: Percentage breakdown of message types
- **Interpretation**: Contextual explanation of the emotional tone

### Trend Analysis (Tier 2 Enhancement)

Compares first half vs second half of conversation:
```python
trend_direction = second_half_avg - first_half_avg

if diff > 0.5:  → "Improving"
if diff < -0.5: → "Declining"
else:           → "Stable"
```

## 🎁 Innovations & Enhancements

### 1. **Weighted Lexicon System**
Unlike simple positive/negative word lists, our system assigns different weights:
- Basic words (good/bad): ±1.0
- Strong words (excellent/terrible): ±2.0
- Contextual words (thanks): +0.8

### 2. **Multi-Level Context Analysis**
- Backward scanning for negations (3-word window)
- Forward scanning for intensifiers
- Combined negation + intensifier handling

### 3. **Adaptive Response System**
Responses vary based on:
- Current sentiment
- Conversation history length
- Specific keywords detected
- Anti-repetition tracking

### 4. **Comprehensive Reporting**
The final report includes:
- Statement-by-statement breakdown
- Aggregate statistics
- Trend analysis
- Human-readable interpretations
- Percentage distributions

### 5. **Production-Ready Features**
- Error handling and input validation
- Timestamp tracking
- Modular architecture for easy extension
- Comprehensive test coverage
- Clean separation of concerns

## 📁 Project Structure

```
sentiment-chatbot/
├── chatbot.py              # Main application
├── test_chatbot.py         # Test suite
├── README.md               # This file
├── requirements.txt        # Dependencies
└── .gitignore             # Git ignore file
```

## 🔧 Technologies Used

### Core
- **Python 3.7+**: Main programming language
- **Regular Expressions**: Text preprocessing and tokenization
- **datetime**: Timestamp and duration tracking

### Testing
- **pytest**: Testing framework
- **pytest-cov** (optional): Code coverage analysis

### Why These Technologies?

1. **Pure Python**: No external NLP libraries required, making it:
   - Lightweight and fast
   - Easy to deploy
   - Fully transparent and customizable
   - No model training required

2. **Lexicon-Based Approach**: Chosen over ML models because:
   - Interpretable results
   - No training data required
   - Deterministic behavior
   - Instant predictions
   - Easy to update and maintain

3. **Modular Architecture**: Enables:
   - Easy unit testing
   - Component replacement
   - Feature extension
   - Code reusability

## 🔄 Implementation Status

| Feature | Status | Tier |
|---------|--------|------|
| Conversation history | ✅ Complete | 1 |
| Conversation-level analysis | ✅ Complete | 1 |
| Final sentiment report | ✅ Complete | 1 |
| Statement-level analysis | ✅ Complete | 2 |
| Real-time sentiment display | ✅ Complete | 2 |
| Sentiment trend tracking | ✅ Complete | 2 |
| Confidence scoring | ✅ Complete | Bonus |
| Contextual responses | ✅ Complete | Bonus |
| Comprehensive tests | ✅ Complete | Bonus |
| Negation handling | ✅ Complete | Bonus |
| Intensifier detection | ✅ Complete | Bonus |

## 🚀 Future Enhancements

Potential improvements for production deployment:

1. **Machine Learning Integration**
   - Train custom sentiment models on domain-specific data
   - Use transformers (BERT, RoBERTa) for better context understanding

2. **Multi-Language Support**
   - Add language detection
   - Implement multilingual sentiment lexicons

3. **Emotion Detection**
   - Extend beyond positive/negative/neutral
   - Detect specific emotions (joy, anger, surprise, etc.)

4. **Persistence Layer**
   - Save conversation history to database
   - Enable conversation retrieval and analysis

5. **Web Interface**
   - REST API for integration
   - Web-based chat interface
   - Real-time sentiment visualization

6. **Advanced Analytics**
   - Topic modeling
   - Entity recognition
   - Intent classification

## 📝 License

This project is provided as-is for educational and evaluation purposes.

## 👥 Contributing

This is an assignment submission. For production use, consider:
- Adding type hints throughout
- Implementing async support for scalability
- Adding logging framework
- Creating configuration management
- Adding API documentation (Swagger/OpenAPI)

## 📧 Contact

For questions about this implementation, please refer to the assignment guidelines or contact the developer through the appropriate channels.

---

**Built with ❤️ for the Sentiment Analysis Chatbot Assignment**