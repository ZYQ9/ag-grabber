---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Incidents & Alerts"
title: "Automation"
pages: [401, 437]
---

# Automation

<!-- page 401 -->

You can configure connectors and playbooks to automate tasks from *Incidents & Alerts > Automation*.

A Security Automation subscription is required to run at full capacity. For additional information about licensing, please see support.fortinet.com.

## Summary

*Incidents & Alerts > Automation > Summary* provides a dashboard to review playbook performance at a glance.

This dashboard includes the following widgets:

| **Playbook** **Summary** | The total number of playbooks executed and plabook actions (tasks) executed. |
|---|---|

<!-- page 402 -->

| **Playbooks** **Executed** | The total number of playbooks executed by playbook name in a donut chart. |
|---|---|
| **Total Executed** **Playbooks and** **Actions Trend** | The total number of playbooks executed and actions (tasks) executed in a line chart timeline. |

## Active connectors

*Incidents & Alerts > Automation > Active Connectors* displays connectors and the automated actions that they can perform in playbooks.

The following connectors are available:

- FortiOS

- Local (FortiAnalyzer)

- FortiGuard

- FortiManager

- FortiAuthenticator

- FortiCASB

- FortiClient EMS / FortiClient EMS Cloud

- FortiEDR

- FortiMail

- FortiMQ

- FortiSandbox

- FortiWeb

- FortiAnalyzer Cloud

- ServiceNow

- Slack

- MS Teams

- Generic webhook

- Active Directory

- VirusTotal

Connectors can be used for automation in playbooks, and they can also be used in incident settings and notification profiles.

Some connectors are available by default, such as the Local, FortiGuard, and VirusTotal connectors. These connectors are used in default playbooks. Other connectors are not visible in the dashboard unless they are created, such as the ServiceNow, Slack, and MS Teams connectors.

Additional connectors are also available from FortiGuard when FortiAnalyzer has a valid license for the Security Automation Service. For more information about this service, see SOC Automation on page 378.

The status of each connector is indicated by a colored icon:

- **Green**: The API connection is successful.

- **Orange**: The API connection is unknown.

<!-- page 403 -->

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

- FortiMQ Connector

- FortiCASB Connector

- FortiAuthenticator Connector

- FortiWeb Connector

- FortiSandbox Connector

- FortiAnalyzer Cloud Connector

- VirusTotal Connector

- Active Directory Connector

- vSphere Connector

For more information about the uses of ITSM connectors, see Configuring ITSM connectors on page 419.

### Local Connector

The local connector is the default connector for FortiAnalyzer and is available automatically. The local connector displays a set of predefined FortiAnalyzer actions to be used within playbooks.

Local connectors include the following actions:

| **Name** | **Description** |
|---|---|
| **Update Asset and Identity** | Update FortiAnalyzer's *Asset and Identity*. |
| **Get Alerts** | Get alerts. |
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

<!-- page 404 -->

### FortiOS Connector

The FortiOS connector is added after the first FortiGate has been authorized on an ADOM. Additional devices authorized to the ADOM are displayed as separate entries within the same connector. FortiOS connectors are available in FortiGate and Fabric ADOMs.

**Enabling FortiOS actions**

The actions available with FortiOS connectors are determined by automation rules configured on each FortiGate. Automation rules using the *Incoming Webhook* trigger must be created in FortiOS before they are shown as actions in FortiAnalyzer. FortiOS automation rules are configured on FortiOS in *Security Fabric* *> Automation*. For information on creating FortiOS automation rules, see the FortiOS administration guide.

**Rules for FortiOS actions:**

- Automation rules must use the *Incoming Webhook* trigger.

- Automation rules are configured on FortiGate devices individually.

- When multiple FortiOS connectors are configured, FortiAnalyzer decides which device to call based on the *devid* (serial number) identified in the task. FortiGate serial numbers can be manually entered or supplied by a preceding task.

- Automation rules must have unique names to be displayed in the task's *Action* dropdown menu. Rules sharing the same name will appear only once, as they are considered to be the same automation rule configured on multiple FortiGate devices.

<!-- page 405 -->

FortiOS automation rules are only displayed in *Incidents & Alerts > Automation > Active Connectors* when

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

FortiClient EMS connectors are configured as Security Fabric connectors. See Configuring security fabric connectors on page 414. Individual FortiClient EMS connector actions can be toggled on and off while editing the connector.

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
| **Get Process List** | Retrieve list of running process on endpoints OS. |
| **Get Vulnerabilities** | Retrieve list of endpoint vulnerabilities on endpoints OS. |
| **Name** | **Description** |
| **Tag Endpoints** | Tag endpoints. |
| **Untag Endpoints** | Untag endpoints. |

<!-- page 406 -->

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
| **Get Raw Data Items** | Retrieves the raw data items from Fortinet FortiEDR based on the event ID and other input parameters you have specified. |
| **Name** | **Description** |
| **Get Raw JSON Event Data** | Retrieve the raw data of specific events from Fortinet FortiEDR based on the event ID and other input parameters you have specified. |
| **Get System Summary** | Retrieves a summary of the environment from Fortinet FortiEDR. |
| **Isolate Collector** | Isolates a collector from the Fortinet FortiEDR network based on the list of device IDs or names, and other input parameters you have specified. |
| **Move Collectors** | Move collectors between organizations based on the collectors, target collectors group, and other input parameters that you have specified. |
| **Remediate Device** | Takes remedial actions on Fortinet FortiEDR such as killing a process, deleting a file and/or cleaning persistent data on which malware was detected based on the device type, device name/ID, and other input parameters you have specified. |
| **Unisolate Connector** | Unisolates a collector from the Fortinet FortiEDR network based on the device ID and other input parameters you have specified. |
| **Update Events** | Updates events in Fortinet FortiEDR that match the condition(s) you have specified. Note: If none of the input parameters that you specify match the events in Fortinet FortiEDR, then an empty result set is returned. |
| **Update Exception** | Updates a specific exception in Fortinet FortiEDR based on the event ID, exception ID, and other input parameters you have specified. |
| **Update IPSet** | Updates IP addresses in the specific IPSet in Fortinet FortiEDR using the set of IP addresses, the IPSet name, and other parameters you have specified. |

