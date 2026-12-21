---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Log and Report"
title: "Viewing logs"
pages: [5411, 5426]
---

# Viewing logs

<!-- page 5411 -->

- Viewing event logs on page 5411

- Forward Traffic log page on page 5414

- System Events log page on page 5416

- Security Events log page on page 5421

## Viewing event logs

Event log subtypes are available on the *Log & Report > System Events* page. Not all of the event log subtypes are available by default. See System Events log page on page 5416 for more information.

<!-- page 5412 -->

When viewing event logs in the *Logs* tab, use the event log subtype dropdown list on the to navigate between event log types.

| **System Events** | Always available. |
|---|---|
| **Router Events** | Always available. |
| **VPN Events** | Available when *IPsec VPN* is enabled in *System > Feature Visibility*. |
| **SD-WAN Events** | Always available. |
| **User Events** | Always available. |
| **Endpoint Events** | Available when *Endpoint Control* is enabled in *System > Feature Visibility*. |
| **HA Events** | Always available. |
| **Security Rating Events** | Always available, but logs are only generated when a Surface Attack Security Rating License is registered. |
| **WAN Opt. & Cache Events** | Available on devices with two hard disks by default. On devices with one hard disk, the disk usage must be set to `wanopt` and then *WAN Opt. & Cache* must be enabled in *System > Feature Visibility*. |
| **WiFi Events** | Available on hardware devices when *WiFi Controller* is enabled in *System >* *Feature Visibility*. |
| **FortiExtender Events** | Available when *FortiExtender* is enabled in *System > Feature Visibility*. |
| **SDN Connector Events** | Always available. |
| **FortiSwitch Events** | Available when *Switch Controller* is enabled in *System > Feature Visibility*. |
| **CIFS Events** | Always available. |
| **REST API Events** | Always available. |

<!-- page 5413 -->

Logs can be filtered by date and time in the *Log & Report > System Events* page. The log viewer can be filtered with a custom range or with specific time frames.

UTM logs can also be filtered by date and time in *Log & Report > Security Events*. See Security Events log page on page 5421.

The time frame available is dependent on the source:

- Logs sourced from FortiAnalyzer, FortiGate Cloud, and FortiAnalyzer Cloud have the same time frame options as FortiView (*5 minutes*, *1 hour*, *24 hours*, or *7 days*).

- Logs sourced from the Disk have the time frame options of *5 minutes*, *1 hour*, *24 hours*, *7 days*, or *None*.

- Logs source from Memory do not have time frame filters.

A custom time frame can be applied using the *Date/Time* filter. If the *Date/Time* filter is applied, the time frame will be disabled and set to *custom*.

<!-- page 5414 -->

Time frame settings for each *Log & Report* page are independent of each other. For example, if you change the time frame on the *System Events* page, the time frame will be different than that of the *Security Events* page unless it is also changed to match.

## Forward Traffic log page

The *Log & Report > Forward Traffic* page includes a *Log Details* pane with summary panel. The summary panel shows the log timestamp, policy name, and a summary of security events with hover-enabled tooltips and access to quick actions.

The summary panel:

- Is available for *Memory*, *Disk*, *FortiAnalyzer*, and *FortiGate Cloud* log sources. For *FortiGate Cloud* log source, the summary panel will always display *No security events found* because forward traffic logs from FortiGate Cloud do not contain the utmref field, which is necessary for populating security event data.

- Is only available in *Log Details* when the selected log has security events associated with it

- Only displays for non-implicit deny policy logs

**To view the summary in Log Details:**

**1.** Go to *Log & Report > Forward Traffic*. **2.** Set the log source to *Memory*, *Disk*, or *FortiAnalyzer*. **3.** Select a UTM log entry, and click *Details*. The *Log Details* pane is displayed with a summary panel at the top:

