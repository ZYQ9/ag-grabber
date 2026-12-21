---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Incidents & Events"
title: "Automation"
pages: [374, 412]
---

# Automation

<!-- page 374 -->

You can configure playbooks to automate tasks from *Incidents & Events > Automation*.

A Security Automation subscription is required to run at full capacity. For additional information about licensing, please see support.fortinet.com.

## Summary

*Incidents & Events > Automation > Summary* provides a dashboard to review playbook performance at a glance.

This dashboard includes the following widgets:

| **Playbook** **Summary** | The total number of playbooks executed and plabook actions (tasks) executed. |
|---|---|

<!-- page 375 -->

| **Playbooks** **Executed** | The total number of playbooks executed by playbook name in a donut chart. |
|---|---|
| **Total Executed** **Playbooks and** **Actions Trend** | The total number of playbooks executed and actions (tasks) executed in a line chart timeline. |

## Active connectors

*Incidents & Events > Automation > Active Connectors* displays connectors and the automated actions that they can perform in playbooks.

The following connectors are available:

- Local (FortiAnalyzer)

- FortiOS

- FortiGuard

- Active Directory

- FortiAnalyzer Cloud

- FortiAuthenticator

- FortiCASB

- FortiClient EMS / FortiClient EMS Cloud

- FortiEDR

- FortiMail

- FortiManager

- FortiSandbox

- FortiSOC

- FortiWeb

- Generic webhook

- MS Teams

- ServiceNow

- Slack

- VirusTotal

Connectors can be used for automation in playbooks, and they can also be used in incident settings and notification profiles.

Some connectors are available by default, such as the Local, FortiGuard, and VirusTotal connectors. These connectors are used in default playbooks. Other connectors are not visible in the dashboard unless they are created, such as the ServiceNow, Slack, and MS Teams connectors.

Additional connectors are also available from FortiGuard when FortiAnalyzer has a valid license for the Security Automation Service. For more information about this service, see SOC Automation on page 349.

The status of each connector is indicated by a colored icon:

- **Green**: The API connection is successful.

- **Orange**: The API connection is unknown.

<!-- page 376 -->

- **Red**: The API connection is down.

FortiOS devices are organized by standalone, Cooperative Security Fabric (CSF), and high availability (HA). Click the device information on the FortiOS Connector card to view a tree breakdown of the devices.

### Connector actions

This topic provides details for the following connectors:

- Local Connector

- FortiOS Connector

- FortiGuard Connector

- FortiManager Connector

- EMS Connector

- FortiEDR Connector

- FortiMail Connector

- FortiCASB Connector

- FortiAuthenticator Connector

- FortiWeb Connector

- FortiSandbox Connector

- FortiSOC Connector

- FortiAnalyzer Cloud Connector

- VirusTotal Connector

- Active Directory Connector

- vSphere Connector

For more information about the uses of ITSM connectors, see Configuring ITSM connectors on page 392.

### Local Connector

The local connector is the default connector for FortiAnalyzer and is available automatically. The local connector displays a set of predefined FortiAnalyzer actions to be used within playbooks.

Local connectors include the following actions:

| **Name** | **Description** |
|---|---|
| **Update Asset and Identity** | Update FortiAnalyzer's *Asset and Identity*. |
| **Get Events** | Get events. |
| **Get Endpoint Vulnerabilities** | Get endpoint vulnerabilities. |
| **Create Incident** | Create a new incident. |
| **Update Incident** | Update an existing incident. |
| **Attach Data to Incident** | Attach the specified data to an existing incident. |
| **Run Report** | Run the specified FortiAnalyzer report. |
| **Name** | **Description** |
| **Get EPEU from incidents** | Get the EPEU from an incident. |
| **Find Lateral Movement** | Find lateral movement. |
| **Malicious VPN Aggregate** | Malicious VPN aggregate. |
| **Create Incident Threat** **Hunting** | Create incident threat hunting. |
| **Attach Incident Threat** **Hunting** | Attach incident threat hunting. |
| **Branch Operator** | Branch to a task according to the conditions. |
| **Delay Operator** | Delay before running the next task. |
| **Enrich Start** | Start indicator enrichment workflow. |
| **Enrich Aggregate** | Aggregate indicator enrichment results. |
| **Enrich Save** | Save indicator enrichment. |
| **Get Disk Usage** | Get FortiAnalyzer's disk usage. |
| **Get Virtual Memory** | Get FortiAnalyzer's virtual memory. |
| **Get CPU Usage** | Get FortiAnalyzer's CPU usage. |
| **Enrich Users** | Enrich end users with data from the Active Directory server. |
| **Enrich Endpoints** | Enrich end users with data from the Active Directory server. |

<!-- page 377 -->

### FortiOS Connector

The FortiOS connector is added after the first FortiGate has been authorized on an ADOM. Additional devices authorized to the ADOM are displayed as separate entries within the same connector. FortiOS connectors are available in FortiGate and Fabric ADOMs.

**Enabling FortiOS actions**

The actions available with FortiOS connectors are determined by automation rules configured on each FortiGate. Automation rules using the *Incoming Webhook* trigger must be created in FortiOS before they are shown as actions in FortiAnalyzer. FortiOS automation rules are configured on FortiOS in *Security Fabric* *> Automation*. For information on creating FortiOS automation rules, see the FortiOS administration guide.

**Rules for FortiOS actions:**

- Automation rules must use the *Incoming Webhook* trigger.

- Automation rules are configured on FortiGate devices individually.

- When multiple FortiOS connectors are configured, FortiAnalyzer decides which device to call based on the *devid* (serial number) identified in the task. FortiGate serial numbers can be manually entered or supplied by a preceding task.

- Automation rules must have unique names to be displayed in the task's *Action* dropdown menu. Rules sharing the same name will appear only once, as they are considered to be the same automation rule configured on multiple FortiGate devices.

<!-- page 378 -->

FortiOS automation rules are only displayed in *Incidents & Events > Automation > Active Connectors* when

-  they are enabled in FortiOS.

### FortiGuard Connector

The FortiGuard connector is automatically configured when a valid license has been applied to FortiAnalyzer.

FortiGuard connectors include the following actions:

| **Name** | **Description** |
|---|---|
| **Lookup Indicator** | Lookup indicators in FortiGuard to get threat intelligence. |
| **FGD Enrich** | Get the reputation report for indicator enrichment. |

The FortiGuard connector cannot be used in an air-gap environment.

### FortiManager Connector

Using this connector establishes a fabric connection to FortiManager, providing accessibility to certain FortiAnalyzer features on FortiManager.

For more information, see FortiAnalyzer Features and Adding FortiAnalyzer devices using a fabric connection in the FortiManager Administration Guide.

### EMS Connector

FortiClient EMS connectors are configured as Security Fabric connectors. See Configuring security fabric connectors on page 387. Individual FortiClient EMS connector actions can be toggled on and off while editing the connector.

FortiClient EMS connectors include the following actions:

