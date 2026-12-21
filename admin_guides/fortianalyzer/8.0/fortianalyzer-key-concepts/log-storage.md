---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "FortiAnalyzer Key Concepts"
title: "Log storage"
pages: [51, 54]
---

# Log storage

<!-- page 51 -->

Logs and files are stored on the FortiAnalyzer disks. Logs are also temporarily stored in the SQL database.

You can configure data policy and disk utilization settings for devices. These are collectively called log storage settings.

You can configure global log and file storage settings. These apply to all logs and files in the FortiAnalyzer system regardless of log storage settings.

## Log rolling

When FortiAnalyzer receives a log, it is stored in a file. Logs will continue to populate this file until its limit is reached, at which time the file is "rolled" which involves compressing the file and creating a new one for further logs of that type. There are two settings that you can use to configure when log rolling occurs, and both may be used at the same time, with rolling taking place when either condition is met.

- Log file size: This is enabled by default and set to 200 MB.

- At a scheduled time: Either daily or weekly at a set time.

Rolling the files daily is recommended to avoid a file from spanning more than 24 hours and masking the actual amount of days you are storing logs for.

See also Configuring rolling and uploading of logs using the GUI on page 601.

## Log deletion

When you reach your archive retention limit as defined by allocated storage size or specified days, FortiAnalyzer deletes old logs to make room for new logs. FortiAnalyzer can only delete files, not logs within a file. Controlling file growth is important because storage capacity is not infinite and it directly affects how old logs are deleted to make room for new logs.

FortiAnalyzer will delete old files based on which condition is forcing the deletion:

- Days: Delete the log file that contains logs which are *all* outside the configured day retention period. Log files can span several days, or even months. When this is the case, the file will not be considered eligible for deletion when logs that are within the configured retention days would be deleted. This can lead to Archive indicating it is storing more days than it is configured for (for example, 100/90 days). This is due to the number displaying the oldest log date, and not specifically that it has logs for each day up to that number.

- Storage size: Delete the log file with the oldest *last received* log. This can lead to the administrator not seeing the true amount of logs in analytics since there's no way to indicate that there are no logs for days 60 through 89, only that there are some logs from 90 days ago.

See also Data policy and automatic deletion on page 53 and Disk utilization for Archive and Analytic logs on page 53.

<!-- page 52 -->

## SQL database

FortiAnalyzer supports Structured Query Language (SQL) for logging and reporting. The log data is inserted into the SQL database to support data analysis in *FortiView*, *Log View*, and *Reports*. Remote SQL databases are not supported.

For more information, see FortiView on page 115, Types of logs collected for each device on page 160, and Reports on page 467.

The log storage settings define how much FortiAnalyzer disk space to use for the SQL database.

When FortiAnalyzer is in Collector mode, the SQL database is disabled by default. If you want to use logs that require SQL when FortiAnalyzer is in Collector mode, you must enable the SQL database. See Operation modes on page 47.

## Analytics and Archive logs

Logs in FortiAnalyzer are in one of the following phases.

- Real-time log: Log entries that have just arrived and have not been added to the SQL database. These logs are stored in Archive in an uncompressed file.

- Archive logs: When a real-time log file in Archive has been completely inserted, that file is compressed and considered to be offline.

- Analytics logs or historical logs: Indexed in the SQL database and online.

Use a data policy to control how long to retain Analytics and Archive logs.

- Archive logs on page 52

- Analytic logs on page 53

### Archive logs

When FortiAnalyzer receives a log, it is stored in a file. Logs will continue to populate this file until its limit is reached, at which time the file is "rolled" which involves compressing the file and creating a new one for further logs of that type. These files (rollled or otherwise) count against the archive retention limits and are referred to as *Archived* or *Offline* logs.

You cannot immediately view details about these logs in the *FortiView*, *Log View*, and *Incidents & Alerts* panes. You also cannot generate reports about the logs in the *Reports* pane.

Archive logs are stored unchanged and can be uploaded to a file server for use as backups.

- If you are using a FortiAnalyzer-VM, you may also choose to snapshot the data drive to backup your logs.

- If you are using a physical FortiAnalyzer which leverages RAID for storage, remember that RAID is not a backup solution.

Log storage in *Archive* is important since it is used to rebuild the database in the event of database corruption, or in some cases during upgrades.

<!-- page 53 -->

### Analytic logs

Immediately following the storage of a log in an archive, the same log is inserted into the SQL database. This function is also known as being *indexed*, and these logs are referred to as *Analytic* or *Online* logs.

Analytic logs are the only logs which are used for analysis in FortiAnalyzer*Log View* (excluding *Log Browse*), *Incidents and Events*, and *Reports*.

Analytic logs are dissected during insertion and any subtypes are stored as their own category. For example, security profile logs such as web filtering logs are sent and stored as Traffic logs when archived, however, Analytics extracts the relevant web filtering fields and stores them in a web filtering table.

Indexed logs take up significantly more space than the same amount of logs in Archive.

Most administrators may need to store between 30 and 60 days in Analytics, however, this should be configured for the amount of time that you would typically need to explore the logs for.

If you need to run analytics for dates outside your Analytics retention, you may perform a database rebuild and load the particular date range. A database rebuild involves purging all logs from Analytics and loading logs for the days of interest from Archive. Once analysis is complete, you can then rebuild once more to load the most current logs into analytics from the archive.

## Data policy and automatic deletion

Use a data policy to control how long to keep compressed and indexed logs. When ADOMs are enabled, you can specify settings for each ADOM and the settings apply to all devices in that ADOM. When ADOMs are disabled, settings apply to all managed devices.

A data policy specifies:

- How long to keep Analytics logs indexed in the database When the specified length of time in the data policy expires, logs are automatically purged from the database but remain compressed in a log file on the FortiAnalyzer disks.

- How long to keep Archive logs on the FortiAnalyzer disks When the specified length of time in the data policy expires, Archive logs are deleted from the FortiAnalyzer disks.

See also Log storage information on page 187.

## Disk utilization for Archive and Analytic logs

You can specify how much of the total available FortiAnalyzer disk space to use for log storage. You can specify what ratio of the allotted storage space to use for logs that are indexed in the SQL database and for logs that are stored in a compressed format on the FortiAnalyzer disks. Then you can monitor how quickly device logs are filling up the allotted disk space.

<!-- page 54 -->

Analytic logs indexed in the SQL database require more disk space than Archive logs (purged from the SQL database but remain compressed on the FortiAnalyzer disks). An average Analytic log is 600 bytes, and an average Archive log is 80 bytes. By default, after seven days Analytic logs are compressed and are an average of 150 bytes. Keep this difference in mind when specifying the storage ratio for Analytics and Archive logs.

When ADOMs are enabled, you can specify settings for each ADOM and the settings apply to all devices in that ADOM. When ADOMs are disabled, settings apply to all managed devices. See Log storage information on page 187.
