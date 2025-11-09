from langchain_community.tools.gmail.utils import (
    build_resource_service,
    get_gmail_credentials,
)
from langchain_google_community import GmailToolkit
CREDENTIAL_FILE = 'credentials.json'
TOKEN_FILE = 'token.json'

def create_Gmail_Toolkit():
    credentials = get_gmail_credentials(
            token_file="token.json",
            scopes=["https://mail.google.com/"],
            client_secrets_file="credentials.json",
        )
    
    print('credentials ', credentials)
    api_resource = build_resource_service(credentials=credentials)
    toolkit = GmailToolkit(api_resource=api_resource)
    
    print("Gmail authentication successful using service account!")
    return toolkit
