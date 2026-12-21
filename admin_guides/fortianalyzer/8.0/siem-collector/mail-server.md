---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "SIEM Collector"
title: "Mail Server"
pages: [596, 598]
---

# Mail Server

<!-- page 596 -->

A mail server allows the FortiAnalyzer to send email messages, such as notifications when reports are run or specific events occur. Mail servers can be added, edited, deleted, and tested.

Go to System *Settings > Advanced > Mail Server* to configure SMTP mail server settings.

If an existing mail server is in use, the delete icon is removed and the mail server entry cannot be deleted.

**To add a mail server:**

**1.** Go to *System Settings > Advanced > Mail Server*. **2.** Click *Create New* in the toolbar. The *Create New Mail Server Settings* pane opens.

**3.** Configure the following settings and then select *OK* to create the mail server.

| **Option** | **Description** |
|---|---|
| **SMTP Server Name** | Enter a name for the SMTP server. |
| **Mail Server** | Enter the mail server information. |
| **SMTP Server Port** | Enter the SMTP server port number. The default port is 25. |
| **Enable Authentication** | Enable or disable authentication. |
| **Option** | **Description** |

| **Authentication** **Type** | If authentication is enabled, select the authentication type: *Basic* or *OAuth2*. |
|---|---|
| **E-Mail Account** | Enter an email account for authentication. |
| **Password** | Enter the email account password. This option is only available for *Basic* authentication. |
| **Authorization** **Server** | Enter the OAuth2 authentication server. This option is only available for *OAuth2* authentication. |
| **Auth Client ID** | Enter the OAuth2 client ID. This option is only available for *OAuth2* authentication. |
| **Auth Client** **Secret** | Enter the OAuth2 client secret. This option is only available for *OAuth2* authentication. |
| **Auth Scope** | Enter the OAuth2 authentication scope. This option is only available for *OAuth2* authentication. |

| **From (Optional)** | Optionally, set the default username for sending. |
|---|---|

<!-- page 597 -->

**To edit a mail server:**

**1.** Go to *System Settings > Advanced > Mail Server*. **2.** Double-click on a server, right-click on a server and then select *Edit* from the menu, or select a server then click *Edit* in the toolbar. The *Edit Mail Server Settings* pane opens. **3.** Edit the settings as required, and then click *OK* to apply the changes.

**To test the mail server:**

**1.** Go to *System Settings > Advanced > Mail Server*. **2.** Select the server you need to test. **3.** Click *Test* from the toolbar, or right-click and select *Test*. **4.** Type the email address you would like to send a test email to and click *OK*. A confirmation or failure message will be displayed. **5.** Click *OK* to close the confirmation dialog box.

**To delete a mail server or servers:**

**1.** Go to *System Settings > Advanced > Mail Server*. **2.** Select the server or servers you need to delete. **3.** Click *Delete* in the toolbar, or right-click and select *Delete*. **4.** Click *OK* in the confirmation box to delete the server.

<!-- page 598 -->
