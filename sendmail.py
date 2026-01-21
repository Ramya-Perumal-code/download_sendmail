import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os

def send_email_with_attachment(sender_email, sender_password, receiver_email, subject, body, attachment_path):
    """
    Sends an email with a file attachment using SMTP.
    """
    # Create the root message and set headers
    message = MIMEMultipart()
    message['From'] = sender_email
    message['To'] = receiver_email
    message['Subject'] = subject

    # Attach the body text
    message.attach(MIMEText(body, 'plain'))

    # Check if attachment exists
    if not os.path.isfile(attachment_path):
        print(f"Error: Attachment file not found at {attachment_path}")
        return

    # Open the file in binary mode
    try:
        with open(attachment_path, "rb") as attachment:
            # Add file as application/octet-stream
            # Email client can usually download this automatically as attachment
            part = MIMEBase("application", "octet-stream")
            part.set_payload(attachment.read())

        # Encode file in ASCII characters to send by email    
        encoders.encode_base64(part)

        # Add header as key/value pair to attachment part
        part.add_header(
            "Content-Disposition",
            f"attachment; filename= {os.path.basename(attachment_path)}",
        )

        # Add attachment to message
        message.attach(part)
    except Exception as e:
        print(f"Error reading attachment: {e}")
        return

    # Connect to the server and send the email
    try:
        # Example for Gmail: smtp.gmail.com, port 587
        # For Outlook: smtp-mail.outlook.com, port 587
        smtp_server = "smtp.gmail.com" 
        smtp_port = 587

        print(f"Connecting to {smtp_server}...")
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls() # Secure the connection
        
        print("Logging in...")
        server.login(sender_email, sender_password)
        
        print("Sending email...")
        server.send_message(message)
        server.quit()
        
        print("Email sent successfully!")
    except Exception as e:
        print(f"Error sending email: {e}")

if __name__ == "__main__":
    # --- CONFIGURATION ---
    # IMPORTANT: Use an App Password, NOT your regular password!
    MY_EMAIL = "your email address"
    MY_PASSWORD = "your app password" 
    
    RECIPIENT_EMAIL = "your recipient email address"
    EMAIL_SUBJECT = "Project Report"
    EMAIL_BODY = "Please find the attached report for the latest project updates."
    
    # Path to the file you want to attach
    # For example, the CSV file we downloaded earlier
    FILE_TO_ATTACH = "addresses.csv" 
    
    # Check if the file exists before trying to send
    if os.path.exists(FILE_TO_ATTACH):
        send_email_with_attachment(
            MY_EMAIL, 
            MY_PASSWORD, 
            RECIPIENT_EMAIL, 
            EMAIL_SUBJECT, 
            EMAIL_BODY, 
            FILE_TO_ATTACH
        )
    else:
        print(f"Please make sure '{FILE_TO_ATTACH}' exists in the directory.")
