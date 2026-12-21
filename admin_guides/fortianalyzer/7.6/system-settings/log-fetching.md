---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "System Settings"
title: "Log Fetching"
pages: [554, 559]
---

# Log Fetching

<!-- page 554 -->

Log fetching is used to retrieve archived logs from one FortiAnalyzer device to another. This allows administrators to run queries and reports against historic data, which can be useful for forensic analysis.

The fetching FortiAnalyzer can query the server FortiAnalyzer and retrieve the log data for a specified device and time period, based on specified filters. The retrieved data are then indexed, and can be used for data analysis and reports.

Log fetching can only be done on two FortiAnalyzer devices running the same firmware. A FortiAnalyzer device can be either the fetch server or the fetching client, and it can perform both roles at the same time with different FortiAnalyzer devices. Only one log fetching session can be established at a time between two FortiAnalyzer devices.

The basic steps for fetching logs are:

**1.** On the client, create a fetching profile. See Fetching profiles on page 554. **2.** On the client, send the fetch request to the server. See Fetch requests on page 556. **3.** If this is the first time fetching logs with the selected profile, or if any changes have been made to the devices and/or ADOMs since the last fetch, on the client, sync devices and ADOMs with the server. See Synchronizing devices and ADOMs on page 557. **4.** On the server, review the request, then either approve or reject it. See Request processing on page 557. **5.** Monitor the fetch process on either FortiAnalyzer. See Fetch monitoring on page 558. **6.** On the client, wait until the database is rebuilt before using the fetched data for analysis.

## Fetching profiles

Fetching profiles can be managed from the *Profiles* tab on the *System Settings > Advanced > Log Fetch* pane.

<!-- page 555 -->

Profiles can be created, edited, and deleted as required. The profile list shows the name of the profile, as well as the IP address of the server it fetches from, the server and local ADOMs, and the administrator name on the fetch server.

**To create a new fetching profile:**

**1.** On the client, go to *System Settings > Advanced > Log Fetch*. **2.** Select the *Profiles* tab, then click *Create New* in the toolbar, or right-click and select *Create New* from the menu. The *Create New Profile* dialog box opens.

**3.** Configure the following settings, then click *OK* to create the profile.

| **Name** | Enter a name for the profile. |
|---|---|
| **Server IP** | Enter the IP address of the fetch server. |
| **User** | Enter the username of an administrator on the fetch server, which, together with the password, authenticates the fetch client's access to the fetch server. |
| **Password** | Enter the administrator's password, which, together with the username, authenticates the fetch client's access to the fetch server. |
| **Peer Certificate CN** | Enter the certificate common name of the server. |

The fetch server administrator user name and password must be for an administrator with either a *Standard_User* or *Super_User* profile.

**To edit a fetching profile:**

**1.** Go to *System Settings > Advanced > Log Fetch > Profiles*. **2.** Double-click on a profile, right-click on a profile then select *Edit*, or select a profile then click *Edit* in the toolbar. The *Edit Profile* pane opens. **3.** Edit the settings as required, then click *OK* to apply your changes.

**To delete a fetching profile or profiles:**

**1.** Go to *System Settings > Advanced > Log Fetch > Profiles*. **2.** Select the profile or profiles you need to delete. **3.** Click *Delete* in the toolbar, or right-click and select *Delete*. **4.** Click *OK* in the confirmation dialog box to delete the selected profile or profiles.

<!-- page 556 -->

## Fetch requests

A fetch request requests archived logs from the fetch server configured in the selected fetch profile. When making the request, the ADOM on the fetch server the logs are fetched from must be specified. An ADOM on the fetching client must be specified or, if needed, a new one can be created. If logs are being fetched to an existing local ADOM, you must ensure the ADOM has enough disk space for the incoming logs.

The data policy for the local ADOM on the client must also support fetching logs from the specified time period. It must keep both archive and analytics logs long enough so they will not be deleted in accordance with the policy. For example: Today is July 1, the ADOM's data policy is configured to keep analytics logs for 30 days (June 1 - 30), and you need to fetch logs from the first week of May. The data policy of the ADOM must be adjusted to keep analytics and archive logs for at least 62 days to cover the entire time span. Otherwise, the fetched logs will be automatically deleted after they are fetched.

**To send a fetch request:**

**1.** On the fetch client, go to *System Settings > Advanced > Log Fetch > Profiles*. **2.** Select the profile then click *Request Fetch* in the toolbar, or right-click and select *Request Fetch* from the menu. The *Fetch Logs* dialog box opens.

