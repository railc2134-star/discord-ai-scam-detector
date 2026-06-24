import discord
import torch
import torch.nn as nn
import json
import re
from transformers import BertTokenizer, BertModel

discord_token ="your_discord_token_here"
tokenizer = BertTokenizer.from_pretrained('bert-base-multilingual-cased')
model = BertModel.from_pretrained('bert-base-multilingual-cased')
def berttoken(x):
    encoded = tokenizer(
        x,
        padding=True,
        truncation=True,
        max_length=128,
        return_tensors='pt'
    ) 
    input_ids = encoded['input_ids'] 
    attention_mask = encoded['attention_mask']
    return input_ids,attention_mask

class scamBert(nn.Module):
    def __init__(self, ):
        super().__init__()
        self.bert=BertModel.from_pretrained('bert-base-multilingual-cased')
        self.classifier=nn.Linear(768,1)
    def forward(self, input_ids, attention_mask):
        output=self.bert(input_ids=input_ids, attention_mask=attention_mask)
        cls = output.last_hidden_state[:, 0, :]
        return self.classifier(cls)

brain = scamBert()
brain.load_state_dict(torch.load("bertscam1.pth", map_location="cpu"))
brain.eval()
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f" ScamBrain is online!")
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    X,mask=berttoken(message.content)
    with torch.no_grad():
        output = brain(X, mask)
        prediction =  torch.sigmoid(output).item()
    
    print(f"Scam probability: {prediction*100:.2f}%")
    
    if prediction >= 0.9:
        await message.channel.send(
            f" {message.author.mention} AI detected {prediction*100:.2f}% scam probability. Message deleted."
        )
    elif prediction >= 0.75:
        await message.channel.send(
            f" {message.author.mention} Suspicious message detected. AI confidence: {prediction*100:.2f}%"
        )

bot.run(discord_token)