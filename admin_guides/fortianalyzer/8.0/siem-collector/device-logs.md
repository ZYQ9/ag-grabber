---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "SIEM Collector"
title: "Device logs"
pages: [601, 606]
---

# Device logs

<!-- page 601 -->

The FortiAnalyzer allows you to log system events to disk. You can control device log file size and the use of the FortiAnalyzer unit’s disk space by configuring log rolling and scheduled uploads to a server.

As the FortiAnalyzer unit receives new log items, it performs the following tasks:

- Verifies whether the log file has exceeded its file size limit.

- Checks to see if it is time to roll the log file if the file size is not exceeded.

When a current log file (`tlog.log`) reaches its maximum size, or reaches the scheduled time, the FortiAnalyzer unit rolls the active log file by renaming the file. The file name will be in the form of `xlog.N.log` (for example, `tlog.1252929496.log`), where `x` is a letter indicating the log type and `N` is a unique number corresponding to the time the first log entry was received. The file modification time will match the time when the last log was received in the log file.

Once the current log file is rolled into a numbered log file, it will not be changed. New logs will be stored in the new current log called `tlog.log`. If log uploading is enabled, once logs are uploaded to the remote server or downloaded via the GUI, they are in the following format:

```
FG3K6A3406600001-tlog.1252929496.log-2017-09-29-08-03-54.zst
```

If you have enabled log uploading, you can choose to automatically delete the rolled log file after uploading, thereby freeing the amount of disk space used by rolled log files. If the log upload fails, such as when the FTP server is unavailable, the logs are uploaded during the next scheduled upload.

Log rolling and uploading can be enabled and configured using the GUI or CLI.

## Configuring rolling and uploading of logs using the GUI

Go to *System Settings > Advanced > Device Log Setting* to configure device log settings.

<!-- page 602 -->

Configure the following settings, and then select *Apply*:

> **Registered Device Logs**

| **Roll log file when size exceeds** | Enter the log file size, from 10 to 1000MB. Default: 200MB. |
|---|---|
| **Roll log files at scheduled time** | Select to roll logs daily or weekly. • *Daily*: select the hour and minute value in the dropdown lists. • *Weekly*: select the day, hour, and minute value in the dropdown lists. |
| **Upload logs using a standard** **file transfer protocol** | Select to upload logs and configure the following settings. |

| **Upload Server Type** | Select one of *FTP*, *SFTP*, or *SCP*. |
|---|---|
| **Upload Server IP** | Enter the IP address of the upload server. |
| **User Name** | Enter the username used to connect to the upload server. |
| **Password** | Enter the password used to connect to the upload server. |
| **Remote Directory** | Enter the remote directory on the upload server where the log will be uploaded. |

<!-- page 603 -->

| **Upload Log Files** | Select to upload log files when they are rolled according to settings selected under *Roll Logs*, or daily at a specific hour. |
|---|---|
| **Upload rolled files in** **compressed file** **format** | Select to compress the logs before uploading. This will result in smaller logs and faster upload times. |
| **Delete files after** **uploading** | Select to remove device log files from the FortiAnalyzer system after they have been uploaded to the Upload Server. |

| **Upload logs to cloud storage** | Configure to upload logs to cloud storage. For more information, see Upload logs to cloud storage on page 605. |
|---|---|

> **Local Device Log**

| **Send the local event logs to** **FortiAnalyzer / FortiManager** | Select to send local event logs to another FortiAnalyzer or FortiManager device. |
|---|---|

| **FQDN / IP** | Enter the fully qualified domain name or IP address of the FortiAnalyzer or FortiManager. |
|---|---|
| **Upload Option** | Select to upload logs in real time or at a scheduled time. When selecting a scheduled time, you can specify the hour and minute to upload logs each day. |
| **Severity Level** | Select the minimum log severity level from the dropdown list. This option is only available when *Upload Option* is *Realtime*. |
| **Reliable log** **transmission** | Select to use reliable log transmission. |
| **Secure connection** | Select to use a secure connection for log transmission. This option is only available when *Reliable log transmission* is enabled. |
| **Peer Certificate CN** | Enter the certificate common name of syslog server. Null means no certificate CN for the syslog server. This option is only available when *Reliable log transmission* is enabled. |