<!-- page 407 -->

### FortiMail Connector

FortiMail connectors are configured as Security Fabric connectors. See Configuring security fabric connectors on page 414.

FortiMail connectors include the following actions:

| **Name** | **Description** |
|---|---|
| **Add Sender to Blocklist** | Update system and domain level block list. |
| **Block Recipient Email** | Block recipient's email address within a session profile. |
| **Block Sender Email** | Block sender's email address with a session profile. |
| **Delete Session Profile** | Delete the session profile from FortiMail. |
| **Execute CLI Command** | Executes authorized `diagnose debug application` commands. Access is restricted to Super Administrators and supports `mailfilterd-related` debug configuration only. ForitMail 8.0.1+ required. |

> ForitMail 8.0.1+ required.

<!-- page 408 -->

| **Name** | **Description** |
|---|---|
| **Get Email Statistics** | Query a given email address. |
| **Get Recipient Block List** | Get the list of blocked recipients' email addresses from a session profile. |
| **Get Recipient Safe List** | Get the list of safelisted recipients' email addresses from a session profile. |
| **Get Sender Block List** | Get the list of blocked senders' email addresses from a session profile. |
| **Get Sender Reputation** | Query a given sender reputation info. |
| **Get Session Profile** | Get session profile. |
| **Unblock Recipient Email** | Unblock recipient's email address within a session profile. |
| **Unblock Sender Email** | Unblock sender's email address with a session profile. |

### FortiMQ Connector

The FortiMQ connector is available and disabled by default in all Fabric and FortiGate-type ADOMs. When enabled, this connector automatically establishes a connection to the FortiMQ cloud service; no additional configuration is required. The connector status reflects its health, indicating whether the API connection is successful.

You cannot create new FortiMQ connectors or delete the existing one in the ADOM.

The FortiMQ connector enables direct transmission of blocked indicators to FortiGate devices. This connector allows you to block indicators even without a FortiManager deployed in your environment.

When both FortiManager and FortiMQ connectors are available, blocking via FortiManager remains supported. However, priority is given to the FortiMQ connector. Indicators are sent via FortiManager only if the FortiMQ connector is disabled.

Unlike FortiManager, which operates at a global level, FortiMQ is ADOM-specific. Blocked indicators are applied only to FortiGate devices within the same FortiAnalyzer ADOM.

To use the *FortiMQ Connector* to block indicators, you must also complete the following in addition to enabling the connector:

- Enable logging from the FortiGate devices to FortiAnalyzer. For more information, see the FortiAnalyzer Administration Guide and the FortiGate/FortiOS Administration Guide.

- Verify that both FortiAnalyzer and FortiGate are registered under the same FortiCare account to allow proper communication and integration.

- Enable and configure Cloud-based Fabric Feed synchronization on FortiGate to consume and enforce the block indicators received. For more information, see the FortiGate / FortiOS 8.0 New Features Guide.

For more information about blocking indicators using this connector or the FortiManager connector, see Blocking indicators on page 372.

<!-- page 409 -->

### FortiCASB Connector

FortiCASB connectors are configured as Security Fabric connectors. See Configuring security fabric connectors on page 414.

Creating a FortiCASB connector will automatically create the *Get Cloud Service Data (FortiCasb Connector)* playbook, which must be enabled to use the predefined Default-Shadow-IT-Events alert handler. For more information, see Predefined basic alert handlers on page 257.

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

| **Name** | **Description** |
|---|---|
| **Delete Active Users** | Deletes active users from a specific policy from FortiWeb based on the policy ID and other input parameters you have specified. |
| **Delete Client Information** | Deletes information for a specific client from Client Management in FortiWeb based on the client ID you have specified. |
| **Get Active Users** | Retrieves a list of active users by user tracking or site publish type from FortiWeb based on the input parameters you have specified. |
| **Get All Physical Servers** | Retrieves the IP addresses in the server pool of all physical servers in the JSON format from FortiWeb. |
| **Get All Virtual Servers** | Retrieves all virtual servers, virtual IP, and interfaces in each virtual server sub-table in the JSON format from FortiWeb. |
| **Name** | **Description** |
| **Get Anomaly Policy** | Retrieves the domain information of a specific Anomaly Detection policy from FortiWeb based on the policy name you have specified. |
| **Get Blocked IPs** | Retrieves all the blocked IPs from the FortiWeb server. |
| **Get Blocked Users** | Retrieves all blocked users or specific blocked users from FortiWeb based on the input parameters you have specified. |
| **Get Client Info** | Get Client Info. |
| **Get Server Policy Status** | Retrieves the details including the status of a server policy from FortiWeb. |
| **Get Server Policy Traffic** | Retrieves traffic information for traffic on all the system server policies from FortiWeb, or traffic information for a specific system server policy based on the policy name you have specified from FortiWeb. |
| **Restore Client Threat Score** | Restores the threat score of a specific client to 0 in FortiWeb based on the client ID you have specified. |
| **Unblock IPs** | Release all IPs from the blocked IP list under a specific policy in FortiWeb or release one IP from the blocked IP list under a specific policy in FortiWeb based on the policy name and other input parameters you have specified. |
| **Unblock Users** | Releases users from the blocked user list in a server policy in FortiWeb based on the input parameters you have specified. |