| **Name** | **Description** |
|---|---|
| **Get Endpoints** | Retrieve list of endpoints and all of the related information to enrich FortiAnalyzer asset and identity views. |
| **Quarantine** | Quarantines an endpoint. |
| **Unquarantine** | Unquarantines an endpoint. |
| **Vulnerability Scan** | Run a vulnerability scan on endpoints. |
| **AV Quick Scan** | Run a quick antivirus scan on endpoints. |
| **AV Full Scan** | Run a full antivirus scan on endpoints. |
| **Get Software Inventory** | Retrieve list of software and apps installed on an endpoint to enrich FortiAnalyzer asset view. |
| **Name** | **Description** |
| **Get Process List** | Retrieve list of running process on endpoints OS. |
| **Get Vulnerabilities** | Retrieve list of endpoint vulnerabilities on endpoints OS. |
| **Tag Endpoints** | Tag endpoints. |
| **Untag Endpoints** | Untag endpoints. |

<!-- page 379 -->

### FortiEDR Connector

FortiEDR connectors include the following actions:

| **Name** | **Description** |
|---|---|
| **Create Exception** | Creates a new exception in Fortinet FortiEDR based on the event ID and other input parameters you have specified. |
| **Create IPSet** | Creates an IPSet in Fortinet FortiEDR using the set of IP addresses and other parameters you have specified. |
| **Delete IPSet** | Deletes specific IPSets from Fortinet FortiEDR based on the IPSet names and other input parameters you have specified. |
| **Get Agent Groups** | Retrieves a list of all agent group lists from Fortinet FortiEDR. |
| **Get Collector List** | Retrieves the list of the collectors from Fortinet FortiEDR based on the device names or IDs, and other input parameters you have specified. |
| **Get Event By ID** | Retrieves a specific event from Fortinet FortiEDR based on the event ID you have specified. |
| **Get Event Count** | Retrieves the event count from Fortinet FortiEDR based on the filter parameters you have specified. |
| **Get Event Exceptions** | Retrieves the list of event exceptions from Fortinet FortiEDR based on the event ID and other input parameters you have specified. |
| **Get Event List Extended** | Retrieves archived/unarchived events together from Fortinet FortiEDR based on the filter parameters you have specified. Note: If none of the input parameters that you specify match the events in Fortinet FortiEDR, then an empty result set is returned. |
| **Get Events** | Retrieves all the events from Fortinet FortiEDR that match the condition(s) you have specified. Note: If none of the input parameters that you specify match the events in Fortinet FortiEDR, then an empty result set is returned. This action can be configured for data ingestion. |
| **Get Exception List** | Retrieves the list of all exceptions or specific exceptions from Fortinet FortiEDR based on the input parameters you have specified. |
| **Get IPSet List** | Retrieves a list of IPSets from Fortinet FortiEDR based on the IP address and other input parameters you have specified. |
| **Name** | **Description** |
| **Get Raw Data Items** | Retrieves the raw data items from Fortinet FortiEDR based on the event ID and other input parameters you have specified. |
| **Get Raw JSON Event Data** | Retrieve the raw data of specific events from Fortinet FortiEDR based on the event ID and other input parameters you have specified. |
| **Get System Summary** | Retrieves a summary of the environment from Fortinet FortiEDR. |
| **Isolate Collector** | Isolates a collector from the Fortinet FortiEDR network based on the list of device IDs or names, and other input parameters you have specified. |
| **Move Collectors** | Move collectors between organizations based on the collectors, target collectors group, and other input parameters that you have specified. |
| **Remediate Device** | Takes remedial actions on Fortinet FortiEDR such as killing a process, deleting a file and/or cleaning persistent data on which malware was detected based on the device type, device name/ID, and other input parameters you have specified. |
| **Unisolate Connector** | Unisolates a collector from the Fortinet FortiEDR network based on the device ID and other input parameters you have specified. |
| **Update Events** | Updates events in Fortinet FortiEDR that match the condition(s) you have specified. Note: If none of the input parameters that you specify match the events in Fortinet FortiEDR, then an empty result set is returned. |
| **Update Exception** | Updates a specific exception in Fortinet FortiEDR based on the event ID, exception ID, and other input parameters you have specified. |
| **Update IPSet** | Updates IP addresses in the specific IPSet in Fortinet FortiEDR using the set of IP addresses, the IPSet name, and other parameters you have specified. |

<!-- page 380 -->

### FortiMail Connector

FortiMail connectors are configured as Security Fabric connectors. See Configuring security fabric connectors on page 387.

FortiMail connectors include the following actions:

| **Name** | **Description** |
|---|---|
| **Get Email Statistics** | Query a given email address. |
| **Get Sender Reputation** | Query a given sender's reputation information. |
| **Add Sender to Blocklist** | Update system and domain level blocklist. |
| **Get Session Profile** | Get the session profile from FortiMail. |
| **Delete Session Profile** | Delete the session profile from FortiMail. |
| **Get Sender Block List** | Get the list of blocked senders' email addresses from a session profile. |
| **Name** | **Description** |
| **Get Sender Safe List** | Get the list of safelisted senders' email addresses from a session profile. |
| **Get Recipient Block List** | Get the list of blocked recipients' email adddresses from a session profile. |
| **Get Recipient Safe List** | Get the list of safelisted recipients' email adddresses from a session profile. |
| **Block Sender Email with** **Session Profile** | Block sender's email address with a session profile. |
| **Unblock Sender Email with** **Session Profile** | Unblock sender's email address with a session profile. |
| **Block Recipient Email with** **Session Profile** | Block recipient's email address within a session profile. |
| **Unblock Recipient Email with** **Session Profile** | Unblock recipient's email address within a session profile. |

<!-- page 381 -->

### FortiCASB Connector

FortiCASB connectors are configured as Security Fabric connectors. See Configuring security fabric connectors on page 387.

Creating a FortiCASB connector will automatically create the *Get Cloud Service Data (FortiCasb Connector)* playbook, which must be enabled to use the predefined Default-Shadow-IT-Events event handler. For more information, see Predefined basic event handlers on page 242.

FortiCASB connectors include the following actions:

| **Name** | **Description** |
|---|---|
| **Get Cloud Data from FCASB** | Retrieve cloud application, user, and file information. |

### FortiAuthenticator Connector

The FortiAuthenticator connector includes the following actions:

| **Name** | **Description** |
|---|---|
| **Get Schema** | Retrieves a report for all the endpoint actions within FortiAuthenticator. |
| **Get User List** | Retrieves a list of users from FortiAuthenticator. |
| **Get User** | Retrieves details of a specific user from FortiAuthenticator based on the user ID, username, or email you have specified. |
| **Update User Status** | Updates the user status of a specific user in FortiAuthenticator based on the user ID and status you have specified. |
| **Get User Lockout Policy** | Retrieves User Lockout Policy details from FortiAuthenticator. |

### FortiWeb Connector

The FortiWeb connector includes the following actions:

<!-- page 382 -->