> **Automatically Delete** In the following settings, the time period you select determines how often the item is checked. If you select *Months*, then the item is checked once per month. If you select *Weeks*, then the item is checked once per week, and so on. For example, if you specify *Device log files older than 3* *Months*, then on July 1, the logs for April, May, and June are kept and the logs for March and older are deleted.

> In the following settings, the time period you select determines how often the item is checked. If you select *Months*, then the item is checked once per month. If you select *Weeks*, then the item is checked once per week, and so on. For example, if you specify *Device log files older than 3* *Months*, then on July 1, the logs for April, May, and June are kept and the logs for March and older are deleted.

| **Device log files older than** | Select to enable automatic deletion of compressed log files. Enter a value in the text field, select the time period (*Days*, *Weeks*, or *Months*), and choose a time of day. |
|---|---|

<!-- page 604 -->

| **Reports older than** | Select to enable automatic deletion of reports of data from compressed log files. Enter a value in the text field, select the time period, and choose a time of day. |
|---|---|
| **Content archive files older than** | Select to enable automatic deletion of IPS and DP archives from Archive logs. Enter a value in the text field, select the time period, and choose a time of day. |
| **Quarantined files older than** | Select to enable automatic deletion of compressed log files of quarantined files. Enter a value in the text field, select the time period, and choose a time of day. |

## Configuring rolling and uploading of logs using the CLI

Log rolling and uploading can be enabled and configured using the CLI. For more information, see the *FortiAnalyzer CLI Reference*.

### Enable or disable log file uploads

Use the following CLI commands to enable or disable log file uploads.

**To enable log uploads:**

```
config system log settings
   config rolling-regular
      set upload enable
   end
```

**To disable log uploads:**

```
config system log settings
   config rolling-regular
      set upload disable
   end
```

### Roll logs when they reach a specific size

Use the following CLI commands to specify the size, in MB, at which a log file is rolled.

**To roll logs when they reach a specific size:**

```
config system log settings
   config rolling-regular
      set file-size <integer>
   end
```

<!-- page 605 -->
### Roll logs on a schedule

Use the following CLI commands to configure rolling logs on a set schedule, or never.

**To disable log rolling:**

```
config system log settings
   config rolling-regular
      set when none
   end
```

**To enable daily log rolling:**

```
config system log settings
   config rolling-regular
      set upload enable
      set when daily
      set hour <integer>
      set min <integer>
   end
```

**To enable weekly log rolling:**

```
config system log settings
   config rolling-regular
      set when weekly
      set days {mon | tue | wed | thu | fri | sat | sun}
      set hour <integer>
      set min <integer>
   end
```

## Upload logs to cloud storage

The FortiAnalyzer can be set to upload logs to cloud storage. Before enabling this feature, you must have a valid Storage Connector Service license. See License Information widget on page 71.

For information on setting up a storage fabric connector, see Creating or editing storage connectors on page 567.

**To upload logs to cloud storage:**

**1.** Go to *System Settings > Advanced > Device Log Settings*. **2.** Enable *Upload logs to cloud storage* and configure the following:

- Enter a name for the cloud storage.

- From the *Cloud Storage Connector* dropdown, select a *Fabric Connector*.

- In the *Remote Path* field, enter the bucket or container name from the storage account. **3.** Click *Apply*.

<!-- page 606 -->

### Certificates required for cloud storage

Before logs can be uploaded to cloud storage using Amazon S3, Azure Blob, or Google connectors, the cloud provider's CA certificate(s) must be imported into FortiAnalyzer.

Third-party CA certificates, for example GlobalSign and CyberTrust, may be required. Check with your cloud storage provider to see which CA certificates are supported.

For information on how to import certificates into FortiAnalyzer, see CA certificates on page 572.
