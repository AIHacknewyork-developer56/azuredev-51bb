# save as test_scenarios.py
import asyncio
from src.web.app import CitizenAssistantService

async def test_citizen_assistant():
    """Test the citizen assistant with various scenarios."""
    assistant = CitizenAssistantService()
    
    test_queries = [
        "When is my next trash pickup at 123 Main Street?",
        "How do I apply for a business permit?", 
        "Are there any emergency alerts in my area?",
        "What are the park hours for Central Park?",
        "Tell me about recycling guidelines",
        "What permits do I need to open a restaurant?",
        "Is there a holiday schedule for trash pickup?",
        "How do I sign up for emergency notifications?"
    ]
    
    print("🧪 Testing NYC Citizen Assistant\n")
    print("=" * 50)
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n📝 Test {i}: {query}")
        print("-" * 30)
        
        try:
            response = await assistant.process_query(query)
            print(f"🤖 Response: {response[:200]}...")
            print("✅ Success")
        except Exception as e:
            print(f"❌ Error: {str(e)}")
        
        print()

if __name__ == "__main__":
    asyncio.run(test_citizen_assistant())