| **Option** | **Description** |
|---|---|
| Date/Time | Date and time of the log entry |
| **Option** | **Description** |
| Policy | Name of the policy used |
| Policy action | Policy action (Accept or Deny) |
| Policy inspection mode | Policy inspection mode (Flow-based or Proxy-based) |
| Security Events Summary | Lists the type and name of the security profile(s) used, final action (Allow or Deny), and the number of security event logs for the event. If the same security profile has multiple security events, and if at least one (1) of the events is categorized as *Deny*, then the final action is *Deny*, and the number bubble indicates the number of deny logs out of the total logs. |

<!-- page 5415 -->

In the *Security Events Summary* section:

- When multiple security profiles (for example, APP, AV, and IPS) log security events, all security profile names and the final action (Allow or Deny) are displayed. The number bubble indicates how many security event logs are available for the event. In this example, multiple profiles (AV, APP, and IPS) logged security events, and each has one (1) security event log, except for IPS, which has three (3):

- Hover over any security profile to display a tooltip of information and access the *Edit* and *Show in list* buttons:

- When multiple security events are listed for the same security profile, the final verdict is *Deny*, if at least one of the events is categorized as *Deny*. More information about the deny logs is available on the *Security* tab.

<!-- page 5416 -->

- Hover over the number bubble. A tooltip displays how the number of denied logs and *Go to security tab* *for more details*.

If any event has multiple logs with same security profile, but all logs are with same action (Allow or Deny), then the tooltip for the number bubble only displays *Go to security tab for more details*.

- When the security profile no longer exists, then the *Security Events Summary* section displays the generic security event name of *Application Control*.

## System Events log page

The *Log & Report > System Events* page includes:

- A *Summary* tab that displays the top five most frequent events in each type of event log and a line chart to show aggregated events by each severity level. Clicking on a peak in the line chart will display the specific event count for the selected severity level.

- A *Logs* tab that displays individual, detailed log views for event type.

The *Summary* tab includes the following:

<!-- page 5417 -->

- Event list footers show a count of the events that relate to the type.

- A count of the total events is shown at the top of the *Summary*. Hovering over the count shows the number of events with a time stamp.

- Hovering over the *Total Events By Level* shows the shows the number of events with a time stamp.

- Clicking on any event type title opens the *Logs* page for that event type filtered by the selected time span. For example, clicking *VPN Events* opens the following page:

<!-- page 5418 -->

- Clicking on any event entry opens the *Logs* page for that event type filtered by the selected time span and log description. For example, in the *General System Events* box, clicking *Admin logout successful* opens the following page:

Disk logging and historical FortiView must be enabled for the *Summary* tab to display valid data. See Log settings and targets on page 5376 for more information.

A FortiOS Event Log trigger can be created using the shortcut on any *Logs* tab. Select a log, then right-click and select *Create Automation Trigger*. See System Events page shortcut on page 5108 for more information.

A time frame can be selected from the dropdown.

<!-- page 5419 -->

The line chart will display all of the system events, and the non-empty event cards will list up to five *Top Event* entries within the time frame set.

Data is retrieved from FortiView with the *5 minutes* range updated first. When selecting either the *1* *hour* or *24 hours* time range, there may be a delay to update *Top Event* entries.

Up to 100 *Top Event* entries can be listed in the CLI using the `diagnose fortiview result event-log` command.

**To view filtered log information:**

**1.** Go to *Log & Report > System Events*. **2.** Select the *Logs* tab. **3.** Hover over the leftmost column and click the gear icon. A list of column you can filter is displayed.

**4.** Select the columns you want displayed. **5.** Click *Apply*. The selected columns are displayed.

<!-- page 5420 -->

**6.** Click the filter icon for the column you want to filter. The filter dialog is displayed and the number of logs for each filter type is listed.

**7.** Select the filters you want and click *Apply*. The logs that match the set filters are displayed and the filter is listed in the search bar. **8.** Select the log you want to see more information on. **9.** Click *Details*. The *Log Details* pane is displayed.

**To list system events in the CLI:**

