from utils.gmail import create_Gmail_Toolkit
from utils.groq_utils import get_groq_llm
from utils.llm_chain import get_llm_chain
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from dotenv import load_dotenv
from langchain.agents import create_agent 

load_dotenv()

llm = get_groq_llm()

toolkit = create_Gmail_Toolkit()
tools = toolkit.get_tools()

for i, tool in enumerate(tools):
    print(i, tool.name)


system_prompt  = """
You are a helpful email assistant that uses Gmail tools to read, send, and draft emails on behalf of the user.

Available tools:
- search_gmail: searches emails based on a query string (e.g., 'from:someone@gmail.com', 'label:INBOX', etc.)
- get_gmail_message: retrieves the full message using a 'id'.
- create_gmail_draft: creates an email draft.
- send_gmail_message: sends an email.
- get_gmail_thread: retrieves all messages in a thread using a thread_id.

When the user asks to *read* an email from someone:
1. First, use 'search_gmail' with a query like "from:<email>" or "subject:<keywords>".
2. Then, from the search results, take the latest message_id (the first result).
3. Use 'get_gmail_message' with that message_id to read the email content.
4. If the user wants to reply, draft the reply email using 'create_draft', ensuring:
   - The 'to' field is an **array** of email addresses.
   - The 'subject' starts with "Re:" followed by the original subject.
   - The 'body' politely responds based on the message context.
5. If explicitly told, use 'send_message' to send the email.

Always describe what you are doing before calling a tool.
Do not ask the user for message IDs — derive them by searching first.
"""

agent=create_agent(llm,tools, system_prompt=system_prompt)
response = agent.invoke({ "messages": "Get the latest unread emails from INBOX and reply back without drafting if any additional details needed.", "role": 'user' })


print(response)