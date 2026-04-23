## Run Locally

1. Clone the repo
2. Create a virtual environment
3. Install dependencies:
   pip install -r requirements.txt
4. Add your OPENAI_API_KEY to .env
5. Run:
   python app.py
Archeitecture Explanation
Here is a more advanced **~200-word architecture explanation** you can use for better marks:

The AutoStream chatbot is designed as a modular conversational AI system that simulates a real-world social-to-lead workflow. The architecture is divided into four main layers: user interface, agent logic, knowledge retrieval, and tool execution.

The user interacts with the system through the application layer, which captures input and displays responses. This input is forwarded to the agent layer, which acts as the central decision-making component. The agent performs intent detection to classify whether the message is a greeting, a product or pricing inquiry, or a high-intent lead request. Based on the detected intent, the system routes the conversation to the appropriate next step.

For knowledge retrieval, the chatbot uses a local knowledge base containing AutoStream pricing, features, and company policies. This ensures that responses are grounded in predefined business information and remain accurate and consistent. In a more advanced implementation, this layer can be extended using LangChain and LangGraph for structured RAG workflows and better state management.

The system also maintains conversation state across multiple turns, storing key lead details such as name, email, and creator platform. Once all required information is collected, the tool execution layer triggers the mock lead capture function. This architecture demonstrates intent handling, retrieval, memory, and controlled action execution in one workflow.
WhatsApp Deplyment question
Explain how wouldyou intregret this agent with wahtsapp usinb webhooks
Here is a clear answer you can put in your README:

To integrate this agent with WhatsApp, I would use the WhatsApp Business Platform, where messages are sent through the API and incoming events are delivered to my backend through webhooks. Meta’s documentation explains that the Cloud API is used for sending messages, while Webhooks notify the application whenever a user sends a message or when message delivery/status updates occur.

The deployment flow would work like this: first, I would create a backend service using Flask or FastAPI and host it on a public URL. In development, this public URL can be exposed temporarily with a tunneling tool such as ngrok, while in production it would be deployed on a cloud server. Meta’s getting-started guide for WhatsApp Cloud API includes setting up a test webhook endpoint as part of the initial set.

When a user sends a WhatsApp message, WhatsApp would send a webhook POST request containing the message payload to my backend. The backend would extract the sender’s phone number and text, then pass that text into the AutoStream agent. The agent would perform intent detection, retrieve pricing or policy information from the local knowledge base, and decide whether the user is a high-intent lead. Meta’s webhook reference confirms that message payloads are delivered as JSON through webhook notifications.

To maintain conversation memory, I would map each WhatsApp phone number to a session record in a database or cache. That session would store chat state such as detected intent, whether the user is already qualified, and any collected details like name, email, and creator platform. This allows the system to continue the conversation naturally across multiple turns even if the webhook receives messages one by one. This stateful design is an implementation choice based on the assignment’s memory requirement.

If the user asks about pricing, the backend would call the retrieval component and send the answer back to the user through the WhatsApp API. If the user shows high intent, the backend would ask for missing details one at a time. Once name, email, and platform are all collected, the backend would trigger the `mock_lead_capture()` function and optionally store the lead in a CRM, spreadsheet, or database. This matches the assignment requirement that the tool must not be triggered before all three values are available.

Finally, the backend would send the bot’s reply back to the user through the WhatsApp sending API. In a production setup, I would also verify webhook authenticity, log errors, and handle delivery status events so the system is secure and reliable. Meta documents both webhook events and status message callbacks for this type of integration.

A simple architecture is:

*WhatsApp User → WhatsApp API/Webhook → Backend (Flask/FastAPI) → Intent + RAG + State + Lead Tool → WhatsApp Reply API*