| **Name** | **Description** |
|---|---|
| **Get Anomaly Policy** | Retrieves the domain information of a specific Anomaly Detection policy from FortiWeb based on the policy name you have specified. |
| **Get Blocked IPs** | Retrieves all the blocked IPs from the FortiWeb server. |
| **Unblock IPs** | Release all IPs from the blocked IP list under a specific policy in FortiWeb or release one IP from the blocked IP list under a specific policy in FortiWeb based on the policy name and other input parameters you have specified. |
| **Get Blocked Users** | Retrieves all blocked users or specific blocked users from FortiWeb based on the input parameters you have specified. |
| **Unblock Users** | Releases users from the blocked user list in a server policy in FortiWeb based on the input parameters you have specified. |
| **Get Active Users** | Retrieves a list of active users by user tracking or site publish type from FortiWeb based on the input parameters you have specified. |
| **Delete Active Users** | Deletes active users from a specific policy from FortiWeb based on the policy ID and other input parameters you have specified. |
| **Get Client Info** | Retrieves client information in Client Management in FortiWeb based on the input parameters you have specified. |
| **Delete Client Information** | Deletes information for a specific client from Client Management in FortiWeb based on the client ID you have specified. |
| **Restore Client Threat Score** | Restores the threat score of a specific client to 0 in FortiWeb based on the client ID you have specified. |
| **Get All Virtual Servers** | Retrieves all virtual servers, virtual IP, and interfaces in each virtual server sub-table in the JSON format from FortiWeb. |
| **Get All Physical Servers** | Retrieves the IP addresses in the server pool of all physical servers in the JSON format from FortiWeb. |
| **Get Server Policy Status** | Retrieves the details including the status of a server policy from FortiWeb. |
| **Get Server Policy Traffic** | Retrieves traffic information for traffic on all the system server policies from FortiWeb, or traffic information for a specific system server policy based on the policy name you have specified from FortiWeb. |

### FortiSandbox Connector

The FortiSandbox connector includes the following actions:

| **Name** | **Description** |
|---|---|
| **Get System Status** | Retrieves the status of the system from FortiSandbox. |
| **Get Scan Status** | Retrieves the scan stats for the last 7 days from FortiSandbox. |
| **Get Submission Job List** | Retrieves all job IDs associated with the submission ID you have specified from FortiSandbox. |
| **Name** | **Description** |
| **Get Job Verdict** | Retrieves job verdict detail for job ID you have specified from FortiSandbox. |
| **Get File Rating** | Retrieves file rating for the file type and filehash you have specified from FortiSandbox. |
| **Get URL Rating** | Get rating details for the URL you have specified from FortiSandbox. |
| **Get Job Behavior** | Retrieves job behavior details associated with the file type and filehash you have specified from FortiSandbox. |
| **Toggle FPN State** | Marks specified sample based on the Job ID you have specified as false negative or false positive in FortiSandbox. |
| **Get AV Rescan Result** | Retrieves AV-Rescan results for the time duration you have specified from FortiSandbox. |
| **Get File Verdict** | Retrieves the file verdict details for the file type and filehash you have specified from FortiSandbox. |
| **Get All Installed VM** | Retrieves the names and the clone numbers of all installed VMs on FortiSandbox. |
| **List Filehash or URL From** **Malware Package or URL** **Package** | Retrieves a list of file hashes or URLs based on the type you have specified from the Malware Package or URL Package in FortiSandbox. |

<!-- page 383 -->

### FortiSOC Connector

The *FortiSOC Connector* can be configured to securely forward logs (Fortinet Fabric and third-party) from an on-premise FortiAnalyzer to FortiSOC. For more information about FortiSOC, see the FortiSOC product page in the Fortinet Document Library.

The *FortiSOC Connector* must be configured in the root ADOM. This connector includes the following actions:

| **Name** | **Description** |
|---|---|
| **Forward Logs** | Forward logs to FortiSOC. When configuring the connector, you can edit the following options for this action: **Option** **Description** **Status** Toggle between enabled (default) and disabled. **Sending** **Frequency** Select one of the following: • *Real-time* • *Every 1 Minute* • *Every 5 Minutes* (default) |

| **Option** | **Description** |
|---|---|
| **Status** | Toggle between enabled (default) and disabled. |
| **Sending** **Frequency** | Select one of the following: • *Real-time* • *Every 1 Minute* • *Every 5 Minutes* (default) |

<!-- page 384 -->

### FortiAnalyzer Cloud Connector

The *FortiAnalyzer Cloud Connector* can be configured to securely forward logs to FortiAnalyzer Cloud, allowing you to use FortiAnalyzer Cloud for centralized logging for third-party applications.

You can only configure one *FortiAnalyzer Cloud Connector* per on-premise FortiAnalyzer. This connector can only be enabled in the root ADOM of the on-premise FortiAnalyzer.

The *FortiAnalyzer Cloud Connector* requires an access token from FortiAnalyzer Cloud. To create the access token, see the FortiAnalyzer Cloud Deployment Guide on the Fortinet Document Library.

The *FortiAnalyzer Cloud Connector* can query FortiAnalyzer Cloud with the access token. This token cannot be created or renewed when the FortiAnalyzer Cloud account does not have an add on storage license. FortiAnalyzer Cloud will disconnect from the on-premise FortiAnalyzer when the token is expired or invalid.

The *FortiAnalyzer Cloud Connector* includes the following actions:

| **Name** | **Description** |
|---|---|
| **Forward Logs** | Forward logs to FortiAnalyzer Cloud. When configuring the connector, you can edit the following options for this action: **Option** **Description** **Status** Toggle between enabled (default) and disabled. **Sending** **Frequency** Select one of the following: • *Real-time* • *Every 1 Minute* • *Every 5 Minutes* (default) |

| **Option** | **Description** |
|---|---|
| **Status** | Toggle between enabled (default) and disabled. |
| **Sending** **Frequency** | Select one of the following: • *Real-time* • *Every 1 Minute* • *Every 5 Minutes* (default) |

Once configured and enabled, all non-FortiGate logs, such as FortiMail, FortiClient EMS, or third-party logs in the root ADOM will be forwarded to the FortiAnalyzer Cloud. FortiAnalyzer will not connect to FortiAnalyzer Cloud when the token is expired. You must update the access token for the connector once it is expired.

If the non-FortiGate devices have not yet been added in FortiAnalyzer Cloud, they will appear in the FortiAnalyzer Cloud *Device Manager* to be authorized. Once authorized, the logs can be viewed in the FortiAnalyzer Cloud *Log View*.

You can view the status of the connector from the *Dashboards > Status > FortiAnalyzer Cloud Status* widget. See FortiAnalyzer Cloud Status widget on page 80.

### VirusTotal Connector

The VirusTotal connector is used as part of the indicator enrichment feature through the *Indicator Enrichment* playbook. To enable this connector, you must double-click the connector and add the API key. For more information, see Indicator enrichment on page 344.

The VirusTotal connector includes the following actions:

<!-- page 385 -->

| **Name** | **Description** |
|---|---|
| **Query IP** | Retrieves a report from VirusTotal for the IP address submitted to determine if it is suspicious based on the IP address you have specified. |
| **Query Domain** | Retrieves a report from VirusTotal for the domain submitted to determine if it is suspicious based on the domain name you have specified. |
| **Query URL** | Retrieves a report from VirusTotal for the URL submitted to determine if it is suspicious based on the URL you have specified. |
| **VIRUSTOTAL Enrich** | Enrich the indicator. |

### Active Directory Connector

The Active Directory connector enables FortiAnalyzer to retrieve information about users, groups, and computers in an organization using Windows Active Directory (AD). This connector can help to enrich Asset and Identity information in FortiAnalyzer, providing additional personal, organizational, contact, and operating system details that are not available in raw logs. For more information about how the Active Directory connector can enrich the Asset and Identity information, see Enrich assets and identities with Active Directory on page 200.

In addition, this connector offers a set of actions that can be integrated into playbooks, allowing automated operations against Active Directory.

The Active Directory connector includes the following actions:

| **Name** | **Description** |
|---|---|
| **Add Group Member** | Adds an Active Directory User or Computer as a member to an existing Group in Active Directory based on the Group DN and User or computer DN you have specified. |
| **Add Object** | Add an object entry of User, Group, Computer or Organization Unit (OU) type in Active Directory based on the type of object and other input parameters you have specified. |
| **Advanced Search** | Executes an advanced LDAP query that searches and retrieves AD records based on your custom query. |
| **Delete Object** | Deletes an existing object entry of User, Group, Computer, or Organization Unit (OU) type from Active Directory based on the type of object and other input parameters you have specified. |
| **Disable Computer** | Disables the computer account based on the Distinguished Name or SamAccount Name of the computer you have specified. |
| **Disable User Account** | Disables the account of a specific AD user based on the SamAccount Name or the Email of the user. |
| **Enable Computer** | Enables the specific computer account based on the Distinguished Name or SamAccount Name of the computer you have specified. |
| **Enable User Account** | Enables the account of a specific AD user based on the SamAccount Name or the Email of the user. |
| **Name** | **Description** |
| **Force password reset on** **next logon** | Forces specific Active Directory users to reset their password when they next log on to Active Directory. You can specify the user who requires to reset their password based on the SamAccount Name, Email, or Distinguished Name (DN) of the user. |
| **Get All Objects Details** | Searches and retrieves all records from AD based on a specified search object, such as a user, computer, or group. |
| **Global Search** | Searches and retrieves records from AD using global search, based on the specified search object, such as user, computer, group, search attribute, or a search attribute value. |
| **Remove Group Member** | Removes an Active Directory User or Computer as a member from an existing Group in Active Directory based on the Group DN and User or computer DN you have specified. |
| **Reset Password** | Resets the password for a specific AD user based on the SamAccount Name or the Email, or the Distinguished Name (DN) of the user. This action is only available when the AD connection is configured with TLS enabled. |
| **Update Object** | Updates an existing object entry of User, Group, Computer, or Organization Unit (OU) type in Active Directory based on the type of object and other input parameters you have specified. |

<!-- page 386 -->

### vSphere Connector

The vSphere connector includes the following actions:

| **Name** | **Description** |
|---|---|
| **Ingest vSphere Server Event** **Logs** | Retrieves event logs from vSphere and ingests into FortiAnalyzer. |

When you save a vSphere connector, a new playbook will automatically be added in the backend named, *Ingest* *vSphere Server Event Logs*. This playbook is run as per the schedule defined in the *Data Ingestion* tab. To configure *Data Ingestion*, see Configuring security fabric connectors on page 387. This playbook is not visible in the GUI, however its logs are available for troubleshooting under *Playbook Monitor* .

After the first time the playbook is run, it will pull all the logs from the vSphere server to FortiAnalyzer. It will also create a new *External-SIEM-Events* device in *Device Manager*; the device is automatically authorized and only one of such device is created per ADOM for all of the third-party connectors. Then the logs pulled from the server can be seen in *Log View > Logs > All* alongside other Fabric/SIEM logs; the logs are parsed by the predefined VMware Log Parser and assigned to the new external SIEM device. In *Log Browse*, the logs files will be available from the new device. The next time the playbook runs, only the new logs after the previous pull will be fetched and added to *Log View*.

The FortiAnalyzer CLI command "`diagnose test application fazwatchd 10`" can be used to check the ingestion stats or to manually trigger a playbook:

```
diagnose test application fazwatchd 10
Airflow Diag Usage:
info show generic airflow information
scheduler show airflow scheduler status
global-monitor show global monitor status
health-check-stat show health check status
ingestion-stat show data ingestion status
trigger-playbook execute a playbook
reset reset airflow database
logging-level set airflow logging level
reset-log-dir reset airflow log directory
```

<!-- page 387 -->
### Configuring security fabric connectors

You can use the *Active Connectors* pane to create the following types of security fabric connectors:

- FortiClient EMS

- FortiMail

- FortiCASB

- FortiAuthenticator

- FortiWeb

- FortiSandbox

- vSphere

- FortiEDR

- FortiAnalyzer Cloud

- FortiSOC

The following connectors cannot be created from the *Create New* action. However, they can be viewed and/or edited from the *Active Connectors* pane.

- Local Connector: The local connector is the default connector for FortiAnalyzer and is available automatically.

- FortiOS Connector: The FortiOS connector is added after the first FortiGate has been authorized on an ADOM. Additional devices authorized to the ADOM are displayed as separate entries within the same connector.

- FortiGuard Connector: The FortiGuard connector is automatically configured when a valid license has been applied to FortiAnalyzer.

- FMG Connector: You can edit and enable this connector to establish a fabric connection to FortiManager. See Adding FortiAnalyzer devices using a fabric connection in the FortiManager Administration Guide.

Further connectors may be available from FortiGuard with a license for the FortiAnalyzer Security Automation Service. See SOC Automation on page 349

Once configured, Security Fabric connectors enrich incident response related actions available in playbooks.

**To create a Security Fabric connector:**

**1.** Go to *Incidents & Events > Automation > Active Connectors*, and click *Create New*. Alternatively, if a card for the connector that you want to create, you can *Edit* to configure and enable the connector. The *Create New Fabric Connector* pane displays. **2.** Under *Security Fabric*, select one of the available connector types. **3.** In the *Configuration* tab, configure the following options for: FortiClient EMS

<!-- page 388 -->

| **Option** | **Description** |
|---|---|
| **Type** | Select *FortiClient EMS* or *FortiClient EMS Cloud*. |
| **Name** | Type a name for the Security Fabric connector. |
| **Description** | (Optional) Type a description for the Security Fabric connector. |

| **FortiClient** **EMS** | IP/FQDN | Type the IP address or FQDN for the Security Fabric device. |
|---|---|---|

| Username | Type the username for the Security Fabric device. |
|---|---|
| Password | Type the password for the Security Fabric device. |
| Verify SSL | Enable to verify SSL. |

| **FortiClient** **EMS Cloud** | Account ID | Super users can type the account ID of the FortiClient EMS Cloud instance. For non-super users, the field is automatically populated with the default account ID. The FortiAnalyzer device must be registered with FortiCloud to create and update the connector as a non-super user. The FortiClient EMS must be v7.0 or later. After the FortiClient EMS Cloud connector is created, the connector's health-check sends an authentication request with SNI (the account ID) to the EMS instance. The authentication request from the FortiAnalyzer device must be approved in EMS: *Administration > Fabric Devices*. For more information, see *FortiClient* on the Fortinet Document Library. |
|---|---|---|

| Verify SSL | Enable to verify SSL. |
|---|---|

| **Site** | If sites are enabled in EMS, enter the site. |
|---|---|

FortiMail

| **Option** | **Description** |
|---|---|
| **Name** | Type a name for the Security Fabric connector. |
| **Description** | (Optional) Type a description for the Security Fabric connector. |
| **IP/FQDN** | Type the IP address or FQDN for the Security Fabric device. |
| **Username** | Type the username for the Security Fabric device. |
| **Password** | Type the password for the Security Fabric device. |

FortiCASB

| **Option** | **Description** |
|---|---|
| **Name** | Type a name for the Security Fabric connector. |
| **Description** | (Optional) Type a description for the Security Fabric connector. |
| **IP/FQDN** | Type the IP address or FQDN for the Security Fabric device. |
| **Option** | **Description** |
|  | Use the FortiCASB FQDN for your chosen server location. The server location is selected when creating your FortiCASB account. Use `forticasb.com` for global servers or `eu.forticasb.com` for EU based servers. |
| **Account ID** | Enter the credentials token used for authentication. To create a FortiCASB credentials token, log in to FortiCASB with your account, go to *Home > Manage Company > API Setting*, and click *Generate New*. For more information, see *FortiCASB* on the Fortinet Docs Library. |

