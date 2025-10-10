import streamlit as st
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.llms import Ollama
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage, AIMessage
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from langchain.prompts import PromptTemplate

# Load environment variables
load_dotenv()

def initialize_session_state():
    """Initialize Streamlit session state"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "memory" not in st.session_state:
        st.session_state.memory = ConversationBufferMemory()
    if "llm" not in st.session_state:
        st.session_state.llm = None
    if "chain" not in st.session_state:
        st.session_state.chain = None

def setup_llm(model_type, **kwargs):
    """Configure LLM model based on selected type"""
    if model_type == "OpenAI":
        api_key = kwargs.get("api_key") or os.getenv("OPENAI_API_KEY")
        model = kwargs.get("model", "gpt-3.5-turbo")
        if not api_key:
            st.error("Please provide an OpenAI API key")
            return None
        return ChatOpenAI(
            api_key=api_key,
            model=model,
            temperature=kwargs.get("temperature", 0.7)
        )
    
    elif model_type == "Ollama":
        model = kwargs.get("model", "llama3.2")
        base_url = kwargs.get("base_url", "http://localhost:11434")
        return Ollama(
            model=model,
            base_url=base_url,
            temperature=kwargs.get("temperature", 0.7)
        )
    
    elif model_type == "Gemini":
        api_key = kwargs.get("api_key") or os.getenv("GOOGLE_API_KEY")
        model = kwargs.get("model", "gemini-pro")
        if not api_key:
            st.error("Please provide a Google API key")
            return None
        return ChatGoogleGenerativeAI(
            google_api_key=api_key,
            model=model,
            temperature=kwargs.get("temperature", 0.7),
            convert_system_message_to_human=True
        )
    
    return None

def create_conversation_chain(llm):
    """Create conversation chain with the LLM model"""
    template = """You are a helpful and friendly assistant. Answer user questions clearly and accurately.

Current conversation:
{history}

