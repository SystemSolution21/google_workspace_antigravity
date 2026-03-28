import base64
from email.message import EmailMessage
from googleapiclient.discovery import build
from auth import authenticate

def get_service():
    creds = authenticate()
    return build('gmail', 'v1', credentials=creds)

def fetch_unread_emails(max_results=5):
    """Fetches text of latest unread emails."""
    print("Connecting to Gmail API...")
    service = get_service()
    results = service.users().messages().list(userId='me', labelIds=['INBOX', 'UNREAD'], maxResults=max_results).execute()
    messages = results.get('messages', [])

    if not messages:
        print("No new unread emails found in your inbox!")
        return []

    email_data = []
    print(f"Fetching {len(messages)} unread messages...")
    for msg in messages:
        msg_id = msg['id']
        msg_details = service.users().messages().get(userId='me', id=msg_id, format='full').execute()
        
        headers = msg_details['payload']['headers']
        subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
        sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown Sender')
        
        # Extract body text
        body = 'No readable text body found.'
        parts = msg_details['payload'].get('parts', [])
        
        # If payload itself has body (simple text email)
        if not parts and 'body' in msg_details['payload'] and 'data' in msg_details['payload']['body']:
            data = msg_details['payload']['body']['data']
            body = base64.urlsafe_b64decode(data).decode('utf-8')
        else:
            # If multipart (HTML + Text), find the text/plain part
            for part in parts:
                if part.get('mimeType') == 'text/plain':
                    data = part['body'].get('data')
                    if data:
                        body = base64.urlsafe_b64decode(data).decode('utf-8')
                        break

        # Clean it up slightly for the terminal
        body_sample = body[:500] + '...' if len(body) > 500 else body
        
        email_data.append({
            'id': msg_id,
            'threadId': msg['threadId'],
            'from': sender,
            'subject': subject,
            'body': body_sample
        })
        
    print("\n📬 Inbox Summary:\n" + "="*30)
    for idx, e in enumerate(email_data):
        print(f"\n{idx+1}. From: {e['from']}")
        print(f"   Subject: {e['subject']}")
        print(f"   Snipped Body: {e['body'].strip().replace('\n', ' ')}")
    
    return email_data

def draft_reply(thread_id, to_email, subject, body_text):
    """Drafts a reply and saves it to the Drafts folder (Does NOT send without confirmation)."""
    service = get_service()
    
    message = EmailMessage()
    message.set_content(body_text)
    message['To'] = to_email
    
    # Prepend Re: if not already there
    if not subject.lower().startswith('re:'):
        subject = f"Re: {subject}"
    message['Subject'] = subject

    encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
    create_message = {
        'message': {
            'raw': encoded_message,
            'threadId': thread_id
        }
    }

    draft = service.users().drafts().create(userId='me', body=create_message).execute()
    print(f"\n✅ Draft successfully created in your Gmail Drafts folder! (Draft ID: {draft['id']})")
    return draft

if __name__ == '__main__':
    # When you run this file directly, it will test fetching your emails
    fetch_unread_emails(max_results=3)