<!-- page 389 -->

FortiAuthenticator

| **Option** | **Description** |
|---|---|
| **Name** | Type a name for the Security Fabric connector. |
| **Description** | (Optional) Type a description for the Security Fabric connector. |
| **IP/FQDN** | Type the IP address or FQDN for the Security Fabric device. |
| **User Name** | Type the username for the Security Fabric device. |
| **API Key** | Enter the API key for the FortiAuthenticator device. |

FortiWeb

| **Option** | **Description** |
|---|---|
| **Name** | Type a name for the Security Fabric connector. |
| **Description** | (Optional) Type a description for the Security Fabric connector. |
| **IP/FQDN** | Type the IP address or FQDN for the Security Fabric device. |
| **User Name** | Type the username for the Security Fabric device. |
| **Password** | Type the password for the Security Fabric device. |
| **FortiWeb ADOM** | Enter the FortiWeb ADOM that the device is in. |

FortiSandbox

| **Option** | **Description** |
|---|---|
| **Name** | Type a name for the Security Fabric connector. |
| **Description** | (Optional) Type a description for the Security Fabric connector. |
| **IP/FQDN** | Type the IP address or FQDN for the Security Fabric device. |
| **User Name** | Type the username for the Security Fabric device. |
| **Password** | Type the password for the Security Fabric device. |
| **FortiSandBox Version** | Enter the version of the FortiSandbox device. |
| **FortiSandBox Instance Type** | Select the FortiSandbox instance type: On Premise or Cloud. |

<!-- page 390 -->

vSphere

| **Option** | **Description** |
|---|---|
| **Name** | Type a name for the Security Fabric connector. |
| **Description** | (Optional) Type a description for the Security Fabric connector. |
| **IP/FQDN** | Type the IP address or FQDN for the data source. |
| **User Name** | Type the username for the data source. |
| **Password** | Type the password for the data source. |

FortiEDR

| **Option** | **Description** |
|---|---|
| **Name** | Type a name for the FortiEDR connector. |
| **Description** | (Optional) Type a description for the FortiEDR connector. |
| **IP/FQDN** | Type the IP address or FQDN for the FortiEDR device. |
| **User Name** | If the user on FortiEDR is configured for all organizations, type the user name. If the user on FortiEDR is configured with access for a specific organization, type the organization and user name. Use the following format: <organization>\<user name>. |
| **Password** | Type the password for the FortiEDR user. |

FortiAnalyzer Cloud

The *FortiAnalyzer Cloud Connector* must be added in the root ADOM. See Connector actions on page 376.

| **Option** | **Description** |
|---|---|
| **Name** | Type a name for the FortiAnalyzer Cloud Connector. |
| **Description** | (Optional) Type a description for the FortiAnalyzer Cloud Connector. |
| **Access Token** | Paste the *Access Token* created in FortiAnalyzer Cloud. |
| **Token Expiry Date** | Populated based on the *Access Token*. Displays the expiry date for the access token. |
| **FortiAnalyzer Cloud SN** | Populated based on the *Access Token*. Displays the FortiAnalyzer Cloud serial number. |
| **Region** | Populated based on the *Access Token*. Displays the region for the FortiAnalyzer Cloud. |
| **Token Type** | Populated based on the *Access Token*. Displays the token type. |

FortiSOC

<!-- page 391 -->

The *FortiSOC Connector* must be added in the root ADOM.

| **Option** | **Description** |
|---|---|
| **Name** | Type a name for the FortiSOC Connector, or use the default. |
| **Description** | (Optional) Type a description for the FortiSOC Connector, or use the default. |
| **Access Token** | Paste the *Access Token* created in FortiSOC. To create, renew, and manage access tokens, see the FortiSOC Administration Guide on the Fortinet Document Library. |
| **Status** | Enable (default) or disable the connector. |
| **Token Expiry Date** | Populated based on the *Access Token*. Displays the expiry date for the access token. |
| **FortiSOC SN** | Populated based on the *Access Token*. Displays the FortiSOC serial number. |
| **Region** | Populated based on the *Access Token*. Displays the region for the FortiSOC. |
| **Token Type** | Populated based on the *Access Token*. Displays the token type. |

**4.** In the *Action* tab, view the actions available with the Security Fabric connector. For the *FortiAnalyzer Cloud Connector* and *FortiSOC Connector*, edit the *Forward Logs* action and set the following:

- *Status*: Toggle to enabled (default) or disabled.

- *Sending Frequency*: Select *Real-time*, *Every 1 Minute*, or *Every Five Minutes* (default). **5.** If available, in the *Data Ingestion* tab, enable or disable the *Status* according to your needs. This feature allows you to define schedules for when to pull the logs from the external resource. This feature is only available for applicable connectors and it is disabled by default. If enabled, configure the following:

| **Option** | **Description** |
|---|---|
| **Schedule Selection** | Select *Single Schedule* or *Custom Schedule*. • *Single Schedule*: configure the data ingestion schedule for all available enabled actions. • *Custom Schedule*: select each enabled action and click *Edit* to configure its data ingestion schedule. |
| **The start time of the** **schedule** | Select the date and time to begin the data ingestion schedule. |
| **The end time of the** **schedule** | Select the date and time to end the data ingestion schedule. |
| **Option** | **Description** |
| **The interval unit of the** **schedule** | Select the unit to set the interval for the schedule: • *N-MINUTES* • *N-HOURS* • *N-DAYS* • *CRON* |
| **The interval value of the** **schedule** | Set the integer. This is the interval for data ingestion according to *The* *interval unit of the schedule*. For example: • *The interval unit of the schedule* = N-HOURS • *The interval value of the schedule* = 5 Data ingestion is scheduled for every 5 hours. |
| **Actions** | Enable the *Actions* that should perform data ingestion at the set schedule. Data ingestion schedules can only be configured for some actions; these actions are indicated in the *Actions* tab for the connector. |

<!-- page 392 -->

**6.** To save the connector, click *OK*. After the connector is saved, it is visible in *Incidents & Events > Automation > Active Connectors* with a toggle to enable or disable the connector. **7.** Toggle the status of the connector to disabled or enabled according to your needs.

After the Security Fabric connector is created, playbooks configured in *Incidents & Events > Automation >* *Playbook* can use the connector to execute automated actions. For a list of connector actions available in playbooks, see Connector actions on page 376.

Default playbooks are automatically created when configuring some Security Fabric connectors. For more information on playbooks, see Playbooks on page 397.

**To edit a Security Fabric connector:**

**1.** Go to *Incidents & Events > Automation > Active Connectors*. **2.** Select a Security Fabric connector, and click *Edit*. The *Edit Connectors* pane displays. **3.** Edit the settings, and click *OK*.

### Configuring ITSM connectors

You can use the *Active Connectors* tab to create the following types of ITSM connectors:

- MS Teams

- ServiceNow

- Slack

- Webhook, a generic connector

You can create ITSM connectors for ServiceNow, Slack, MS Teams, and Webhook.

<!-- page 393 -->

**To create an ITSM connector:**