**3.** Configure the following settings, then click *Request Fetch*. The request is sent to the fetch server. The status of the request can be viewed in the *Sessions* tab.

| **Name** | Displays the name of the fetch server you have specified. |
|---|---|
| **Server IP** | Displays the IP address of the server you have specified. |
| **User** | Displays the username of the server administrator you have provided. |
| **Secure Connection** | Select to use SSL connection to transfer fetched logs from the server. |
| **Server ADOM** | Select the ADOM on the server the logs will be fetched from. Only one ADOM can be fetched from at a time. |
| **Local ADOM** | Select the ADOM on the client where the logs will be received. Either select an existing ADOM from the dropdown list, or create a new ADOM by entering a name for it into the field. |
| **Devices** | Add the devices and/or VDOMs that the logs will be fetched from. Up to 256 devices can be added. Click *Select Device*, select devices from the list, then click *OK*. |
| **Enable Filters** | Select to enable filters on the logs that will be fetched. Select *All* or *Any of the Following Conditions* in the *Log messages that* *match* field to control how the filters are applied to the logs. Add filters to the table by selecting the *Log Field*, *Match Criteria*, and *Value* for each filter. |
| **Time Period** | Specify what date and time range of log messages to fetch. |
| **Index Fetch Logs** | If selected, the fetched logs will be indexed in the SQL database of the client once they are received. Select this option unless you want to manually index the fetched logs. |

<!-- page 557 -->

## Synchronizing devices and ADOMs

If this is the first time the fetching client is fetching logs from the device, or if any changes have been made the devices or ADOMs since the last fetch, then the devices and ADOMs must be synchronized with the server.

**To synchronize devices and ADOMs:**

**1.** On the client, go to *System Settings > Advanced > Log Fetch > Profiles*. **2.** Select the profile then click *Sync Devices* in the toolbar, or right-click and select *Sync Devices* from the menu. The *Sync Server ADOM(s) & Device(s)* dialog box opens and shows the progress of the process. Once the synchronization is complete, you can verify the changes on the client. For example, newly added devices in the ADOM specified by the profile.

If a new ADOM is created, the new ADOM will mirror the disk space and data policy of the corresponding server ADOM. If there is not enough space on the client, the client will create an ADOM with the maximum allowed disk space and give a warning message. You can then adjust disk space allocation as required.

### Request processing

After a fetching client has made a fetch request, the request will be listed on the fetch server in the *Received* *Request* section on the *System Settings > Advanced > Log Fetch > Sessions* pane. It will also be available from the notification center in the GUI banner.

Fetch requests can be approved or rejected.

<!-- page 558 -->

**To process the fetch request:**

**1.** Go to the notification center in the GUI banner and click the log fetcher request, or go to *System Settings >* *Advanced > Log Fetch > Sessions*.

**2.** Find the request in the *Received Request* section. You may have to expand the section, or select *Expand All* in the content pane toolbar. The status of the request will be *Waiting for approval*. **3.** Click *Review* to review the request. The *Review Request* dialog box will open.

**4.** Click *Approve* to approve the request, or click *Reject* to reject the request. If you approve the request, the server will start to retrieve the requested logs in the background and send them to the client. If you reject the request, the request will be canceled and the request status will be listed as *Rejected* on both the client and the server.

## Fetch monitoring

The progress of an approved fetch request can be monitored on both the fetching client and the fetch server.

Go to *System Settings > Advanced > Log Fetch > Sessions* to monitor the fetch progress. A fetch session can be paused by clicking *Pause*, and resumed by clicking *Resume*. It can also be canceled by clicking *Cancel*.

Once the log fetching is completed, the status changes to *Done* and the request record can be deleted by clicking *Delete*. The client will start to index the logs into the database.

It can take a long time for the client to finish indexing the fetched logs and make the analyzed data available. A progress bar is shown in the GUI banner; for more information, click on it to open the *Rebuild Log Database* dialog box. Log and report features will not be fully available until the rebuilding process is complete.

You may need to rebuild the ADOM after the transfer is complete depending on the Log Fetch settings.

<!-- page 559 -->

**To perform post fetch actions:**

| Is *Index Fetched* *Logs* enabled in the *Log Fetch* settings? | Yes | The ADOM is rebuilt automatically and the log fetch workflow is complete. |
|---|---|---|

| No | You will need to rebuild ADOM manually from the CLI. |
|---|---|
