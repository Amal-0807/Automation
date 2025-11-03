# Gmail to Signal

This project is an automation that sends the body of incoming emails from your Gmail account to your Signal account as a message.

## Prerequisites

Before you begin, ensure you have met the following requirements:

*   You have a Gmail account.
*   You have a Signal account.
*   You have Python 3.7+ installed.
*   You have `git` installed.
*   You have a Google Cloud Platform account with the Gmail API enabled.
*   You have `signald` installed and running.

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/your-username/gmail-to-signal.git
cd gmail-to-signal
```

### 2. Install the dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the Gmail API

1.  Go to the [Google Cloud Console](https://console.cloud.google.com/).
2.  Create a new project.
3.  Enable the Gmail API for your project.
4.  Create credentials for a "Desktop app".
5.  Download the `credentials.json` file and place it in the `gmail_to_signal` directory.

When you run the application for the first time, it will open a browser window and ask you to authorize access to your Gmail account. After you authorize it, a `token.json` file will be created in the same directory.

### 4. Link your Signal account

You will need to link your Signal account to `signald`. You can do this by running the following command:

```bash
signaldctl account link --name your-account-name
```

This will generate a QR code that you can scan with your Signal app to link your account.

### 5. Set the environment variables

You will need to set the following environment variables:

*   `SIGNAL_SOCKET_PATH`: The path to the `signald` socket file. The default is `/var/run/signald/signald.sock`.
*   `YOUR_PHONE_NUMBER`: Your phone number in E.164 format (e.g., +1234567890).

You can set these environment variables in your shell or create a `.env` file and use a library like `python-dotenv` to load them.

## Deployment

You can deploy this application on any platform that supports Python and Flask. Here are some options for free deployment:

*   [Heroku](https://www.heroku.com/)
*   [PythonAnywhere](https://www.pythonanywhere.com/)
*   [Render](https://render.com/)

You will need to follow the documentation for your chosen platform to deploy the application.

## Usage

Once the application is deployed, you will need to set up a webhook in your Google Cloud project to receive notifications for new emails.

1.  Go to the [Google Cloud Console](https://console.cloud.google.com/).
2.  Go to the "Pub/Sub" service.
3.  Create a new topic.
4.  Create a new subscription for the topic.
5.  Set the delivery type to "Push" and enter the URL of your deployed application's `/webhook` endpoint.
6.  Go to the Gmail API settings in the Google Cloud Console.
7.  In the "Settings" section, find the "Push notifications" setting.
8.  Enter the name of the Pub/Sub topic you created in the previous step.

Now, whenever you receive a new email in your Gmail account, the body of the email will be sent to your Signal account as a message.