<!-- page 410 -->

### FortiSandbox Connector

The FortiSandbox connector includes the following actions:

| **Name** | **Description** |
|---|---|
| **Get System Status** | Retrieves the status of the system from FortiSandbox. |
| **Get Scan Status** | Retrieves the scan stats for the last 7 days from FortiSandbox. |
| **Get Submission Job List** | Retrieves all job IDs associated with the submission ID you have specified from FortiSandbox. |
| **Get Job Verdict** | Retrieves job verdict detail for job ID you have specified from FortiSandbox. |
| **Get File Rating** | Retrieves file rating for the file type and filehash you have specified from FortiSandbox. |
| **Get URL Rating** | Get rating details for the URL you have specified from FortiSandbox. |
| **Get Job Behavior** | Retrieves job behavior details associated with the file type and filehash you have specified from FortiSandbox. |
| **Toggle FPN State** | Marks specified sample based on the Job ID you have specified as false negative or false positive in FortiSandbox. |
| **Get AV Rescan Result** | Retrieves AV-Rescan results for the time duration you have specified from FortiSandbox. |
| **Name** | **Description** |
| **Get File Verdict** | Retrieves the file verdict details for the file type and filehash you have specified from FortiSandbox. |
| **Get All Installed VM** | Retrieves the names and the clone numbers of all installed VMs on FortiSandbox. |
| **List Filehash or URL From** **Malware Package or URL** **Package** | Retrieves a list of file hashes or URLs based on the type you have specified from the Malware Package or URL Package in FortiSandbox. |

<!-- page 411 -->

### FortiAnalyzer Cloud Connector

The *FortiAnalyzer Cloud Connector* can be configured to securely forward logs to FortiAnalyzer Cloud, allowing you to use FortiAnalyzer Cloud for centralized logging for third-party applications.

You can only configure one *FortiAnalyzer Cloud Connector* per on-premise FortiAnalyzer. This connector can only be enabled in the root ADOM of the on-premise FortiAnalyzer.

The *FortiAnalyzer Cloud Connector* requires an access token from FortiAnalyzer Cloud. To create the access token, see the FortiAnalyzer Cloud Deployment Guide on the Fortinet Document Library.

The *FortiAnalyzer Cloud Connector* can query FortiAnalyzer Cloud with the access token. This token cannot be created or renewed when the FortiAnalyzer Cloud account does not have an add on storage license. FortiAnalyzer Cloud will disconnect from the on-premise FortiAnalyzer when the token is expired or invalid.

The *FortiAnalyzer Cloud Connector* includes the following actions:

| **Name** | **Description** |
|---|---|
| **Forward Logs** | Forward logs to FortiAnalyzer Cloud. Edit this action to set the forwarding frequency for the connector. |

Once configured and enabled, all non-FortiGate logs, such as FortiMail, FortiClient EMS, or third-party logs in the root ADOM will be forwarded to the FortiAnalyzer Cloud. FortiAnalyzer will not connect to FortiAnalyzer Cloud when the token is expired. You must update the access token for the connector once it is expired.

If the non-FortiGate devices have not yet been added in FortiAnalyzer Cloud, they will appear in the FortiAnalyzer Cloud *Device Manager* to be authorized. Once authorized, the logs can be viewed in the FortiAnalyzer Cloud *Log View*.

You can view the status of the connector from the *Dashboards > Status > FortiAnalyzer Cloud Status* widget. See FortiAnalyzer Cloud Status widget on page 86.

### VirusTotal Connector

The VirusTotal connector is used as part of the indicator enrichment feature through the *Indicator Enrichment* playbook. To enable this connector, you must double-click the connector and add the API key. For more information, see Indicator enrichment on page 371.

The VirusTotal connector includes the following actions:

<!-- page 412 -->

| **Name** | **Description** |
|---|---|
| **Query IP** | Retrieves a report from VirusTotal for the IP address submitted to determine if it is suspicious based on the IP address you have specified. |
| **Query Domain** | Retrieves a report from VirusTotal for the domain submitted to determine if it is suspicious based on the domain name you have specified. |
| **Query URL** | Retrieves a report from VirusTotal for the URL submitted to determine if it is suspicious based on the URL you have specified. |
| **VIRUSTOTAL Enrich** | Enrich the indicator. |

### Active Directory Connector

The Active Directory connector enables FortiAnalyzer to retrieve information about users, groups, and computers in an organization using Windows Active Directory (AD). This connector can help to enrich Asset and Identity information in FortiAnalyzer, providing additional personal, organizational, contact, and operating system details that are not available in raw logs. For more information about how the Active Directory connector can enrich the Asset and Identity information, see Enrich assets and identities with Active Directory on page 211.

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

<!-- page 413 -->

### vSphere Connector

The vSphere connector includes the following actions:

| **Name** | **Description** |
|---|---|
| **Ingest vSphere Server Event** **Logs** | Retrieves event logs from vSphere and ingests into FortiAnalyzer. |

When you save a vSphere connector, a new playbook will automatically be added in the backend named, *Ingest* *vSphere Server Event Logs*. This playbook is run as per the schedule defined in the *Data Ingestion* tab. To configure *Data Ingestion*, see Configuring security fabric connectors on page 414. This playbook is not visible in the GUI, however its logs are available for troubleshooting under *Playbook Monitor* .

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

