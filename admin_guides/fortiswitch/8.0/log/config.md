---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Log"
title: "Config"
pages: [548, 555]
---

# Config

<!-- page 548 -->

FortiSwitchOS provides a robust logging environment that enables you to monitor, store, and report traffic information and FortiSwitch events, including attempted log ins and hardware status. Depending on your requirements, you can log to a number of different hosts.

This section covers how to configure logging:

- Event logging on page 548

- Syslog server on page 549

- Saving logs to disk on page 551

- Configuring log files on page 552

- Creating custom fields on page 553

- Selecting which logging device to display on page 554

## Event logging

To configure event logging using the GUI:

1. Go to Log > Config.

<!-- page 549 -->

2. Under Event Type, select Enable. 3. Under Event Type, select the categories of events that you want logged. 4. Select Apply.

To configure event logging using the CLI:

```
config log eventfilter
   set event {enable | disable}
   set link {enable | disable}
   set poe {enable | disable}
   set router {enable | disable}
   set spanning_tree {enable | disable}
   set switch {enable | disable}
   set switch_controller {enable | disable}
   set system {enable | disable}
   set user {enable | disable}
end
```

## Syslog server

Sysog is an industry standard for collecting log messages for off-site storage. You can send logs to a single syslog server. The syslog server can be configured in the GUI or CLI. Reliable syslog (RFC 6587) can be configured only in the CLI.

To configure a syslog server in the GUI:

1. Go to Log > Config.

<!-- page 550 -->

2. Under Syslog, select Enable. 3. Select the severity of events to log. 4. Enter the IP address or fully qualified domain name in the Server field. 5. Enter the port number that the syslog server will use. By default, port 514 is used. 6. Select Apply.

To configure a syslog server in the CLI:

```
config log syslogd setting
   set status enable
   set server <IP address or FQDN of the syslog server>
   set port <port number that the syslog server will use for logging traffic>
   set facility <facility used for remote syslog>
   set source-ip <source IP address of the syslog server>
end
```

For example, to set the source IP address of a syslog server to have an IP address of 192.168.4.5:

```
config log syslogd setting
   set status enable
   set source-ip 192.168.4.5
end
```

To configure a reliable syslog server in the CLI:

```
config log syslogd setting
   set status enable
   set server <IP address or FQDN of the syslog server>
   set mode reliable
   set port <port number that the syslog server will use for logging traffic>
   set enc-algorithm {high | high-medium | low}
   set certificate <certificate_used_to_communicate_with_syslog_server>
end
```

For example:

```
config log syslogd setting
   set status enable
   set source-ip 192.168.4.5
   set mode reliable
   set port 6514 // This is the default port used for reliable syslog.
   set enc-algorithm high-medium
   set certificate "155-sub-client"
end
```

<!-- page 551 -->
## Saving logs to disk

By default, event log messages are not saved to flash memory. You can use the CLI to enable the saving of event logs in flash memory.

Refer to the FortiSwitch feature matrix to see which FortiSwitch models support saving logs to disk.

To avoid filling up flash memory too quickly, you can select the severity of events to save and select which kind of events to save.

You can configure the following:

- Set the maximum size of the log file (in megabytes) before the log file begins rolling. The maximum size of the log file cannot exceed the `log-quota` value.

- Specify when the disk is full if the system should stop logging or overwrite the oldest log.

- Set the number of megbytes allowed for log messages in flash memory.

- Configure the thresholds (percentages) for when the first, second, and final warnings are issued.

To save event log messages to flash memory:

```
config log disk setting
   set status enable
   set max-log-file-size <number_of_megabytes>
   set diskfull {nolog | overwrite}
   set log-quota <number_of_megabytes>
   set full-first-warning-threshold <20-80>
   set full-second-warning-threshold <50-95>
   set full-final-warning-threshold <70-100>
end
```

For example:

```
config log disk setting
   set status enable
   set max-log-file-size 5
   set diskfull nodisk
   set log-quota 5
   set full-first-warning-threshold 50
   set full-second-warning-threshold 75
   set full-final-warning-threshold 90
end
```

<!-- page 552 -->
To select which event log messages are saved to flash memory:

```
config log eventfilter
   set event {enable | disable}
   set router {enable | disable}
   set system {enable | disable}
   set user {enable | disable}
end
```

For example, if you want only system activity messages saved:

```
config log eventfilter
   set event enable
   set router disable
   set system enable
   set user disable
end
```

To select the severity of events to save in flash memory:

```
config log disk filter
   set severity {emergency | alert | critical | error | warning | notification | information |
         debug}
end
```

The following example shows how to configure the system to log alert-level and emergency-level events to flash memory:

```
config log disk filter
   set severity alert
end
```

## Configuring log files

You can configure log threshold warnings, as well as the maximum buffer lines, for the FortiSwitch system memory. You can also specify the severity of log messages to save to system memory.

The FortiSwitch system memory has a limited capacity and displays only the most recent log entries. Traffic logs are not stored in the memory buffer, due to the high volume of traffic information. After all available memory is used, by default, the system begins to overwrite the oldest log messages. All log entries are deleted when the system restarts.

To enable logging to the system memory:

```
config log memory setting
   set status enable
   set diskfull overwrite
end
```

To specify the severity of log messages to save to system memory:

```
config log memory filter
   set severity {alert | critical | debug | emergency | error | information | notification |
         warning}
end
```

<!-- page 553 -->
The following example shows how to configure the system to log alert-level and emergency-level events to system memory:

```
config log memory filter
   set severity alert
end
```

To configure log files:

```
config log memory global-setting
   set full-final-warning-threshold <3-100>
   set full-first-warning-threshold <1-98>
   set full-second-warning-threshold <2-99>
   set hourly-upload {disable | enable}
   set max-size <number_of_bytes>
end
```

For example:

```
config log memory global-setting
   set full-final-warning-threshold 45
   set full-first-warning-threshold 25
   set full-second-warning-threshold 45
   set hourly-upload enable
   set max-size 12288
end
```

## Creating custom fields

You can customize the log fields with a name and value. The custom name and value will appear in the log message.

You can use letters, numbers, (‘_‘) for the custom name but no special characters such as the number symbol (#). The name cannot exceed 16 characters. The value must be an integer.

To configure a customized field and value for a log:

```
config log custom-field
   edit <id>
      set name <name>
      set value <integer>
   next
end
```

For example:

```
config log custom-field
   edit 1
      set name "Vlan"
      set value 3
   next
end
```

<!-- page 554 -->
## Selecting which logging device to display

You can select the device from which logs are displayed in the GUI. Currently, only logging to memory is available:

```
config log gui
   set log-device memory
end
```

<!-- page 555 -->
