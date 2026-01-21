# Email Script with Attachment Guide

This guide explains how to use the `sendmail.py` script to send emails with file attachments.

## How to use the script

### 1. Security Setup (Gmail / Google Workspace)
If you are using a personal Gmail or a **Google Workspace (Organization)** account:
1. Go to your [Google Account](https://myaccount.google.com/).
2. Select **Security**.
3. Under "How you sign in to Google," select **2-Step Verification**.
4. At the bottom of the page, select **App passwords**.
5. Enter a name (e.g., "Python Script") and click **Create**.
6. Copy the 16-character password generated.

> [!NOTE]
> **For Organization Accounts**: If you don't see "App passwords," your IT Administrator may have disabled this feature. You will need to ask them to enable "Allow users to manage their access to less secure apps" or "App Passwords."

### 2. Security Setup (Microsoft 365 / Outlook Organization)
If you are using a **Microsoft 365** organization account:
1. Sign in to your [Microsoft 365 portal](https://myaccount.microsoft.com/).
2. Select **Security info** from the left menu.
3. Select **Add method** > **App password**.
4. Give it a name and copy the password.

> [!IMPORTANT]
> **Admin Approval Required**: In many organizations, a Global Administrator must first enable the "Allow users to create app passwords" setting in the MFA service settings before you can see this option.

### 2. Configure the Script
Open `sendmail.py` and update these variables:
```python
MY_EMAIL = "your-email@gmail.com"
MY_PASSWORD = "your-16-character-app-password" 
RECIPIENT_EMAIL = "recipient@example.com"
FILE_TO_ATTACH = "addresses.csv" # The file you want to send
```

### 3. Run the Script
Once configured, run the script from your terminal:
```bash
python sendmail.py
```

## Features
- **Secure Connection**: Uses `starttls()` to encrypt the connection to the SMTP server.
- **Multipart Support**: Can send both text body and binary attachments.
- **Error Handling**: Includes basic checks for file existence and connection errors.