<!-- page 414 -->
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

The following connectors cannot be created from the *Create New* action. However, they can be viewed and/or edited from the *Active Connectors* pane.

- Local Connector: The local connector is the default connector for FortiAnalyzer and is available automatically.

- FortiOS Connector: The FortiOS connector is added after the first FortiGate has been authorized on an ADOM. Additional devices authorized to the ADOM are displayed as separate entries within the same connector.

- FortiGuard Connector: The FortiGuard connector is automatically configured when a valid license has been applied to FortiAnalyzer.

- FMG Connector: You can edit and enable this connector to establish a fabric connection to FortiManager. See Adding FortiAnalyzer devices using a fabric connection in the FortiManager Administration Guide.

The FortiMQ Connector only needs to be enabled; no additional configuration is required within FortiAnalyzer. For more information about this connector, see Connector actions on page 403.

Further connectors may be available from FortiGuard with a license for the FortiAnalyzer Security Automation Service. See SOC Automation on page 378

Once configured, Security Fabric connectors enrich incident response related actions available in playbooks.

**To create a Security Fabric connector:**

**1.** Go to *Incidents & Alerts > Automation > Active Connectors*, and click *Create New*. Alternatively, if a card for the connector that you want to create, you can *Edit* to configure and enable the connector. The *Create New Fabric Connector* pane displays. **2.** Under *Security Fabric*, select one of the available connector types.

<!-- page 415 -->

**3.** In the *Configuration* tab, configure the following options for: FortiClient EMS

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
| **Option** | **Description** |
| **Description** | (Optional) Type a description for the Security Fabric connector. |
| **IP/FQDN** | Type the IP address or FQDN for the Security Fabric device. Use the FortiCASB FQDN for your chosen server location. The server location is selected when creating your FortiCASB account. Use `forticasb.com` for global servers or `eu.forticasb.com` for EU based servers. |
| **Account ID** | Enter the credentials token used for authentication. To create a FortiCASB credentials token, log in to FortiCASB with your account, go to *Home > Manage Company > API Setting*, and click *Generate New*. For more information, see *FortiCASB* on the Fortinet Docs Library. |

<!-- page 416 -->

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
| **Option** | **Description** |
| **Password** | Type the password for the Security Fabric device. |
| **FortiSandBox Version** | Enter the version of the FortiSandbox device. |
| **FortiSandBox Instance Type** | Select the FortiSandbox instance type: On Premise or Cloud. |

<!-- page 417 -->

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
| **User Name** | Type the FortiEDR user name. |
| **Password** | Type the password for the FortiEDR user. |
| **Verify SSL** | Enable to verify SSL. |
| **Status** | Toggle the status of the connector. |
| **Organization** | Specify the organization name using which you will access the Fortinet FortiEDR server. The organization must be specified in a multi-tenancy environment. |

FortiAnalyzer Cloud

The *FortiAnalyzer Cloud Connector* must be added in the root ADOM. See Connector actions on page 403.

| **Option** | **Description** |
|---|---|
| **Name** | Type a name for the FortiAnalyzer Cloud Connector. |
| **Description** | (Optional) Type a description for the FortiAnalyzer Cloud Connector. |
| **Access Token** | Type the *Access Token* created in FortiAnalyzer Cloud. |
| **Option** | **Description** |
| **Token Expiry Date** | Populated based on the *Access Token*. Displays the expiry date for the access token. |
| **FortiAnalyzer Cloud SN** | Populated based on the *Access Token*. Displays the FortiAnalyzer Cloud serial number. |
| **Region** | Populated based on the *Access Token*. Displays the region for the FortiAnalyzer Cloud. |
| **Token Type** | Populated based on the *Access Token*. Displays the token type. |

<!-- page 418 -->

**4.** In the *Action* tab, view the actions available with the Security Fabric connector. For the *FortiAnalyzer Cloud Connector*, edit the *Forward Logs* action and set the following:

- *Status*: Toggle to enabled (default) or disabled.

- *Sending Frequency*: Select *Real-time*, *Every 1 Minute*, or *Every Five Minutes* (default). **5.** If available, in the *Data Ingestion* tab, enable or disable the *Status* according to your needs. This feature allows you to define schedules for when to pull the logs from the external resource. This feature is only available for applicable connectors and it is disabled by default. If enabled, configure the following:

| **Option** | **Description** |
|---|---|
| **Schedule Selection** | Select *Single Schedule* or *Custom Schedule*. • *Single Schedule*: configure the data ingestion schedule for all available enabled actions. • *Custom Schedule*: select each enabled action and click *Edit* to configure its data ingestion schedule. |
| **The start time of the** **schedule** | Select the date and time to begin the data ingestion schedule. |
| **The end time of the** **schedule** | Select the date and time to end the data ingestion schedule. |
| **The interval unit of the** **schedule** | Select the unit to set the interval for the schedule: • *N-MINUTES* • *N-HOURS* • *N-DAYS* • *CRON* |
| **The interval value of the** **schedule** | Set the integer. This is the interval for data ingestion according to *The* *interval unit of the schedule*. For example: • *The interval unit of the schedule* = N-HOURS • *The interval value of the schedule* = 5 Data ingestion is scheduled for every 5 hours. |
| **Actions** | Enable the *Actions* that should perform data ingestion at the set schedule. |
| **Option** | **Description** |
|  | Data ingestion schedules can only be configured for some actions; these actions are indicated in the *Actions* tab for the connector. |

<!-- page 419 -->

