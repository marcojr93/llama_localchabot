# LLM Chat - Quick Start Guide

This guide will help you set up and use the LLM Chat with any of the three supported providers: **OpenAI**, **Google Gemini**, or **Ollama**.

## 🚀 Quick Setup (Choose Your Provider)

### Option 1: OpenAI (Requires API Key + Credits)
```bash
# 1. Get API key from: https://platform.openai.com/api-keys
# 2. Set environment variable
echo OPENAI_API_KEY=your_key_here >> .env

# 3. Run the chat
streamlit run main.py

# 4. In the sidebar:
# - Select "OpenAI"
# - Enter your API key
# - Choose model (gpt-3.5-turbo recommended for cost)
# - Click "Configure Model"
```

### Option 2: Google Gemini (Requires API Key - Free Tier Available)
```bash
# 1. Get API key from: https://makersuite.google.com/app/apikey
# 2. Set environment variable
echo GOOGLE_API_KEY=your_key_here >> .env

# 3. Run the chat
streamlit run main.py

# 4. In the sidebar:
# - Select "Gemini"
# - Enter your API key
# - Choose model (gemini-pro recommended)
# - Click "Configure Model"
```

### Option 3: Ollama (Free - Local Models)
```bash
# 1. Install Ollama: https://ollama.ai
# 2. Download a model
ollama pull llama3.2

# 3. Run the chat
streamlit run main.py

# 4. In the sidebar:
# - Select "Ollama"
# - Choose model (llama3.2 recommended)
# - Click "Configure Model"
```

## 📊 Provider Comparison

| Provider | Cost | Setup | Performance | Privacy | Models |
|----------|------|-------|-------------|---------|--------|
| **OpenAI** | 💰 Paid | Easy | Excellent | Cloud | GPT-3.5, GPT-4 |
| **Gemini** | 🆓/💰 Free tier + Paid | Easy | Excellent | Cloud | Gemini Pro, 1.5 Pro |
| **Ollama** | 🆓 Free | Medium | Good | Local | Llama, Mistral, etc. |

## 🎯 Recommendations

- **For beginners**: Start with **Gemini** (free tier)
- **For best performance**: Use **OpenAI GPT-4**
- **For privacy**: Use **Ollama** (runs locally)
- **For cost-effective**: Use **Gemini** or **Ollama**

## 🔧 Testing Your Setup

Run the test scripts to verify your configuration:

```bash
# Test Gemini (if using Gemini)
python test_gemini.py

# Test Ollama (if using Ollama)
ollama run llama3.2 "Hello, can you respond in English?"
```

## 🚨 Common Issues

### "No API key" errors
- Make sure your `.env` file has the correct variable name
- Restart the Streamlit app after adding environment variables

### Ollama connection errors
- Ensure Ollama is running: `ollama serve`
- Check if model is installed: `ollama list`

### Import errors
- Reinstall dependencies: `pip install -r requirements.txt`

## 🎉 Ready to Chat!

Once configured, you can:
1. Type messages in the chat input
2. View conversation history
3. Monitor statistics in the sidebar
4. Switch between models anytime
5. Clear conversation when needed

Enjoy your AI chat experience! 🤖