User: {input}
Assistant:"""

    prompt = PromptTemplate(
        input_variables=["history", "input"],
        template=template
    )
    
    return ConversationChain(
        llm=llm,
        memory=st.session_state.memory,
        prompt=prompt,
        verbose=True
    )

def main():
    # Page configuration
    st.set_page_config(
        page_title="LLM Chatbot V1.1",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    initialize_session_state()
    
    # Application title
    st.title("🤖 LLM Chatbot V1.1")
    st.markdown("---")
    
    # Sidebar for settings
    with st.sidebar:
        st.header("⚙️ Model Settings")
        
        # Model type selection
        model_type = st.selectbox(
            "Choose LLM type:",
            ["OpenAI", "Ollama", "Gemini"],
            help="Select the LLM provider you want to use"
        )
        
        if model_type == "OpenAI":
            st.subheader("OpenAI Settings")
            api_key = st.text_input(
                "OpenAI API Key:",
                type="password",
                value=os.getenv("OPENAI_API_KEY", ""),
                help="Enter your OpenAI API key"
            )
            model_name = st.selectbox(
                "Model:",
                ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo-preview"],
                help="Select the OpenAI model"
            )
            
        elif model_type == "Ollama":
            st.subheader("Ollama Settings")
            base_url = st.text_input(
                "Ollama Base URL:",
                value="http://localhost:11434",
                help="Ollama server URL"
            )
            
            # Popular model options
            model_options = [
                "llama3.2",      # Latest and recommended
                "llama3.1",      # Previous version
                "llama3",        # Stable version
                "llama2",        # Classic version
                "mistral",       # Fast alternative
                "codellama",     # For coding
                "phi3",          # Small model
                "gemma",         # Google Gemma
                "custom"         # For custom model
            ]
            
            model_selection = st.selectbox(
                "Choose model:",
                model_options,
                help="Select an available model or 'custom' to enter manually"
            )
            
            if model_selection == "custom":
                model_name = st.text_input(
                    "Custom model name:",
                    value="",
                    help="Enter the exact model name (e.g., llama3.2:latest)"
                )
            else:
                model_name = model_selection
                
            # Information about selected model
            if model_name:
                st.info(f"📋 Selected model: **{model_name}**")
                
                # Button to check if model is available
                if st.button("🔍 Check Model", key="check_model"):
                    with st.spinner("Checking model..."):
                        try:
                            import subprocess
                            result = subprocess.run(
                                ["ollama", "list"], 
                                capture_output=True, 
                                text=True, 
                                check=True
                            )
                            if model_name in result.stdout:
                                st.success(f"✅ Model {model_name} is available!")
                            else:
                                st.warning(f"⚠️ Model {model_name} not found. Download with: `ollama pull {model_name}`")
                        except Exception as e:
                            st.error(f"❌ Error checking model: {str(e)}")
                
                # Button to download model if not available
                if st.button(f"⬇️ Download {model_name}", key="download_model"):
                    st.info(f"To download the model, run in terminal: `ollama pull {model_name}`")
        
        elif model_type == "Gemini":
            st.subheader("Gemini Settings")
            api_key = st.text_input(
                "Google API Key:",
                type="password",
                value=os.getenv("GOOGLE_API_KEY", ""),
                help="Enter your Google AI Studio API key"
            )
            
            # Gemini model options
            gemini_models = [
                "gemini-pro",           # Standard Gemini Pro
                "gemini-pro-vision",    # Gemini Pro with vision capabilities
                "gemini-1.5-pro",       # Latest Gemini 1.5 Pro
                "gemini-1.5-flash"      # Faster Gemini 1.5 Flash
            ]
            
            model_name = st.selectbox(
                "Model:",
                gemini_models,
                help="Select the Gemini model"
            )
            
            # Information about selected model
            st.info(f"📋 Selected model: **{model_name}**")
            
            # Model descriptions
            model_descriptions = {
                "gemini-pro": "Standard Gemini Pro model for text generation",
                "gemini-pro-vision": "Gemini Pro with image understanding capabilities",
                "gemini-1.5-pro": "Latest Gemini 1.5 Pro with improved performance",
                "gemini-1.5-flash": "Faster Gemini 1.5 model optimized for speed"
            }
            
            if model_name in model_descriptions:
                st.caption(model_descriptions[model_name])
            
            # API key validation
            if api_key:
                st.success("✅ API key provided")
            else:
                st.warning("⚠️ Please provide a Google API key to use Gemini")
                st.info("Get your API key at: https://makersuite.google.com/app/apikey")
        
        # General settings
        temperature = st.slider(
            "Temperature:",
            min_value=0.0,
            max_value=1.0,
            value=0.7,
            step=0.1,
            help="Controls creativity of responses"
        )
        
        # Button to configure model
        if st.button("🔧 Configure Model", type="primary"):
            with st.spinner("Configuring model..."):
                if model_type == "OpenAI":
                    llm = setup_llm(
                        model_type,
                        api_key=api_key,
                        model=model_name,
                        temperature=temperature
                    )
                elif model_type == "Ollama":
                    llm = setup_llm(
                        model_type,
                        model=model_name,
                        base_url=base_url,
                        temperature=temperature
                    )
                elif model_type == "Gemini":
                    llm = setup_llm(
                        model_type,
                        api_key=api_key,
                        model=model_name,
                        temperature=temperature
                    )
                
                if llm:
                    st.session_state.llm = llm
                    st.session_state.chain = create_conversation_chain(llm)
                    st.success(f"✅ {model_type} model configured successfully!")
                else:
                    st.error("❌ Error configuring model")
        
        # Model status
        st.markdown("---")
        if st.session_state.llm:
            st.success(f"🟢 {model_type} model active")
        else:
            st.warning("🔴 No model configured")
        
        # Clear conversation button
        if st.button("🗑️ Clear Conversation"):
            st.session_state.messages = []
            st.session_state.memory.clear()
            st.rerun()
    
    # Main chat area
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Messages container
        chat_container = st.container()
        
        # Display existing messages
        with chat_container:
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
        
        # User input
        if prompt := st.chat_input("Type your message..."):
            if not st.session_state.llm:
                st.error("⚠️ Please configure an LLM model first in the sidebar.")
            else:
                # Add user message
                st.session_state.messages.append({"role": "user", "content": prompt})
                
                # Display user message
                with st.chat_message("user"):
                    st.markdown(prompt)
                
                # Generate assistant response
                with st.chat_message("assistant"):
                    with st.spinner("Thinking..."):
                        try:
                            response = st.session_state.chain.predict(input=prompt)
                            st.markdown(response)
                            
                            # Add response to history
                            st.session_state.messages.append({
                                "role": "assistant", 
                                "content": response
                            })
                        
                        except Exception as e:
                            error_msg = f"Error generating response: {str(e)}"
                            st.error(error_msg)
                            st.session_state.messages.append({
                                "role": "assistant",
                                "content": error_msg
                            })
    
    with col2:
        st.subheader("📊 Statistics")
        st.metric("Messages", len(st.session_state.messages))
        
        if st.session_state.messages:
            user_msgs = len([m for m in st.session_state.messages if m["role"] == "user"])
            assistant_msgs = len([m for m in st.session_state.messages if m["role"] == "assistant"])
            st.metric("Questions", user_msgs)
            st.metric("Responses", assistant_msgs)

if __name__ == "__main__":
    main()