```
# diagnose fortiview result event-log
    data(1646760000-1646846401):
    0). subtype-ha | eventname-HA device interface failed | level-warning | count-1
|
    1). subtype-system | eventname-DHCP statistics | level-information | count-40
|
    2). subtype-system | eventname-Super admin left VDOM | level-information | count-13
|
    3). subtype-system | eventname-Admin performed an action from GUI | level-warning | count-5
|
    4). subtype-system | eventname-Super admin entered VDOM | level-information | count-4
|
    5). subtype-system | eventname-Global setting changed | level-notice | count-3
|
    6). subtype-system | eventname-Attribute configured | level-information | count-2
|
    7). subtype-system | eventname-Clear active sessions | level-warning | count-2
|
    8). subtype-system | eventname-Disk log rolled | level-notice | count-2
|
    9). subtype-system | eventname-Log rotation requested by FortiCron | level-notice | count-1
|
    10). subtype-system | eventname-Report generated successfully | level-notice | count-1
|
    11). subtype-system | eventname-Test | level-warning | count-1
|
    12). subtype-system | eventname-VDOM added | level-notice | count-1
|
    13). subtype-user | eventname-Authentication failed | level-notice | count-1
|
    14). subtype-user | eventname-Authentication lockout | level-warning | count-1
|
    15). subtype-user | eventname-FortiGuard override failed | level-warning | count-1 |
```

<!-- page 5421 -->
The data is collected from FortiView for the last 24 hours by default. To specify a specific time range, customize the time filter using the `diagnose fortiview time` command.

**To filter the time range of system events in the CLI:**

```
# diagnose fortiview time <arg1> <arg2>
```

Where `<arg1>` is the start time in YYYY-MM-DD HH:MM:SS and `<arg2>` is the end time in YYYY-MM-DD HH:MM:SS.

## Security Events log page

The *Log & Report > Security Events* log page includes:

- A *Summary* tab that displays the five most frequent events for all of the enabled UTM security events.

- A *Logs* tab that displays individual, detailed logs for each UTM type.

The *Summary* tab includes the following:

<!-- page 5422 -->

- Event list footers show a count of the events that relate to the type.

- A count of the total events is shown at the top of the *Summary*. Hovering over the count shows the number of events with a time stamp.

- Clicking on any event type title opens the *Logs* page for that event type filtered by the selected time span. For example, clicking *Application Control* opens the following page:

The security event type can be changed in the top-right dropdown list.

<!-- page 5423 -->

- Clicking on any event entry opens the *Logs* page for that event type filtered by the selected time span and log description. For example, in the *Application Control* box, clicking *Network.Service* opens the following page:

Disk logging and historical FortiView must be enabled for the *Summary* tab to display valid data. See Log settings and targets on page 5376 for more information.

A time frame can be selected from the dropdown.

The non-empty security event cards will list up to five top entries within the time range set.

<!-- page 5424 -->

Data is retrieved from FortiView with the *5 minutes* range updated first. When selecting either the *1* *hour* or *24 hours* time range, there may be a delay to update top security event entries. Logs sourced from the Disk have different time frames available for filtering. See Viewing event logs on page 5411.

Up to 100 top security event entries can be listed in the CLI using the `diagnose fortiview result security-log` command.

**To list security events in the CLI:**

```
# diagnose fortiview result security-log [<filters>]
```

**To list security events in the CLI with no filters applied:**