**6.** To save the connector, click *OK*. After the connector is saved, it is visible in *Incidents & Alerts > Automation > Active Connectors* with a toggle to enable or disable the connector. **7.** Toggle the status of the connector to disabled or enabled according to your needs.

After the Security Fabric connector is created, playbooks configured in *Incidents & Alerts > Automation >* *Playbook* can use the connector to execute automated actions. For a list of connector actions available in playbooks, see Connector actions on page 403.

Default playbooks are automatically created when configuring some Security Fabric connectors. For more information on playbooks, see Playbooks on page 423.

**To edit a Security Fabric connector:**

**1.** Go to *Incidents & Alerts > Automation > Active Connectors*. **2.** Select a Security Fabric connector, and click *Edit*. The *Edit Connectors* pane displays. **3.** Edit the settings, and click *OK*.

### Configuring ITSM connectors

From *Incidents & Alerts > Automation > Active Connectors*, you can create ITSM connectors for ServiceNow, Slack, MS Teams, and generic webook connections.

**To create an ITSM connector:**

**1.** Go to *Incidents & Alerts > Automation > Active Connectors*, and click *Create New*. **2.** Under *ITSM*, select one of the available connector types.

<!-- page 420 -->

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
| **Custom HTTP Header** | Enable to use custom HTTP headers. This option is only available for Generic connectors. These headers store information in the form of key-value pairs. They can be used for communcation control, content description, authentication, session management, caching, and more. If enabled, add any number of *HTTP Headers* by clicking the plus sign (+). Enter the key-value pairs. When *Custom HTTP Header* is enabled, *HTTP Authentication* is no longer available for the connector. This is because you can use the custom HTTP headers for HTTP authentication instead. |

> When *Custom HTTP Header* is enabled, *HTTP Authentication* is no longer available for the connector. This is because you can use the custom HTTP headers for HTTP authentication instead.

| **Teams Webhook URL** | Type the incoming webhook URL created in MS Teams. This option is only available for the MS Teams Connector. |
|---|---|
| **HTTP Body** | Type the HTTP body of the message that should be sent by the connector. This option is only available for Generic and MS Teams connectors. |
| **Property** | **Description** |
|  | For example, `{ \"text\": \"<message to send>\" }`. You also use `${}` for macros in the message. For a list of supported macros, see Supported macros for the MS Teams Connector. |
| **HTTP Authentication** | Enable or disable HTTP authentication. This option is not available for the *MS Teams Connector*. If enabled, select *Basic* or *OAuth2* authentication type. Using ServiceNow with *Basic* authenictation as an example, enter the username and password from the *Connection to ServiceNow API* section in *ServiceNow > FortiAnalyzer System Properties*. Using a Generic webhook connector with *OAuth2* authentication as an example, enter the URL of the token service as well as the client ID and client secret for authentication. |
| **Status** | Enable or disable the fabric connector. |

<!-- page 421 -->

**To use a generic connector:**

Generic webhook connectors can be used to send notifications about incidents and alerts. After it is created, the connector can be added in the incident settings or in notification profiles for alert handlers.

- Configuring incident settings on page 232

- Creating notification profiles on page 344

- Playbooks on page 423

**To use a ServiceNow connector:**

ServiceNow connectors can be used to post incident change notices. After it is created, the ServiceNow connector can be added in the incident settings or as part of a playbook.

- Configuring incident settings on page 232

- Playbooks on page 423

**To use a Slack connector:**

Slack connectors can be used to send messages in Slack about incidents and alerts. After it is created, the Slack connector can be added in the incident settings or notification profiles for alert handlers.

- Configuring incident settings on page 232

- Creating notification profiles on page 344

**To use an MS Teams connector:**

MS Teams connectors can be used to send messages in MS Teams about incidents and alerts. After it is created, the MS Teams connector can be added in the incident settings, notification profiles for alert handlers, or as part of a playbook.

- Configuring incident settings on page 232

- Creating notification profiles on page 344

<!-- page 422 -->

- Playbooks on page 423

**To edit an ITSM connector:**

**1.** Go to *Incidents & Alerts > Automation > Active Connectors*. **2.** Select an ITSM connector, and click *Edit*. The *Edit Connectors* pane displays. **3.** Edit the settings, and click *OK*.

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
| Event | indicator | ${event.indicator} | indicator |
| Event | severity | ${event.severity} | severity |
| **Category** | **Variable** | **Macro** | **Description** |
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

<!-- page 423 -->

## Playbooks

Playbooks include a starter event (trigger) and one or more steps (tasks) configured with automated actions. A task is run as soon as the playbook is triggered and all connected tasks preceding it are complete.

To manage playbooks, administrators must be assigned an administrator profile with *Read-Write* permissions for *Incidents & Alerts*. See Administrator profiles on page 626.

To manage playbooks, go to *Incidents & Alerts > Automation > Playbook.* The following options are available:

| **Option** | **Description** |
|---|---|
| **Create New** | Create a new playbook. Playbooks can be created from scratch or by using playbook templates. |
| **Run** | Run selected playbooks that are configured with the *ON_DEMAND* trigger. |
| **Option** | **Description** |
|  | When you run a playbook, you will be asked to configure the parameters in the *Manually Run Playbook* dialog. Once run, the *Playbook Tasks* dialog displays the live progress of the job, including the following information: • Job details, including Job ID, Playbook name, Trigger, Start Time, End Time, and Status. • Timeline for each task in the playbook. • Raw logs for each task in the playbook; select the task in the timeline to display the related raw log. You can run playbooks directly from an incident, when appropriate. See Analyzing an incident on page 228. |

> You can run playbooks directly from an incident, when appropriate. See Analyzing an incident on page 228.

