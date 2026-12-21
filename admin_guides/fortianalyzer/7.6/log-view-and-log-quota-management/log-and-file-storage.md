---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Log View and Log Quota Management"
title: "Log and file storage"
pages: [177, 187]
---

# Log and file storage

<!-- page 177 -->

Logs and files are stored on the FortiAnalyzer hard disks. Logs are also temporarily stored in the SQL database.

When a SIEM license is added, a SIEM database is created to store normalized Fabric logs.

When ADOMs are enabled, settings can be specified for each ADOM that apply only to the devices in it. When ADOMs are disabled, the settings apply to all managed devices.

<!-- page 178 -->

Data policy and disk utilization settings for devices are collectively called log storage settings. Global log and file storage settings apply to all logs and files, regardless of log storage settings (see Automatically Delete settings in Configuring rolling and uploading of logs using the GUI on page 568). Both the global and log storage settings are always active.

The log rate and log volume per ADOM can be viewed through the CLI using the following commands:

`diagnose fortilogd lograte-adom <name>`

`diagnose fortilogd logvol-adom <name>`

## Disk space allocation

On the FortiAnalyzer, the system reserves 5% to 20% of the disk space for system usage and unexpected quota overflow. The remaining 80% to 95% of the disk space is available for allocation to devices.

Reports are stored in the reserved space.

| **Total Available Disk Size** | **Reserved Disk Quota** |
|---|---|
| **Small Disk (up to 500GB)** | The system reserves either 20% or 50GB of disk space, whichever is smaller. |
| **Medium Disk (up to 1TB)** | The system reserves either 15% or 100GB of disk space, whichever is smaller. |
| **Large Disk (up to 3TB)** | The system reserves either 10% or 200GB of disk space, whichever is smaller. |
| **Very Large Disk (5TB and** **higher)** | The system reserves either 5% or 300GB of disk space, whichever is smaller. |

The RAID level you select determines the disk size and the reserved disk quota level. For example, a FortiAnalyzer 1000C with four 1TB disks configured in RAID 10 is considered a large disk, so 10%, or 100GB, of disk space is reserved.

## Log and file workflow

When devices send logs to a FortiAnalyzer unit, the logs enter the following workflow automatically:

**1.** Compressed logs are received and saved in a log file on the FortiAnalyzer disks. When a log file reaches a specified size, FortiAnalyzer rolls it over and archives it, and creates a new log file to receive incoming logs. You can specify the size at which the log file rolls over. See Device logs on page 568. **2.** Logs are indexed in the database to support analysis. You can specify how long to keep logs indexed using a data policy. See Log storage information on page 181. **3.** Logs are purged from the database, but remain compressed in a log file on the FortiAnalyzer disks.

<!-- page 179 -->

**4.** Logs are deleted from the FortiAnalyzer disks. You can specify how long to keep logs using a data policy. See Log storage information on page 181.

In the indexed phase, logs are indexed in the database for a specified length of time so they can be used for analysis. Indexed, or Analytics, logs are considered online, and details about them can be used viewed in the *FortiView*, *Log View*, and *Incidents & Events* panes. You can also generate reports about the logs in the *Reports* pane.

In the compressed phase, logs are compressed and archived in FortiAnalyzer disks for a specified length of time for the purpose of retention. Compressed, or Archived, logs are considered offline, and their details cannot be immediately viewed or used to generate reports.

The following table summarizes the differences between indexed and compressed log phases:

| **Log Phase** | **Location** | **Immediate Analytic Support** |
|---|---|---|
| Indexed | Compressed in log file and indexed in database | Yes. Logs are available for analytic use in *FortiView*, *Incidents & Events*, and *Reports*. |
| Compressed | Compressed in log file | No. |

<!-- page 180 -->

## Automatic deletion

Logs and files are automatically deleted from the FortiAnalyzer unit according to the following settings:

- Global automatic file deletion The *Automatically Delete* settings in *Device Log Settings* specify when to delete the oldest Archive logs, quarantined files, reports, and archived files from disks, regardless of the log storage settings. For more information, see Configuring rolling and uploading of logs using the GUI on page 568.

- Data policy Data policies specify how long to store Analytics and Archive logs for each device. When the specified length of time expires, Archive logs for the device are automatically deleted from the FortiAnalyzer device's disks.

- Disk utilization Disk utilization settings delete the oldest Archive logs for each device when the allotted disk space is filled. The allotted disk space is defined by the log storage settings. Alerts warn you when the disk space usage reaches a configured percentage.

When log trimming is performed by disk quota enforcement, tables from both the SQL and SIEM databases are considered together, and the oldest table, identified by the timestamp of logs inside, is trimmed. The process repeats until the quota is within the defined threshold. The SIEM database is always partitioned by day, whereas the size of the SQL database partition can be configured in FortiAnalyzer settings. For information on SIEM logs, see Types of logs collected for each device on page 154.

