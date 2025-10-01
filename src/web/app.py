# save as src/web/app.py
from flask import Flask, render_template, request, jsonify, session
import semantic_kernel as sk
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion
import os
from dotenv import load_dotenv
import uuid
import asyncio
from src.plugins.document_retrieval_plugin import DocumentRetrievalPlugin
from src.plugins.scheduling_plugin import SchedulingPlugin
from src.plugins.alerts_plugin import AlertsPlugin

load_dotenv()

app = Flask(__name__)
app.secret_key = os.urandom(24)

class CitizenAssistantService:
    def __init__(self):
        self.kernel = sk.Kernel()
        
        # Add Azure OpenAI chat completion service
        self.kernel.add_service(AzureChatCompletion(
            deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_key=os.getenv("AZURE_OPENAI_API_KEY")
        ))
        
        # Import plugins
        self.kernel.add_plugin(DocumentRetrievalPlugin(), plugin_name="DocumentRetrieval")
        self.kernel.add_plugin(SchedulingPlugin(), plugin_name="Scheduling")
        self.kernel.add_plugin(AlertsPlugin(), plugin_name="Alerts")
        
        # Create a planner
        self.planner = sk.planning.SequentialPlanner(kernel=self.kernel)

    async def process_query(self, user_message: str, conversation_history: list = None) -> str:
        """Process user query and return response."""
        try:
            # Create context with conversation history
            context_vars = sk.ContextVariables()
            context_vars["input"] = user_message
            
            # Add conversation history to context
            if conversation_history:
                history_text = "\n".join([f"User: {msg['user']}\nAssistant: {msg['assistant']}" 
                                        for msg in conversation_history[-3:]])  # Last 3 exchanges
                context_vars["conversation_history"] = history_text
            
            # Create a prompt that guides the AI to use appropriate plugins
            system_prompt = """You are a helpful NYC citizen assistant. You can help with:
1. City service information (use DocumentRetrieval plugin)
2. Trash/recycling schedules (use Scheduling plugin)  
3. Emergency alerts and notifications (use Alerts plugin)

Always be helpful, accurate, and direct citizens to call 311 for issues you cannot resolve.
If you need to search for information, use the appropriate plugin functions.

Current user query: {input}

{conversation_history}"""

            # Execute the query using semantic functions
            if "trash" in user_message.lower() or "pickup" in user_message.lower():
                # Direct to scheduling plugin
                result = await self.kernel.invoke_function(
                    plugin_name="Scheduling",
                    function_name="get_trash_schedule",
                    address=user_message
                )
            elif "recycl" in user_message.lower():
                result = await self.kernel.invoke_function(
                    plugin_name="Scheduling", 
                    function_name="get_recycling_info"
                )
            elif "alert" in user_message.lower() or "emergency" in user_message.lower():
                result = await self.kernel.invoke_function(
                    plugin_name="Alerts",
                    function_name="get_emergency_alerts",
                    area=""
                )
            elif "permit" in user_message.lower() or "license" in user_message.lower():
                result = await self.kernel.invoke_function(
                    plugin_name="DocumentRetrieval",
                    function_name="search_city_services", 
                    query=user_message
                )
            else:
                # General search
                result = await self.kernel.invoke_function(
                    plugin_name="DocumentRetrieval",
                    function_name="search_city_services",
                    query=user_message
                )
                
            return str(result)
            
        except Exception as e:
            return f"I apologize, but I encountered an error processing your request. Please try again or call 311 for assistance. Error: {str(e)}"

# Initialize the service
assistant_service = CitizenAssistantService()

@app.route('/')
def index():
    """Main chat interface."""
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages."""
    try:
        data = request.json
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Please enter a message'}), 400
        
        # Get conversation history from session
        conversation_history = session.get('conversation_history', [])
        
        # Process the query
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        response = loop.run_until_complete(
            assistant_service.process_query(user_message, conversation_history)
        )
        
        # Update conversation history
        conversation_history.append({
            'user': user_message,
            'assistant': response
        })
        
        # Keep only last 10 exchanges
        session['conversation_history'] = conversation_history[-10:]
        
        return jsonify({
            'response': response,
            'session_id': session['session_id']
        })
        
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy', 'service': 'NYC Citizen Assistant'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)