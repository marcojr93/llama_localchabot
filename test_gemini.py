# Test script for Gemini integration
# Run this to test if your Gemini API key works correctly

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_gemini():
    """Test Gemini API connection"""
    
    # Check if API key is available
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        print("❌ No Google API key found in environment variables")
        print("💡 Set your API key in .env file: GOOGLE_API_KEY=your_key_here")
        print("🔗 Get your API key at: https://makersuite.google.com/app/apikey")
        return False
    
    try:
        from langchain_google_genai import ChatGoogleGenerativeAI
        
        # Initialize Gemini
        llm = ChatGoogleGenerativeAI(
            google_api_key=api_key,
            model="gemini-pro",
            temperature=0.7
        )
        
        print("✅ Gemini initialized successfully!")
        print(f"📋 Using model: gemini-pro")
        print(f"🔑 API key configured (ends with: ...{api_key[-4:]})")
        
        # Test a simple prompt
        print("\n🧪 Testing with a simple prompt...")
        response = llm.invoke("Say hello in 3 different languages")
        print(f"📝 Response: {response.content[:100]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing Gemini: {str(e)}")
        return False

if __name__ == "__main__":
    print("🔬 Testing Gemini Integration...")
    print("="*50)
    success = test_gemini()
    print("="*50)
    if success:
        print("🎉 Gemini is ready to use in the chat!")
    else:
        print("🚨 Please fix the issues above before using Gemini")