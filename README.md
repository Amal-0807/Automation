# Gmail to Pushbullet Notification Script

This Google Apps Script checks for new unread emails in your Gmail inbox, and when it finds one, it sends a push notification to your devices using [Pushbullet](https://www.pushbullet.com/). This allows you to get instant alerts for important emails without needing to keep your email client open.

This solution is completely serverless and runs entirely within your Google account, so it is **100% free**.

## Features

*   **Real-time Notifications:** Get instant push notifications for new emails.
*   **Serverless:** No need to manage a server or pay for hosting.
*   **Easy to Set Up:** The entire process takes less than 10 minutes.
*   **Customizable:** You can easily modify the script to change the notification format or add more complex filtering logic.

## Setup Instructions

Follow these steps to get the script up and running.

### Step 1: Get Your Pushbullet Access Token

1.  If you don't already have one, create a free account at [Pushbullet.com](https://www.pushbullet.com/).
2.  Install the Pushbullet app on your phone (iOS or Android) and log in.
3.  Go to your Pushbullet **Settings** page and click on the **Account** tab, or go directly to [this link](https://www.pushbullet.com/#settings/account).
4.  Click the **Create Access Token** button. Your token will be a long string of letters and numbers (e.g., `o.xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`).
5.  **Copy this token** and save it somewhere safe. You'll need it in a later step.

### Step 2: Create the Google Apps Script

1.  Go to the Google Apps Script dashboard: [script.google.com/home](https://script.google.com/home).
2.  Click on the **New project** button in the top-left corner.
3.  You will be taken to a new script editor. Click on **Untitled project** at the top and give your project a name, like "Gmail to Pushbullet".
4.  Delete the placeholder code in the `Code.gs` file.
5.  Copy the entire contents of the `Code.gs` file from this repository and paste it into the script editor.

### Step 3: Configure the Script

1.  In the script editor, find this line at the top of the file:
    ```javascript
    var PUSHBULLET_ACCESS_TOKEN = "YOUR_PUSHBULLET_ACCESS_TOKEN";
    ```
2.  Replace `"YOUR_PUSHBULLET_ACCESS_TOKEN"` with the actual Access Token you copied from the Pushbullet website. Make sure to keep the quotes around the token.

### Step 4: Set Up the Trigger

The trigger will automatically run your script every few minutes to check for new emails.

1.  In the left-hand menu of the script editor, click on the **Triggers** icon (it looks like a clock).
2.  Click the **Add Trigger** button in the bottom-right corner.
3.  Configure the trigger with the following settings:
    *   **Choose which function to run:** `checkNewEmails`
    *   **Choose which deployment to run:** `Head`
    *   **Select event source:** `Time-driven`
    *   **Select type of time-based trigger:** `Minutes timer`
    *   **Select minute interval:** `Every 5 minutes` (or your preferred interval)
4.  Click **Save**.

### Step 5: Authorize the Script

When you save the trigger, Google will ask you to authorize the script to access your Gmail account. This is a necessary step.

1.  A "Authorization required" pop-up will appear. Choose the Google account you want to use.
2.  You will see a "Google hasn't verified this app" warning. This is normal because you are the developer. Click **Advanced**, and then click **Go to [Your Project Name] (unsafe)**.
3.  A final screen will ask for permission to "Read, compose, send, and permanently delete all your email from Gmail". The script only reads and marks emails as read, but these are the standard permissions. Click **Allow**.

## That's It!

You're all set up. From now on, the script will check for new emails every 5 minutes, and you'll get a push notification on your phone whenever a new one arrives.