**1.** Go to *Incidents & Events > Automation > Active Connectors*, and click *Create New*. **2.** Under *ITSM*, select one of the available connector types.

<!-- page 394 -->

**3.** Configure the following options, and click *OK*:

| **Property** | **Description** |
|---|---|
| **Name** | Type a name for the fabric connector. |
| **Description** | (Optional) Type a description for the fabric connector. |
| **Protocol** | Select *HTTPS*. For Slack connectors and Generic connectors, you can also select *HTTP*. |
| **Port** | Specify the port FortiAnalyzer uses to communicate with the external platform. |
| **Method** | For ServiceNow and MS Teams connectors, select *POST*. For Slack connectors, select *POST* or *PUT*. For Generic connectors, select one of the following: • *POST* • *PUT* • *GET* • *PATCH* • *DELETE* |
| **Title** | Type a title for the fabric connector. |
| **URL** | Type the URL of the external platform. This option is not available for the MS Teams Connector. Using ServiceNow as an example, copy and paste the URL from *ServiceNow API URL* in the *Connection to ServiceNow API* section in *ServiceNow > FortiAnalyzer System Properties*. |
| **Custom HTTP Header** | Enable to use custom HTTP headers. This option is only available for Generic connectors. These headers store information in the form of key-value pairs. They can be used for communcation control, content description, authentication, session management, caching, and more. If enabled, add any number of *HTTP Headers* by clicking the plus sign (+). Enter the key-value pairs. When *Custom HTTP Header* is enabled, *HTTP* *Authentication* is no longer available for the connector. This is because you can use the custom HTTP headers for HTTP authentication instead. |
| **Teams Webhook URL** | Type the incoming webhook URL created in MS Teams. This option is only available for the MS Teams Connector. |
| **HTTP Body** | Type the HTTP body of the message that should be sent by the connector. This option is only available for Generic and MS Teams connectors. |
| **Property** | **Description** |
|  | For example, `{ \"text\": \"<message to send>\" }`. You also use `${}` for macros in the message. For a list of supported macros, see Supported macros for the MS Teams Connector. |
| **HTTP Authentication** | Enable or disable HTTP authentication. This option is not available for the *MS Teams Connector*. If enabled, select *Basic* or *OAuth2* authentication type. Using ServiceNow with *Basic* authenictation as an example, enter the username and password from the *Connection to ServiceNow API* section in *ServiceNow > FortiAnalyzer System Properties*. Using a Generic webhook connector with *OAuth2* authentication as an example, enter the URL of the token service as well as the client ID and client secret for authentication. |
| **Status** | Enable or disable the fabric connector. |

<!-- page 395 -->

**To use a generic connector:**

Generic webhook connectors can be used to send notifications about incidents and events. After it is created, the connector can be added in the incident settings or in notification profiles for event handlers. They can also be used as part of a playbook; for example, see Playbook examples on page 401.

- Configuring incident settings on page 222

- Creating notification profiles on page 328

- Playbooks on page 397

**To use a ServiceNow connector:**

ServiceNow connectors can be used to post incident change notices. After it is created, the ServiceNow connector can be added in the incident settings or as part of a playbook.

- Configuring incident settings on page 222

- Playbooks on page 397

**To use a Slack connector:**

Slack connectors can be used to send messages in Slack about incidents and events. After it is created, the Slack connector can be added in the incident settings or notification profiles for event handlers.

- Configuring incident settings on page 222

- Creating notification profiles on page 328

**To use an MS Teams connector:**

MS Teams connectors can be used to send messages in MS Teams about incidents and events. After it is created, the MS Teams connector can be added in the incident settings, notification profiles for event handlers, or as part of a playbook.

<!-- page 396 -->

- Configuring incident settings on page 222

- Creating notification profiles on page 328

- Playbooks on page 397

**To edit an ITSM connector:**

**1.** Go to *Incidents & Events > Automation > Active Connectors*. **2.** Select an ITSM connector, and click *Edit*. The *Edit Connectors* pane displays. **3.** Edit the settings, and click *OK*.

**Supported macros for the MS Teams Connector**

| **Category** | **Variable** | **Macro** | **Description** |
|---|---|---|---|
| Global | type | ${type} | Notification type |
| Global | adom | ${adom} | Adom name |
| Global | from | ${from} | FAZ SN |
| Global | timestamp | ${timestamp} | Notification timestamp |
| Event | event | ${event} | All event fields |
| Event | eventid | ${event.eventid} | Event id |
| Event | alertid | ${event.alertid} | Alert id (same with eventid, but name consistent with previous notification format) |
| Event | logtype | ${event.logtype} | Log type |
| Event | devtype | ${event.devtype} | Device type |
| Event | eventtime | ${event.eventtime} | Event time |
| Event | alerttime | ${event.alerttime} | Alert time (same with eventtime, but name consistent with previous notification format) |
| Event | firstlogtime | ${event.firstlogtime} | First log time |
| Event | lastlogtime | ${event.lastlogtime} | Last log time |
| Event | devid | ${event.devid} | Device id |
| Event | devname | ${event.devname} | Device name |
| Event | eventtype | ${event.eventtype} | Event type |
| Event | groupby1 | ${event.groupby1} | groupby1 |
| Event | groupby2 | ${event.groupby2} | grouby2 |
| Event | groupby3 | ${event.groupby3} | grouby3 |
| **Category** | **Variable** | **Macro** | **Description** |
| Event | indicator | ${event.indicator} | indicator |
| Event | severity | ${event.severity} | severity |
| Event | subject | ${even.subject} | subject |
| Event | tag | ${event.tag} | tag |
| Event | triggername | ${event.triggername} | Trigger name |
| Event | vdom | ${event.vdom} | vdom |
| Event | epid | ${event.epid} | epid |
| Event | euid | ${event.euid} | euid |
| Event | epip | ${event.epip} | epip |
| Event | epname | ${event.epname} | epname |
| Event | euname | ${event.euname} | euname |
| Event | extrainfo | ${event.extrainfo} | Additional info |
| Event | log-length | ${event.log-length} | Log length |
| Event | log-detail | ${event.log-detail} | Log detail |
| Incident | incident | ${incident} | All incident fields |
| Incident | incid | ${incident.incid} | Incident ID |
| Incident | type | ${incident.type} | Notification type |
| Incident | revision | ${incident.revision} | revision |
| Incident | attach_revision | ${incident.attach_ revision} | attach revision |

<!-- page 397 -->

## Playbooks

Playbooks include a starter event (a trigger) and one or more tasks configured with automated actions. A task is run as soon as the playbook is triggered and all connected tasks preceding it are complete.

To manage playbooks, administrators must be assigned an administrator profile with *Read-Write* permissions for *Incidents & Events*. See Administrator profiles on page 593.

To manage playbooks, go to *Incidents & Events > Automation > Playbook.* The following options are available:

| **Create New** | Create a new playbook. Playbooks can be created from scratch or by using playbook templates. |
|---|---|
| **Run** | Run selected playbooks that are configured with the *ON_DEMAND* trigger. |
|  | When you run a playbook, you will be asked to configure the parameters in the *Manually Run Playbook* dialog. Once run, the *Playbook Tasks* dialog displays the live progress of the job, including the following information: • Job details, including Job ID, Playbook name, Trigger, Start Time, End Time, and Status. • Timeline for each task in the playbook. • Raw logs for each task in the playbook; select the task in the timeline to display the related raw log. You can run playbooks directly from an incident, when appropriate. See Analyzing an incident on page 218. |
| **Edit** | Edit the selected playbook. |
| **Clone** | Clone the selected playbook. |
| **Delete** | Delete the selected playbook. |
| **Enable** | Enable the selected playbook. |
| **Disable** | Disable the selected playbook. |
| **Import** | Import a playbook. For more information, see Importing and exporting playbooks on page 409. |
| **Export** | Export the selected playbook. For more information, see Importing and exporting playbooks on page 409. |
| **Column Settings** | Choose which columns are displayed in the playbook table. |
| **Search** | Perform a text search for the playbook name, description, created time, and modified time. |

<!-- page 398 -->

### Creating a playbook

When creating or editing a playbook, you can click and drag to pan the view of the playbook editor. View controls are also available in the top right of the pane to zoom in, zoom out, and fit view.

**To create a playbook:**

**1.** Go to *Incidents & Events > Automation > Playbook*, and click *Create New*. Select a playbook template or choose *New Playbook created from scratch*. The playbook editor opens.

When a playbook template is selected, the playbook designer is automatically populated with a trigger and one or more tasks. You can configure trigger filter conditions and add or remove tasks to customize the playbook. See Playbook templates on page 405.

**2.** Click within the playbook's title field to change its name and description.

<!-- page 399 -->

**3.** Select a playbook trigger from the *Triggers* menu and configure the trigger's filter conditions.

Once the trigger is created, it is displayed in the playbook editor with highlighted connector points. For more information on the available playbook triggers, see Playbook triggers and tasks on page 406. **4.** Add playbook tasks. Drag-and-drop any connector point to add a new task. The *Tasks* window is displayed showing available connectors. See Connector actions on page 376.

**5.** Select a connector type and configure an automated action:

| **Name** | Enter a name for the task. |
|---|---|
| **Description** | Enter a description of the task. |
| **Connector** | Select a connector to use from the dropdown menu. See Connector actions on page 376. |
| **Action** | Select the automated action to be performed. |
| **Parameters** | Configure the parameters for the selected action. |

<!-- page 400 -->

**6.** Connect playbook tasks. Additional connector points can be added to connect this task to other tasks in the playbook. A task automatically begins once *all* preceding tasks connected to it have been completed. A playbook ends when there are no additional tasks to run.

**7.** (Optional) Manage your playbook by clicking on one of the options displayed when hovering your mouse over the trigger or task:

- **Edit**: Edit the trigger or task.

- **Delete**: Delete the task. **8.** Click *Save Playbook*.

### Enabling and disabling playbooks

Once created, playbooks can be enabled or disabled through the playbook editor. Enabled playbooks will run as soon as their trigger conditions are met. Playbooks configured with the *On_Demand* trigger start when manually initiated by the administrator in *Incidents & Events > Automation > Playbook* or an Incident's *Analysis* page.

**To enable or disable a playbook:**

**1.** Go to *Incidents & Events > Automation > Playbook*. **2.** Edit a previously configured playbook.

<!-- page 401 -->

**3.** In the playbook designer, toggle *Enabled*, as needed. **4.** Click *Save Playbook*. Alternatively, you can select the playbook and click *Enable* or *Disable* in the toolbar.

### Playbook examples

This topic includes the following playbook examples:

- Example: Using a FortiGuard connector

- Example: Using generic connectors in a playbook

**Example: Using a FortiGuard connector**

The FortiGuard connector is automatically configured when a valid *Indicators of Compromise Service* license has been applied to FortiAnalyzer. For more information about this license, see Viewing Indicators of Compromise on page 120.

The FortiGuard connector can be used to perform an indicator lookup, which is used to determine the related threat information for the indicator value (IP, URL, or domain).

For example, an admin investigating an incident in FortiAnalyzer notices some traffic with unknown URLs. With the help of the FortiGuard real-time threat intelligence service, the admin can determine the enrichment information of the URL and then conclude if it is suspicious or not.

In the below example, a playbook is created to manually perform the indicator lookup and attach the data to an existing incident.

**1.** In *Incidents & Events > Automation > Playbook*, create a new playbook from scratch. **2.** For *Triggers*, select *ON_DEMAND*. **3.** Create a task using the FortiGuard connector with the following configuration:

| **Name** | Enter a name for the connector. |
|---|---|
| **Description** | Optionally, enter a description for the connector. |
| **Connector** | Select *FortiGuard Connector*. |
| **Action** | Select *Lookup Indicator*. The *Indicator Value* field displays. |
| **Indicator Value** | Select *Playbook Starter* and *indicator_value*. |
| **Indicator Type** | Select *Playbook Starter* and *indicator_type*. |

<!-- page 402 -->

**4.** Create a task using the FortiAnalyzer (local) connector with the following configuration:

| **Name** | Enter a name for the connector. |
|---|---|
| **Description** | Optionally, enter a description for the connector. |
| **Connector** | Select *Local Connector*. |
| **Action** | Select *Attach Data to Incident*. The *Incident ID* and *Attachment* fields display. |
| **Incident ID** | Select *Playbook Starter* and *incident_id*. |
| **Attachment** | Select *Lookup Indicator* and *indicators*. |

**5.** Save the playbook.

<!-- page 403 -->

**6.** When you run the playbook, you will enter the indicator type and value.

You can run the playbook directly from the incident to automatically populate the incident ID. Otherwise, you can manually enter the ID when running the playbook.

The *indicator_value* is a malicious IP, URL, or domain. The FortiGuard connector checks the FortiGuard threat database for information related to the indicator. If there is a match for the entered IP, URL, or domain in the threat database, the information from FortiGuard will be attached to the incident. **7.** In *Incidents & Events > Incidents*, open the *Incident Analysis* pane for the incident. **8.** To view the attached results from the playbook, go to the *Indicators* widget.

<!-- page 404 -->

**9.** To view the threat details pulled from FortiGuard, click *Details* in the *Actions* column.

**Example: Using generic connectors in a playbook**

The below playbook is configured to get the channel ID from one task and then use it in another task to send the alerts to a protected server.

This example uses generic webhook connectors. For information about configuring generic connectors, see Configuring ITSM connectors on page 392.

While the URL is included when configuring a generic connector, you will be required to enter the URL again when using the generic webhook connector in the playbook. See the *url* field in the example below.

<!-- page 405 -->

## Playbook templates

When a playbook template is selected, the playbook designer is automatically populated with a trigger and one or more tasks. You can configure, add, or remove tasks to customize the playbook.

<!-- page 406 -->

When creating a new playbook, the following predefined templates are available:

| **Connector** | **Name** | **Description** |
|---|---|---|
| **FAZ Localhost** | **Compromised Host** **Incident** | Playbook to create an incident on FortiAnalyzer compromised hosts detected by the IoC feature. |

| **Critical Intrusion** **Incident** | Playbook to create an incident on FortiAnalyzer for critical intrusions detected by IPS. |
|---|---|
| **Attach Endpoint** **Vulnerability List to** **Incident** | Playbook to collect the list of endpoint vulnerabilities from logs and attach it to an incident. |

| **FortiOS** | **Quarantine Endpoint by** **FortiOS** | Playbook to quarantine an endpoint by FOS connector providing the MAC address or FortiClient UID. |
|---|---|---|
| **FortiClient EMS** | **Update Asset and** **Identity Database** | Playbook to automatically update FortiAnalyzer Asset and Identity database with endpoint and user information from EMS. |