| **Edit** | Edit the selected playbook. |
|---|---|
| **Clone** | Clone the selected playbook. |
| **Delete** | Delete the selected playbook. |
| **Enable** | Enable the selected playbook. |
| **Disable** | Disable the selected playbook. |
| **Import** | Import a playbook. For more information, see Importing and exporting playbooks on page 434. |
| **Export** | Export the selected playbook. For more information, see Importing and exporting playbooks on page 434. |
| **Column Settings** | Choose which columns are displayed in the playbook table. |
| **Search** | Perform a text search for the playbook name, description, created time, and modified time. |

<!-- page 424 -->

### Creating a playbook

When creating or editing a playbook, you can click and drag to pan the view of the playbook editor (also known as the canvas). View controls are also available in the top right of the pane to zoom in, zoom out, and fit view.

You can execute dry run workflows with various input data for testing during playbook creation. Mock data is automatically cleared when saving or leaving the editor.

Trigger parameters are unique to the selected trigger, and tasks are unique to the selected connector type and action. The steps below provide only a high-level overview to creating a playbook.

**To create a playbook:**

**1.** Go to *Incidents & Alerts > Automation > Playbook*, and click *Create New*. Select a playbook template or choose *New Playbook created from scratch*. The playbook editor opens. In this example, we have selected *New Playbook created from scratch*.

<!-- page 425 -->

When a playbook template is selected, the playbook designer is automatically populated with a trigger and one or more tasks. You can configure trigger filter conditions and add or remove tasks to customize the playbook. See Playbook templates on page 429.

**2.** Select a playbook trigger from the *Triggers* menu and configure the trigger's filter conditions.

Once the trigger is selected, you must complete its configuration. For example, you must set the schedule for an On Schedule trigger. For more information, see Playbook triggers and tasks on page 430. Once the trigger is configured, it is displayed in the playbook editor with highlighted connector points. **3.** In the *Name* and *Description* fields, enter a name and description for the playbook. The playbook is *Enabled* by default; however, it can be *Disabled* if it should not be triggered. For example, it can be disabled when you are saving progress for an incomplete playbook that should not yet be run. **4.** Drag-and-drop a connector point from the trigger to add a new playbook step (task). A list of connector types displays for selection. **5.** Select a connector type for the task. Configured and active connectors are displayed with colored icons while inactive connectors are grayed out. You can select inactive connectors and proceed to configure the playbook.

<!-- page 426 -->

For more information about connectors, see Active connectors on page 402. **6.** Select an action for the connector. Actions that support dry run testing display with a *Play* icon. In this example, the admin has selected a connector that is inactive. The caution tip includes a link to open the *Active Connectors* pane in a new tab to review and configure the connector. The connector must be active to perform the selected action, though it will not prevent playbook creation if the connector is inactive.

For more information about the actions that can be performed by the connectors, review the connector's *Action* tab in *Incidents & Alerts > Automation > Active Connectors*.

**7.** Configure the playbook task parameters according to the selected connector and action.

<!-- page 427 -->

This task configuration dialog is a split view of the following:

| **Pane** | **Description** |
|---|---|
| **Input** | Displays the JSON for the input variables available from the trigger or previous step(s). Use the dropdown to select any of the previous steps, including the trigger. When available, the fields that appear in this pane can be used as the input variables for the task. You can view the variables in the text, tree, or table mode. Right-click in the JSON editor to copy field paths; these paths can then be pasted into the into text-mode row inputs. The row inputs support the `{{trigger.<field>}}` syntax, making it compatible with old playbooks from FortiAnalyzer 7.6 and earlier. When multiple upstream tasks are connected to this task, the input data is combined by default. |
| **Parameters** | Configure the parameters for the task. The parameters vary according to the selected connector and action. In addition to the parameter configuration, you can also perform the following: • *Execute Task*: perform a dry run workflow for testing. When executing a task, the system identifies the farthest related modified task and re-executes from that point. If no related task has been modified, cached results are reused. • *Control*: Add task control conditions for the task. • *Loop*: Add a loop for this task. |
| **Pane** | **Description** |
| **Output** | Displays the output variables that result from the task. These are a preview according to the dry run testing. Output variables can be used as inputs for subsequent tasks in the playbook. For example, the report generated in one task can be attached to an incident in the following step. |

<!-- page 428 -->

For more information about configuring tasks, see Configuring playbook tasks on page 431. **8.** Drag-and-drop connectors from the configured task(s) to create further tasks in the playbook. A task automatically begins once *all* preceding tasks connected to it have been completed. A playbook ends when there are no additional tasks to run. You can manage the playbook by mousing over existing triggers and tasks to click one of the following options:

- *Play icon*: Execute a dry run workflow. For triggers, you can click *Execute workflow* to execute a dry run workflow for the complete playbook. When an error occurs in a task, other tasks will not be affected and will continue executing. Information about all failed tasks will be retained. The task nodes display an error when failures occur; mouse over the node to display the error message.

- *Power icon*: Deactivate the task node. Deactivated nodes are skipped during workflow execution.

- *Edit icon*: Edit the trigger or task.

- *Trash icon*: Delete the task. You can mouse over connectors to click one of the following options:

<!-- page 429 -->

- *Plus icon*: Insert a new task.

- *Trash icon*: Delete the connector. **9.** Once the playbook is complete, click *OK* in the playbook editor.

### Enabling and disabling playbooks

Once created, playbooks can be enabled or disabled through the playbook editor. Enabled playbooks will run as soon as their trigger conditions are met. Playbooks configured with the *On_Demand* trigger start when manually initiated by the administrator in *Incidents & Alerts > Automation > Playbook* or an Incident's *Analysis* page.