All deletion policies are active on the FortiAnalyzer unit at all times, and you should carefully configure each policy. For example, if the disk fullness policy for a device hits its threshold before the global automatic file deletion policy for the FortiAnalyzer unit, Archive logs for the affected device are automatically deleted. Conversely, if the global automatic file deletion policy hits its threshold first, the oldest Archive logs on the FortiAnalyzer unit are automatically deleted regardless of the log storage settings associated with the device.

The following table summarizes the automatic deletion polices:

| **Policy** | **Scope** | **Trigger** |
|---|---|---|
| Global automatic file deletion | All logs, files, and reports on the system | When the specified length of time expires, old files are automatically deleted. This policy applies to all files in the system regardless of the data policy settings associated with devices. |
| Data policy | Logs for the device with which the data policy is associated | When the specified length of retention time expires, old Archive logs for the device are deleted. This policy affects only Archive logs for the device with which the data policy is associated. |
| Disk utilization | Logs for the device with which the log storage settings are associated | When the specified threshold is reached for the allotted amount of disk space for the device, the oldest Archive logs are deleted for the device. This policy affects only Archive logs for the device with which the log storage settings are associated. |

<!-- page 181 -->

## Logs for deleted devices

When you delete one or more devices from FortiAnalyzer, the raw log files and archive packets are deleted, and the action is recorded in the local event log. However, the logs that have been inserted into the SQL database are not deleted from the SQL database. As a result, logs for the deleted devices might display in the *Log View* and *FortiView* panes, and any reports based on the logs might include results.

The following are ways you can remove logs from the SQL database for deleted devices.

- Rebuild the entire SQL database. For more information, see `execute sql-local rebuild-db` in the FortiAnalyzer CLI Reference.

- Configure the log storage policy. When the deleted device logs are older than the *Keep Logs for Analytics* setting, they are deleted. Also, when analytic logs exceed their disk quota, the SQL database is trimmed starting with the oldest database tables. For more information, see Configuring log storage policy on page 183.

- Configure global automatic file deletion settings in *System Settings > Advanced > Device Log Settings >* *Automatically Delete*. When the deleted device logs are older than the configured setting, they are deleted. For more information, see Configuring rolling and uploading of logs using the GUI on page 568.

*System Settings > Advanced > Device Log Settings > Automatically Delete* configures global settings that override other log storage settings and apply to all ADOMs.

### Log storage information

To view log storage information and to configure log storage policies, go to *System Settings > ADOMs*.

If ADOMs are enabled, you can view and configure the data policies and disk usage for each ADOM.

The log storage policy affects only the logs and databases of the devices associated with the log storage policy. Reports are not affected. See Disk space allocation on page 178.

The following options are available:

| **Option** | **Description** |
|---|---|
| **Create New** | Create a new ADOM. This option is only available when ADOMs are enabled. |
| **Edit** | Edit the selected ADOM's log storage policy. |
| **View Storage Info** | View the storage usage, analystics policy, and archive policy. |
| **Delete** | Delete the ADOM. You can only delete empty ADOMs. |
| **Enter ADOM** | If ADOMs are enabled, enter the ADOM. |
| **Enable ADOM** | Enable the ADOM feature. For more information, see Administrative Domains (ADOMs) on page 523. |
| **Disable ADOM** | Disable the ADOM. This option is only available when ADOMs are enabled. |
| **Collapse Devices /** **Expand Devices** | Collapse or expand the list of devices in the table view. |
| **Option** | **Description** |
| **Refresh** | Refresh the page. |
| **Search** | Enter a search term to search the list. You can toggle match case and regular expression for the search, as needed. |

<!-- page 182 -->

The following columns are available in the table view:

| **Column** | **Description** |
|---|---|
| **Name** | The name of the ADOM. ADOMs are listed in groups: *Security Fabric*, *FortiGates*, and *Other Device Types*. |
| **ADOM Type** | The type of ADOM. |
| **Allocated Storage** | The total storage allocated for the ADOM. |
| **Devices** | The devices currently in the ADOM. You can expand the list of devices in the row and click to *View Details* in a separate pane. |
| **Comments** | Comments included in the description of the ADOM. |
| **Time Zone** | The time zone set for the ADOM. |
| **Analytics** **(Actual/Config Days)** | The age, in days, of the oldest Analytics logs (Actual Days), and the number of days Analytics logs will be kept according to the data policy (Config Days). |
| **Archive** **(Actual/Config Days)** | The age, in days, of the oldest Archive logs (Actual Days) and the number of days Archive logs will be kept according to the data policy (Config Days). |
| **Analytics Usage** **(Used/Max)** | How much disk space Analytics logs have used, and the maximum disk space allotted for them. |
| **Archive Usage** **(Used/Max)** | How much disk space Archive logs have used and the maximum disk space allotted for them. |

## Storage information

To view log storage policy and statistics, go to *System Settings > ADOMs*, select an ADOM, and click *View* *Storage Info*.

There are two sections for the logs storage information:

- Analytics logs

- Archive logs

Each section includes a policy diagram to visualize the quota used and a details graph to view the usage over time.

<!-- page 183 -->

The policy diagrams show the percentage of the disk space quota that is used. Mouse over the diagram to view the used, free, and total allotted disk space. The configured length of time that logs are stored is also shown.

The graphs show the amount disk space used over time. Enable *Max Line* to show a line on the graph for the total space allotted. Mouse over the graph to view the used and available disk space at that date and time. Click the graph to view a breakdown of the disk space usage by device.

When the used quota approaches 100 percent, a warning message displays when accessing the *Storage* *Statistics* pane.

Click *Configure Now* to open the *Edit Log Storage Policy* dialog where you can adjust log storage policies to prevent running out of allocated space (see Configuring log storage policy on page 183), or click *Remind Me* *Later* to resolve the issue another time.

### Configuring log storage policy

The log storage policy affects the logs and databases of the devices associated with the log storage policy.

If you change log storage settings, the new date ranges affect Analytics and Archive logs currently in the FortiAnalyzer device. Depending on the date change, Analytics logs might be purged from the database, Archive logs might be added back to the database, and Archive logs outside the date range might be deleted.

<!-- page 184 -->

**To configure log storage settings:**

**1.** Go to *System Settings > ADOMs* **2.** Right-click or select an ADOM, and then select *Edit*. Alternatively, you can double-click the ADOM. The *Edit ADOM* pane displays. Go to the log storage policy sections at the bottom of the pane.

**3.** Configure the following settings, then click *OK*.

> **Data Policy**

| **Keep Logs for** **Analytics** | Specify how long to keep Analytics logs. If set to 0, the Analytics logs will be kept for unlimited days. |
|---|---|
| **Keep Logs for** **Archive** | Specify how long to keep Archive logs. Make sure your setting meets your organization’s regulatory requirements. If set to 0, the Archive logs will be deleted after rolling. Note that the rolled log files will be kept until the next retention policy check, which occurs every twelve hours. |

> **Disk Utilization**

| **Allocated** | Specify the amount of disk space allotted. See also Disk space allocation on page 178. |
|---|---|
| **Analytics: Archive** | Specify the disk space ratio between Analytics and Archive logs. Analytics logs require more space than Archive logs. Select *Modify* to change the setting. |
| **Alert and Delete** **When Usage** **Reaches** | Specify the percentage of allotted disk space usage that will trigger an alert messages and start automatically deleting logs. The oldest Archive log files or Analytics database tables are deleted first. |

## Configuring log rate receiving limits

You can manually configure log rate limits for devices in an ADOM or for specific logging devices. By default, no rate limit is enforced.

When setting the log rate limit to manual in the CLI, you can specify a default device log rate and a per device/ADOM rate. Both a default and per device limit can be set simultaneously, in which case the per device limit will take priority for configured devices.

<!-- page 185 -->

You can view configured logging rates in the CLI using the following command: `diagnose test application` `fortilogd 17` and `diagnose test application oftpd 17`.

**To configure the default device log rate limit:**

In the FortiAnalyzer CLI, enter the following commands:

```
config system log ratelimit
   set mode manual
      set device-ratelimit-default <set the rate limit, for example 2000>
   end
```

**To configure the log rate limit per device:**

In the FortiAnalyzer CLI, enter the following commands:

```
config system log ratelimit
   set mode manual
      config ratelimits
         edit <rate limit profile, for example "1">
            set filter-type devid
            set filter <device serial number>
            set ratelimit <set the rate limit, for example 3000>
         next
      end
```

**To configure the log rate limit per ADOM:**

In the FortiAnalyzer CLI, enter the following commands:

```
config system log ratelimit
   set mode manual
      config ratelimits
         edit <rate limit profile, for example "1">
            set filter-type adom
            set filter <ADOM name>
            set ratelimit <set the rate limit, for example 3000>
         next
      end
```

**To disable the log rate limit:**

In the FortiAnalyzer CLI, enter the following commands:

```
config system log ratelimit
   set mode disable
end
```

## FortiGate log buffer

Reliable logging from FortiGate to FortiAnalyzer prevents lost logs when the connection between FortiGate and FortiAnalyzer is disrupted. If connection is lost between the FortiAnalyzer and FortiGate device, logs will be

<!-- page 186 -->

cached and sent to FortiAnalyzer once the connection resumes. For more information, see *FortiAnalyzer log* *caching* in the FortiGate / FortiOS Administration Guide.

FortiGates with an SSD disk also have a configurable log buffer. When the connection to FortiAnalyzer is unreachable, the FortiGate is able to buffer logs on disk if the memory log buffer is full. The logs queued on the disk buffer can be sent successfully once the connection to FortiAnalyzer is restored. For more information, see *Log buffer on FortiGates with an SSD disk* in the FortiGate / FortiOS Administration Guide.

<!-- page 187 -->