| **Run AV Scan on** **Endpoint** | Playbook to run AV scan on an endpoint by EMS Connector. |
|---|---|
| **Run Vulnerability Scan** **on Endpoint** | Playbook to run a vulnerability scan on an endpoint. |
| **Quarantine Endpoint by** **EMS** | Playbook to quarantine an endpoint by EMS connector. |
| **Unquarantine Endpoint** **by EMS** | Playbook to unquarantine an endpoint by EMS connector. |
| **Enrich Incident with** **Process List** | Playbook to get running processes on endpoint by EMS connector and attach to an incident. |
| **Enrich Incident with** **Vulnerability List** | Playbook to collect the list of endpoint vulnerabilities from logs and attach to an incident. |
| **Enrich Incident with** **Software Inventory** | Playbook to get software inventory from endpoint by EMS connector and attach to an incident. |

## Playbook triggers and tasks

### Triggers

Triggers determine when a playbook is to be executed. Triggers are always the first step in a playbook, and each playbook can only include one trigger. Once a playbook has been triggered, it flows through the remaining tasks as defined by the routes in the playbook using the trigger as a starting point.

The following playbook triggers are available:

<!-- page 407 -->

| **Trigger** | **Description** |
|---|---|
| **EVENT_TRIGGER** | The playbook is run when an event is created that matches the configured filters. You can configure filters that require *All of the following conditions* to be met or *Any of the following conditions* to be met. When no filters are set, all events will trigger the playbook. |
| **INCIDENT_TRIGGER** | The playbook is run when an incident is created that matches the configured filters. You can configure filters that require *All of the following conditions* to be met or *Any of the following conditions* to be met. When no filters are set, all incidents will trigger the playbook. |
| **ON_SCHEDULE** | The playbook is run during the configured schedule. You can define the start time, end time, interval type, and interval frequency for the schedule. |
| **ON_DEMAND** | The playbook is run when manually started by an administrator. You can run playbooks configured with the *ON_DEMAND* trigger from *Incidents & Events > Automation > Playbook* or within an incident's *Incident* *Analysis* page. |

### Tasks

Tasks include automated actions that take place on FortiAnalyzer or devices with configured connectors. See Connector actions on page 376.

Tasks can be linked together in sequences. A task's automated action will only begin once the playbook is triggered and all preceding connected tasks are complete.

Tasks can be configured with default input values or take inputs from the trigger or preceding tasks. For more information about linking and configuring tasks in a playbook, see Playbooks on page 397.

FortiOS actions are configured using automation rules created on FortiGate. For more information on enabling FortiOS actions in tasks, see Connector actions on page 376.

## Configuring tasks using variables

Variables can be used when configuring playbook tasks. There are two types of playbook variables, including output variables and trigger variables.

For a list of trigger and output variables that can be used when configuring playbook tasks, see FortiAnalyzer Playbook Variables on the Fortinet Docs Library.

<!-- page 408 -->

**Output variables**

Output variables allow you to use the output from a proceeding task as an input to the current task. For example, the report generated in one task can be attached to an incident in a second task. For a list of output types, see *Incidents & Events > Automation > Connectors*. A task ID is created automatically for each task added to the playbook.

Output variables use the following format:

**Format**: `${<task_id>.<output>}`

**Example**: `${id_2c7_84b_2c5_f47.vulnerabilities}`

**Obtaining task IDs**

Task IDs are not currently displayed within a task. To view a task ID, the following workaround can be used. **1.** Create a new task in the playbook using the Local Connector action *Attach Data to* *Incident*. **2.** In the *Attachment* dropdown, select a preceding task to view its task ID. You can switch to text mode to copy the value after selection.

**Trigger (incident and event) variables**

Trigger variables allow you to use information from the trigger (starter) of a playbook when it has been configured with an incident or event trigger.

For example, the *Run Report* action can include a filter for the endpoint IP address from the event that triggered the playbook.

Trigger variables use the following format:

**Format**: `${trigger.<variable>}`

**Example**: `${trigger.epip}`

<!-- page 409 -->

## Importing and exporting playbooks

You can import or export playbooks, including the connectors required to support the playbook, by using the right-click context menu in the playbook dashboard.

**To import a playbook:**

**1.** Go to *Incidents & Events > Automation > Playbook*. **2.** Right-click in the playbook dashboard, and click *Import*. The *Import Playbook* dialog appears. **3.** Click *Browse* and select the playbook file to be imported. When the playbook file includes connectors, a toggle allowing you to include or exclude the connectors

<!-- page 410 -->

during the import process is displayed.

**4.** Click *OK*. A message is displayed confirming that the playbook was imported successfully.

**To export a playbook:**

**1.** Go to *Incidents & Events > Automation > Playbook*. **2.** Highlight the playbook(s) that you want to export, then right-click in the dashboard and click *Export*. The *Export Playbook* dialog opens.

<!-- page 411 -->

**3.** Configure the settings for exporting the selected playbook: **a.** *Do you want to include Connector*: When enabled, connectors required to run this playbook will be included in the exported file. **b.** *Select Export Data Type*: Select the export file type as either plain text JSON or zipped/base 64 encoded JSON. **4.** Click *OK*.

When an imported playbook has the same name as an existing playbook, FortiAnalyzer will automatically create a new name which includes the import timestamp to avoid a conflict.

## Playbook Monitor

You can view the status of playbook jobs in *Incidents & Events > Automation > Playbook Monitor*.

You can perform the following actions on the *Playbook Monitor* table:

- Click *Refresh* to refresh the table view.

- Select the checkbox for playbook jobs and click *Delete* to remove them from the table view.

- Use the *Search* field to find specific playbook jobs.

The *Playbook Monitor* table includes the following columns:

| **Column** | **Description** |
|---|---|
| **Job ID** | The unique ID of the playbook job. The ID includes the date and time that the job began as well as a unique number. |
| **Playbook** | The name of the playbook as configured in *Incidents & Events > Automation* *> Playbook* . |
| **User** | Displays the name of the administrator who started the playbook job when configured with the *On Demand* trigger. |
| **Start Time** | The date and time that the job began. |
| **End Time** | The date and time that the job ended. |
| **Status** | The current status of the job. Statuses include: • **Running**: The job is currently running. • **Success**: The job has finished with all tasks completed successfully. • **Failed**: The job has finished with one or more tasks failing to complete successfully. |
| **Details** | Clicking the *Details* icon shows the status of each task run by the playbook. After double-clicking a record in the table or clicking the *Details* icon for a playbook job, the *Playbook Tasks* dialog displays. This dialog includes the live or historical progress of the job, including the following information: • Job details, including Job ID, Playbook name, Trigger, Start Time, End |
| **Column** | **Description** |
|  | Time, and Status. • Timeline for each task in the playbook. • Raw logs for each task in the playbook; select the task in the timeline to display the related raw log. |

<!-- page 412 -->

Task statuses include:

| **Task status** | **Description** |
|---|---|
| **Scheduled** | Scheduled to run. |
| **Success** | Completed successfully. |
| **Failed** | Failed to complete. |
| **Upstream_failed** | Failed because the task could not connect with an upstream device. |

Playbook jobs that include one or more failed tasks are labeled as *Failed* in Playbook Monitor, however, individual actions may have been completed successfully.