**To enable or disable a playbook:**

**1.** Go to *Incidents & Alerts > Automation > Playbook*. **2.** Edit a previously configured playbook. **3.** In the playbook designer, toggle *Enabled*, as needed. **4.** Click *Save Playbook*. Alternatively, you can select the playbook and click *Enable* or *Disable* in the toolbar.

## Playbook templates

When a playbook template is selected, the playbook designer is automatically populated with a trigger and one or more tasks. You can configure, add, or remove tasks to customize the playbook.

When creating a new playbook, the following predefined templates are available:

| **Connector** | **Name** | **Description** |
|---|---|---|
| **FAZ** **Localhost** | **Compromised Host** **Incident** | Playbook to create an incident on FortiAnalyzer compromised hosts detected by the IoC feature. |

| **Critical Intrusion** **Incident** | Playbook to create an incident on FortiAnalyzer for critical intrusions detected by IPS. |
|---|---|
| **Attach Endpoint** **Vulnerability List to** **Incident** | Playbook to collect the list of endpoint vulnerabilities from logs and attach it to an incident. |

| **FortiOS** | **Quarantine Endpoint by** **FortiOS** | Playbook to quarantine an endpoint by FOS connector providing the MAC address or FortiClient UID. |
|---|---|---|

<!-- page 430 -->

| **Connector** | **Name** | **Description** |
|---|---|---|
| **FortiClient** **EMS** | **Update Asset and** **Identity Database** | Playbook to automatically update FortiAnalyzer Asset and Identity database with endpoint and user information from EMS. |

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

| **Trigger** | **Description** |
|---|---|
| **EVENT_TRIGGER** | The playbook is run when an event is created that matches the configured filters. You can configure filters that require *All of the following conditions* to be met or *Any of the following conditions* to be met. When no filters are set, all events will trigger the playbook. |
| **INCIDENT_TRIGGER** | The playbook is run when an incident is created that matches the configured filters. You can configure filters that require *All of the following conditions* to be met or *Any of the following conditions* to be met. When no filters are set, all incidents will trigger the playbook. |
| **ON_SCHEDULE** | The playbook is run during the configured schedule. |
| **Trigger** | **Description** |
|  | You can define the start time, end time, interval type, and interval frequency for the schedule. |
| **ON_DEMAND** | The playbook is run when manually started by an administrator. You can run playbooks configured with the *ON_DEMAND* trigger from *Incidents & Alerts > Automation > Playbook* or within an incident's *Incident* *Analysis* page. |

<!-- page 431 -->

### Tasks

Tasks include automated actions that take place on FortiAnalyzer or devices with configured connectors. See Connector actions on page 403.

Tasks can be linked together in sequences. A task's automated action will only begin once the playbook is triggered and all preceding connected tasks are complete.

Tasks can be configured with default input values or take inputs from the trigger or preceding tasks. For more information about linking and configuring tasks in a playbook, see Playbooks on page 423.

FortiOS actions are configured using automation rules created on FortiGate. For more information on enabling FortiOS actions in tasks, see Connector actions on page 403.

## Configuring playbook tasks

When configuring playbooks, the task configuration dialog is a split view of input, parameters, and output. The *Input* and *Output* views can be used when testing the playbook with dry run workflows. The *Parameters* view is used to configure the task, including any task control conditions and loops.

### Using variables to configure parameters

Variables can be used when configuring playbook task parameters. There are two types of playbook variables that can be used: output variables and trigger (incident and alert) variables.

**Trigger (incident and alert) variables**

Trigger variables allow you to use information from the trigger (starter) of a playbook when it has been configured with an incident or alert trigger.

For example, the *Run Report* action can include a filter for the endpoint IP address from the alert that triggered the playbook.

Trigger variables use the following format:

**Format**: `${trigger.<variable>}`

**Example**: `${trigger.epip}`

<!-- page 432 -->

These trigger variables can be used when configuring parameters in text mode.

**Output variables**

Output variables allow you to use the output from a proceeding task as an input to the current task. For example, the report generated in one task can be attached to an incident in a second task. For a list of output types, see *Incidents & Alerts > Automation > Connectors*. A task ID is created automatically for each task added to the playbook.

Output variables use the following format:

**Format**: `${<task_id>.<output>}`

**Example**: `${id_2c7_84b_2c5_f47.vulnerabilities}`

These output variables can be used when configuring the parameters in text mode.

**Obtaining task IDs**

Task IDs are not displayed within a task. To view a task ID, the following workaround can be used. **1.** Create a new task in the playbook using the Local Connector action *Attach Data to Incident*. **2.** In the *Attachment* dropdown, select a preceding task to view its task ID. You can switch to text mode to copy the value after selection.

<!-- page 433 -->

### Adding Loops and Control conditions

In the *Parameters* view, you can click *Control* or *Loop* to add the respective conditions. The related configuration options are added within the *Parameters* view.

- *Control*: Configure a condition for the task to be enabled. If the condition is met, the playbook step is executed. If the condition is not met, the playbook step is skipped.

- *Loop*: There are two types of loops that can be configured:

- *Do Until*: Ensures that a step is executed at least once and continues running until a specified condition is met or the number of retries is reached.

- *ForEach*: Iterate through an array of objects. The input for the for each loop is an array of objects, and the loop will run for each object in the array.

Loops and control conditions are configured using Jinja templates. You should have some knowledge of Jinja in order to configure these features effectively. For more information, see the Jinja Documentation.

