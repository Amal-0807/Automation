// To get your Pushbullet Access Token, go to https://www.pushbullet.com/#settings/account
var PUSHBULLET_ACCESS_TOKEN = "YOUR_PUSHBULLET_ACCESS_TOKEN";

function checkNewEmails() {
  // Get all unread emails in the inbox
  var threads = GmailApp.getInboxThreads(0, 50); // Process up to 50 unread threads

  for (var i = 0; i < threads.length; i++) {
    var thread = threads[i];
    if (thread.isUnread()) {
      var messages = thread.getMessages();
      for (var j = 0; j < messages.length; j++) {
        var message = messages[j];
        if (message.isUnread()) {
          var subject = message.getSubject();
          var from = message.getFrom();
          var body = message.getPlainBody();

          // Truncate the body to a reasonable length to avoid very long messages
          if (body.length > 4000) {
            body = body.substring(0, 4000) + "...";
          }

          var notificationTitle = "New Email: " + subject;
          var notificationBody = "From: " + from + "\n\n" + body;

          sendPushbulletNotification(notificationTitle, notificationBody);

          // Mark the message as read so it's not processed again
          message.markRead();
        }
      }
    }
  }
}

function sendPushbulletNotification(title, body) {
  if (PUSHBULLET_ACCESS_TOKEN === "YOUR_PUSHBULLET_ACCESS_TOKEN") {
    Logger.log("Please set your Pushbullet Access Token in the script.");
    return;
  }

  var url = "https://api.pushbullet.com/v2/pushes";

  var headers = {
    "Authorization": "Bearer " + PUSHBULLET_ACCESS_TOKEN,
    "Content-Type": "application/json"
  };

  var data = {
    "type": "note",
    "title": title,
    "body": body
  };

  var options = {
    "method": "post",
    "headers": headers,
    "payload": JSON.stringify(data),
    "muteHttpExceptions": true
  };

  var response = UrlFetchApp.fetch(url, options);
  Logger.log(response.getContentText());
}
