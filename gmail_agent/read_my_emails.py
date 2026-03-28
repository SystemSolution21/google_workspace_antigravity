from pathlib import Path

import gmail_tools

file_path = Path(__file__).parent / "Inbox_Summary" / "summary.txt"
file_path.parent.mkdir(parents=True, exist_ok=True)
emails = gmail_tools.fetch_unread_emails(max_results=20)
with open(file_path, "w") as f:
    for index, email in enumerate(emails):
        f.write(f"Email {index + 1}:\n")
        f.write(f"From: {email['from']}\n")
        f.write(f"Subject: {email['subject']}\n")
        f.write(f"Body: {email['body']}\n")
        f.write("\n")
print(f"Saved to {file_path}")