```
# diagnose fortiview result security-
log
    data(1646862300-1646948701):
    0). logcat-2 | logcatname-virus | logid-0211008192 | eventname-EICAR_TEST_FILE | eventname_
field-virus | action-blocked | count-1
|
    1). logcat-2 | logcatname-virus | logid-0211008192 | eventname-virus_test3 | eventname_field-
virus | action-passthrough | count-1
|
    2). logcat-2 | logcatname-virus | logid-0212008448 | eventname-filename | eventname_field-
virus | action-passthrough | count-1
|
    3). logcat-3 | logcatname-webfilter | logid-0318012800 | eventname- | eventname_field-catdesc
| action-blocked | count-2
|
    4). logcat-3 | logcatname-webfilter | logid-0316013056 | eventname-Information Technology |
eventname_field-catdesc | action-blocked | count-1
|
    5). logcat-3 | logcatname-webfilter | logid-0316013056 | eventname-Malicious Websites |
eventname_field-catdesc | action-blocked | count-1
|
    6). logcat-4 | logcatname-ips | logid-0419016384 | eventname-Eicar.Virus.Test.File |
eventname_field-attack | action-dropped | count-3
|
    7). logcat-4 | logcatname-ips | logid-0422016400 | eventname-test_botnet | eventname_field-
attack | action-detected | count-1
|
    8). logcat-7 | logcatname-anomaly | logid-0720018432 | eventname-tcp_syn_flood | eventname_
field-attack | action-clear_session | count-1
|
    9). logcat-10 | logcatname-app-ctrl | logid-1059028704 | eventname-Storage.Backup | eventname_
field-appcat | action-pass | count-9
|
    10). logcat-10 | logcatname-app-ctrl | logid-1059028704 | eventname-Video/Audio | eventname_
field-appcat | action-pass | count-3
|
    11). logcat-10 | logcatname-app-ctrl | logid-1059028672 | eventname-im | eventname_field-
appcat | action-pass | count-1
|
    12). logcat-10 | logcatname-app-ctrl | logid-1059028704 | eventname-P2P | eventname_field-
appcat | action-pass | count-1
|
    13). logcat-15 | logcatname-dns | logid-1501054400 | eventname-Domain blocked because it is in
the domain-filter list | eventname_field-logid | action-block | count-1
|
    14). logcat-17 | logcatname-ssl | logid-1700062300 | eventname-SSL connection is blocked due
to the server certificate is blocklisted | eventname_field-logid | action-blocked | count-1
|
    15). logcat-16 | logcatname-ssh | logid-1600061002 | eventname-SSH shell command is detected |
eventname_field-logid | action-passthrough | count-1
|
    16). logcat-16 | logcatname-ssh | logid-1601061010 | eventname-SSH channel is blocked |
eventname_field-logid | action-blocked | count-1
|
    17). logcat-12 | logcatname-waf | logid-1200030248 | eventname-Web application firewall
blocked application by signature | eventname_field-logid | action-blocked | count-1
|
    18). logcat-8 | logcatname-voip | logid-0814044032 | eventname-Logid_44032 | eventname_field-
logid | action-permit | count-1
|
    19). logcat-5 | logcatname-emailfilter | logid-0513020480 | eventname-SPAM notification |
eventname_field-logid | action-blocked | count-1 |
```

<!-- page 5425 -->
**To list blocked security events in the CLI:**

```
# diagnose fortiview result security-log action=blocked
    data(1646862600-1646949001):
    0). logcat-2 | logcatname-virus | logid-0211008192 | eventname-EICAR_TEST_FILE | eventname_
field-virus | action-blocked | count-1
|
    1). logcat-3 | logcatname-webfilter | logid-0318012800 | eventname- | eventname_field-catdesc
| action-blocked | count-2
|
    2). logcat-3 | logcatname-webfilter | logid-0316013056 | eventname-Information Technology |
eventname_field-catdesc | action-blocked | count-1
|
    3). logcat-3 | logcatname-webfilter | logid-0316013056 | eventname-Malicious Websites |
eventname_field-catdesc | action-blocked | count-1
|
    4). logcat-17 | logcatname-ssl | logid-1700062300 | eventname-SSL connection is blocked due to
the server certificate is blocklisted | eventname_field-logid | action-blocked | count-1
|
    5). logcat-16 | logcatname-ssh | logid-1601061010 | eventname-SSH channel is blocked |
eventname_field-logid | action-blocked | count-1
|
    6). logcat-12 | logcatname-waf | logid-1200030248 | eventname-Web application firewall blocked
application by signature | eventname_field-logid | action-blocked | count-1
|
    7). logcat-5 | logcatname-emailfilter | logid-0513020480 | eventname-SPAM notification |
eventname_field-logid | action-blocked | count-1 |
```

<!-- page 5426 -->
