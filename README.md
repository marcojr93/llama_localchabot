# LLM Chat - Streamlit + LangChain

An interactive chat application that uses Streamlit for the frontend and LangChain for orchestrating language models (LLMs).

## 🚀 Features

- **User-friendly interface**: Web interface built with Streamlit
- **Multiple LLM providers**: Support for OpenAI, Google Gemini, and Ollama
- **Conversation memory**: Maintains conversation context
- **Flexible configuration**: Adjust temperature, model and other settings
- **Real-time statistics**: Track the number of messages exchanged

## 📋 Requirements

- Python 3.8+
- Streamlit
- LangChain
- python-dotenv

## 🛠️ Installation

1. **Clone or download the project**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables** (optional):
   ```bash
   cp .env.example .env
   ```
   Edit the `.env` file with your credentials.

## 🚀 How to Use

1. **Run the application**:
   ```bash
   streamlit run main.py
   ```

2. **Configure the LLM model**:
   - In the sidebar, choose between OpenAI, Gemini, or Ollama
   - Configure the necessary credentials
   - Click "Configure Model"

3. **Start chatting**:
   - Type your message in the text box
   - Press Enter or click the send button
   - Wait for the AI response

## 🔧 Model Configuration

### OpenAI
- **Requirements**: OpenAI API key
- **Supported models**: gpt-3.5-turbo, gpt-4, gpt-4-turbo-preview
- **Setup**: Enter your API key in the sidebar

### Google Gemini
- **Requirements**: Google AI Studio API key
- **Supported models**: gemini-pro, gemini-pro-vision, gemini-1.5-pro, gemini-1.5-flash
- **Setup**: Get API key at [Google AI Studio](https://makersuite.google.com/app/apikey)
- **Features**: Advanced reasoning, multimodal capabilities (vision models)

### Ollama
- **Requirements**: Ollama server running locally
- **Ollama Installation**: [https://ollama.ai](https://ollama.ai)
- **Supported models**: llama3.2, llama2, mistral, codellama, etc.
- **Default configuration**: http://localhost:11434

## 📁 Project Structure

```
├── main.py              # Main application
├── requirements.txt     # Python dependencies
├── .env.example        # Configuration example
└── README.md           # This file
```

## 🔧 Advanced Settings

### Temperature
- **Value**: 0.0 to 1.0
- **Low (0.0-0.3)**: More focused and deterministic responses
- **Medium (0.4-0.7)**: Balance between creativity and coherence
- **High (0.8-1.0)**: More creative and varied responses

### Conversation Memory
The chat automatically maintains conversation context using LangChain's `ConversationBufferMemory`.

## 🐛 Troubleshooting

### Ollama connection error
- Check if Ollama server is running: `ollama serve`
- Confirm the model is downloaded: `ollama pull llama3.2`
- Verify the base URL in configuration

### OpenAI API error
- Check if the API key is correct
- Confirm there are available credits in your account
- Verify the selected model is available

### Gemini API error
- Check if the Google API key is correct
- Verify the API key has Gemini access enabled
- Ensure you're within the API usage limits

### Dependency issues
- Update pip: `pip install --upgrade pip`
- Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest improvements
- Submit pull requests

## 📝 License

This project is open source and available under the MIT license.