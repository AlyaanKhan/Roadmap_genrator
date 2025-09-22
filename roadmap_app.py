#!/usr/bin/env python3
"""
Simple Terminal-based Roadmap Recommendation App using Groq API
"""

import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

class RoadmapGenerator:
    def __init__(self):
        """Initialize the Groq client"""
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        self.client = Groq(api_key=api_key)
    
    def generate_roadmap(self, topic):
        """Generate a learning roadmap for the given topic"""
        system_prompt = """You are an expert learning advisor and roadmap creator. 
        Create a comprehensive, structured learning roadmap for any topic the user provides.
        
        Your roadmap should include:
        1. Prerequisites (if any)
        2. Beginner level topics
        3. Intermediate level topics  
        4. Advanced level topics
        5. Practical projects to build
        6. Resources and tools to use
        7. Estimated timeline
        
        Format your response clearly with headers and bullet points.
        Make it actionable and specific."""
        
        user_prompt = f"Create a detailed learning roadmap for: {topic}"
        
        # Try multiple models in case some are deprecated
        models_to_try = [
            "llama-3.1-8b-instant",
            "llama-3.1-70b-versatile", 
            "gemma2-9b-it",
            "gemma-7b-it"
        ]
        
        for model in models_to_try:
            try:
                response = self.client.chat.completions.create(
                    model=model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0.7,
                    max_tokens=2000
                )
                return response.choices[0].message.content
            except Exception as e:
                if "model_decommissioned" in str(e) and model != models_to_try[-1]:
                    continue  # Try next model
                else:
                    return f"Error generating roadmap: {str(e)}"

def main():
    """Main application loop"""
    print("🗺️  Welcome to the Roadmap Generator!")
    print("=" * 50)
    print("Get personalized learning roadmaps for any topic")
    print("Type 'quit' or 'exit' to end the program")
    print("=" * 50)
    
    try:
        generator = RoadmapGenerator()
    except ValueError as e:
        print(f"❌ Error: {e}")
        print("Please set your GROQ_API_KEY in the .env file")
        return
    
    while True:
        try:
            # Get user input
            topic = input("\n📚 What would you like to learn? ").strip()
            
            # Check for exit commands
            if topic.lower() in ['quit', 'exit', 'q']:
                print("👋 Thanks for using Roadmap Generator! Happy learning!")
                break
            
            if not topic:
                print("⚠️  Please enter a valid topic")
                continue
            
            print(f"\n🔄 Generating roadmap for '{topic}'...")
            print("⏳ This may take a few seconds...")
            
            # Generate roadmap
            roadmap = generator.generate_roadmap(topic)
            
            # Display results
            print("\n" + "=" * 60)
            print(f"🗺️  LEARNING ROADMAP: {topic.upper()}")
            print("=" * 60)
            print(roadmap)
            print("=" * 60)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Happy learning!")
            break
        except Exception as e:
            print(f"❌ An error occurred: {str(e)}")
            print("Please try again or contact support if the issue persists.")

if __name__ == "__main__":
    main()