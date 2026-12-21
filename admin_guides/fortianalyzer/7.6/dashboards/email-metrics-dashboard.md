---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Dashboards"
title: "Email metrics dashboard"
pages: [83, 85]
---

# Email metrics dashboard

<!-- page 83 -->

The *Email Metrics* dashboard correlates FortiMail logs and FortiGate logs to provide visibility for email traffic.

FortiAnalyzer requires FortiMail logs to display this dashboard.

<!-- page 84 -->

Use the time range dropdown and device dropdown to filter all widgets in the dashboard. You can customize which widgets appear in the dashboard as well. After clicking *Edit*, select which widgets should appear using the *Toggle Widget* dropdown. You can also resize and move widgets in this display. Once the changes are complete, click *Save*.

The following widgets are available in *Email Metrics*:

| **Widget** | **Description** |
|---|---|
| **Utilization** | Displays an overview of email traffic in the network. This includes the following: • *Average Emails Processed Per Day* • *Average Emails Bandwidth Per Day* • *Average Emails Size* |
| **Productivity** | Displays data primarily related to mass recipient emails, including *Email* *Flagged as Spam* and *Suspected Newsletter*. This widget also includes a count for E*mails Detected with Adult Content*. |
| **Security** | Displays a summary of threats and attacks originated by emails. This includes the following: • *Known or Suspected Attachment-based Attacks* • *Known or Suspected URL-based Attack* • *Known or Suspected Impersonation-based Threats* |
| **Email Bandwidth** | An area chart that displays the amount of bandwidth used by email traffic, which includes data for inbound emails and spam emails over time. Mouse over the chart to display a tooltip of values for inbound and spam emails at that time. |
| **Email Count** | A stacked bar chart that displays the number of emails over time by inbound emails and spam emails. Mouse over the chart to display a tooltip of values for inbound or spam emails at that sample time. |
| **Top Senders by Email Size** | A pie chart that displays the email accounts which have sent the largest emails by size. Mouse over the chart to display a tooltip of the email account and the amount of emails sent by size and percentage. |
| **Top Recipients by Email Size** | A pie chart that displays the email accounts which have received the largest emails by size. Mouse over the chart to display a tooltip of the email account and the amount of emails received by size and percentage. |
| **Top Recipients by Count** | A race bar chart that displays the top email accounts with highest number of emails received. The chart is animated to show the number of emails for each account over time. |
| **Top Senders by Count** | A race bar chart that displays the top email accounts with highest number of emails sent. The chart is animated to show the number of emails for each account over time. |
| **Top Malware Senders** | Displays email accounts that have sent the highest number of malwares using email. |
| **Widget** | **Description** |
| **Top Phishing Senders** | Displays email accounts with the highest number of attempts to send phishing emails. |
| **Top Spam Senders** | Displays spammer email accounts sorted by email count. |

<!-- page 85 -->
