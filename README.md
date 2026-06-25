Discord Scam AI Moderator

This project is a Discord bot that uses a fine-tuned BERT model to detect scam and phishing messages in real time.

The bot analyzes incoming messages and assigns a probability score indicating how likely a message is malicious.

Overview

The system combines a pretrained BERT model with a Discord bot to provide automated moderation against scam messages.

When a message is sent in a server, the bot processes it and predicts whether it is suspicious.

Model

The model is based on:
- bert-base-multilingual-cased
- A fine-tuned classification head for binary scam detection

The model outputs a probability score between 0 and 1.

Bot Behavior

The bot reacts to messages based on prediction confidence:

- High confidence scam messages are flagged and warned
- Moderately suspicious messages are marked as suspicious
- Normal messages are ignored

Input Processing

- Messages are tokenized using BERT tokenizer
- Input is truncated to 128 tokens
- Attention mask is used to ignore padding tokens

Limitations

This system is not perfect and may produce false positives or false negatives.

Possible issues include:
- Misclassification of normal messages as scams
- Failure to detect heavily obfuscated phishing messages
- Sensitivity to threshold tuning
- Dependence on training data quality

The bot should not be used as the only moderation system in production environments.

Usage

1. Train or load the pretrained scam detection model
2. Insert Discord bot token
3. Run the bot
4. Bot monitors messages and applies predictions in real time
