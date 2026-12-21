---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Log View and Log Quota Management"
title: "Log browse"
pages: [175, 177]
---

# Log browse

<!-- page 175 -->

When a log file reaches its maximum size or a scheduled time, FortiAnalyzer rolls the active log file by renaming the file. The file name is in the form of `xlog.N.log`, where `x` is a letter indicating the log type, and `N` is a unique number corresponding to the time the first log entry was received. For information about setting the maximum file size and log rolling options, see Device logs on page 568.

<!-- page 176 -->

*Log Browse* displays log files stored for both devices and the FortiAnalyzer itself, and you can log in the compressed phase of the log workflow.

In Collector mode, if you want to view the latest log messages, select the latest log file to display its log messages.

**To view log files:**

**1.** Go to *Log View > Logs > Log Browse* **2.** Select a log file, and click *Display* to open the log file and display the log messages in formatted view. You can perform all the same actions as with the log message list. See Viewing message details on page 160.

## Importing a log file

Imported log files can be useful when restoring data or loading log data for temporary use. For example, if you have older log files from a device, you can import these logs to the FortiAnalyzer unit so that you can generate reports containing older data.

Log files can also be imported into a different FortiAnalyzer unit. Before importing the log file you must add all devices included in the log file to the importing FortiAnalyzer.

To insert imported logs into the SQL database, the `config system sql start-time` and `rebuild-event-start-time` must be **older** than the date of the logs that are imported **and** the storage policy for analytic data (the *Keep* *Logs for Analytics* field) must also extend back far enough.

**To set the SQL start time and rebuild event start time using CLI commands:**

```
config system sql
   set start-time <start-time-and-date>
   set rebuild-event-start-time <start-time-and-date>
end
```

Where `<start-time-and-date>` is in the format `hh:mm yyyy/mm/dd`.

For more information, see the FortiAnalyzer CLI Reference on the Fortinet Document Library.

**To import a log file:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Log View > Logs > Log Browse*, and click *Import*. **3.** In the *Device* dropdown, select the device that the imported log file belongs to or select *[Taken From* *Imported File]* to read the device ID from the log file. If you select *[Taken From Imported File]*, the log file must contain a `device_id` field in its log messages. **4.** Drag and drop the log file onto the dialog box, or click *Add Files* and locate the file to be imported on your local computer. **5.** Click *OK*. A message appears, stating that the upload is beginning, but will be canceled if you leave the page.

<!-- page 177 -->

**6.** Click *OK*. The upload time varies depending on the size of the file and the speed of the connection. After the log file is successfully uploaded, FortiAnalyzer inspects the file:

- If the `device_id` field in the uploaded log file does not match the device, the import fails. Click *Return* to try again.

- If you selected *[Taken From Imported File]* and the FortiAnalyzer unit’s device list does not currently contain that device, an error is displayed stating *Invalid Device ID*.

## Downloading a log file

You can download a log file to save it as a backup or to use outside the FortiAnalyzer unit. The download consists of either the entire log file or a partial log file, as selected by your current log view filter settings and, if downloading a raw file, the time frame specified.

**To download a log file:**

**1.** Go to *Log View > Logs > Log Browse* and select the log file that you want to download. **2.** In the toolbar, click *Download*. **3.** In the *Download Log File(s)* dialog, configure download options:

- In the *Log file format* dropdown list, select *Native*, *Text*, or *CSV*.

- If you want to compress the downloaded file, select *Compress*. **4.** Click *Download*.

## Deleting log files

**To delete log files:**

**1.** Go to *Log View > Logs > Log Browse*. **2.** Select one or more files, and click *Delete*. **3.** Click *OK* to confirm.