**Usage examples for Jinja templates in loops and control conditions:**

When adding Loop, you can refer to following pattern for related fields:

```
// Enable loop when both conditions are met
{{ (task_name.result | length > 10) and (task_name_2.result | length > 10) }}
// Enable loop when either condition is met
{{ (task_name.result | length > 10) or (task_name_2.result | length > 10) }}
// Set the list of items to loop over
{{ task_name.result }}
// Break the loop when the field value matches the "target_value"
{{ item.field == target_value }}
// Condition applied to each item in the loop
{{ item.field != target_value }}
```

Example of checking whether a task result matches a condition:

```
{%- set ns = namespace(matched=false) -%}{%- set ns.matched = task_name.result | length >= 10 -%}
{{ ns.matched }}
// Or use shorter jinja template
{{ task_name.result | length >= 10 }}
```

In Switch Operator. To check whether any item in a task result matches a specific condition, you can use the following pattern:

```
{%- set ns = namespace(matched=false) -%}
{%- for item in task_name.result -%}
  {%- if item.any_field == "target_value" -%}
    {%- set ns.matched = true -%}
  {%- endif -%}
{%- endfor -%}
{{- ns.matched -}}
```

<!-- page 434 -->
Jinja templates support boolean values directly. You can use "true" or "false" without quotes when setting or returning logical results:

```
true
```

### Using the Input and Output views for dry run testing

The *Input* and *Output* views display the JSON for the inputs and outputs of the task. These are displayed in a `"Key" : "Value"` pair format.

From the dropdown at the top of the input view, select the task to review the available inputs. The JSON editor displays the relevant input that can be used in the parameters.

These views can be used for dry run testing. The following are tips for using the *Input* view:

- The JSON editor supports mock input data. It also allows you to modify the output data of different tasks.

- Combined results from previous tasks are read-only. To modify data, select an previous task from the dropdown and edit its output separately.

- After modification, you can reference the mock data in Jinja inputs.

- If you provide mock data, it will override the original task output and be used in your Jinja inputs. For example, `{{ task_name.result }}` will reference the mock data.

Re-executing all prior tasks clears all mocked data. Saving or closing the current task panel also clears all mock data.

When you click *Execute Task* in the *Parameters* view (or execute the complete playbook workflow), the input data will be used to run the task and the output data will display in the *Output* view.

## Importing and exporting playbooks

You can import or export playbooks, including the connectors required to support the playbook, by using the right-click context menu in the playbook dashboard.

**To import a playbook:**

**1.** Go to *Incidents & Alerts > Automation > Playbook*. **2.** Right-click in the playbook dashboard, and click *Import*. The *Import Playbook* dialog appears. **3.** Click *Browse* and select the playbook file to be imported.

<!-- page 435 -->

When the playbook file includes connectors, a toggle allowing you to include or exclude the connectors during the import process is displayed.

**4.** Click *OK*. A message is displayed confirming that the playbook was imported successfully.

**To export a playbook:**

**1.** Go to *Incidents & Alerts > Automation > Playbook*. **2.** Highlight the playbook(s) that you want to export, then right-click in the dashboard and click *Export*.

<!-- page 436 -->

The *Export Playbook* dialog opens.

**3.** Configure the settings for exporting the selected playbook: **a.** *Do you want to include Connector*: When enabled, connectors required to run this playbook will be included in the exported file. **b.** *Select Export Data Type*: Select the export file type as either plain text JSON or zipped/base 64 encoded JSON. **4.** Click *OK*.

When an imported playbook has the same name as an existing playbook, FortiAnalyzer will automatically create a new name which includes the import timestamp to avoid a conflict.

## Playbook Monitor

You can view the status of playbook jobs in *Incidents & Alerts > Automation > Playbook Monitor*.

You can perform the following actions on the *Playbook Monitor* table:

- Click *Refresh* to refresh the table view.

- Select the checkbox for playbook jobs and click *Delete* to remove them from the table view.

- Use the *Search* field to find specific playbook jobs.

The *Playbook Monitor* table includes the following columns:

| **Column** | **Description** |
|---|---|
| **Job ID** | The unique ID of the playbook job. The ID includes the date and time that the job began as well as a unique number. |
| **Column** | **Description** |
| **Playbook** | The name of the playbook as configured in *Incidents & Alerts > Automation* *> Playbook* . |
| **User** | Displays the name of the administrator who started the playbook job when configured with the *On Demand* trigger. |
| **Start Time** | The date and time that the job began. |
| **End Time** | The date and time that the job ended. |
| **Status** | The current status of the job. Statuses include: • **Running**: The job is currently running. • **Success**: The job has finished with all tasks completed successfully. • **Failed**: The job has finished with one or more tasks failing to complete successfully. |
| **Details** | Clicking the *Details* icon shows the status of each task run by the playbook. After double-clicking a record in the table or clicking the *Details* icon for a playbook job, the *Playbook Tasks* dialog displays. This dialog includes the live or historical progress of the job, including the following information: • Job details, including Job ID, Playbook name, Trigger, Start Time, End Time, and Status. • Timeline for each task in the playbook. • Raw logs for each task in the playbook; select the task in the timeline to display the related raw log. |

<!-- page 437 -->

Task statuses include:

| **Task status** | **Description** |
|---|---|
| **Scheduled** | Scheduled to run. |
| **Success** | Completed successfully. |
| **Failed** | Failed to complete. |
| **Upstream_failed** | Failed because the task could not connect with an upstream device. |

Playbook jobs that include one or more failed tasks are labeled as *Failed* in *Playbook Monitor*, however, individual actions may have been completed successfully.
