---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Fortinet Security Fabric"
title: "Automation stitches"
pages: [5075, 5192]
---

# Automation stitches

<!-- page 5075 -->

Automation stitches automate the activities between the different components in the Security Fabric, which decreases the response times to security events. Events from any source in the Security Fabric can be monitored, and action responses can be set up to any destination.

Within a Security Fabric, the automation settings can be synchronized from the root device to downstream devices, or they can be applied only to an individual FortiGate in the Security Fabric. Automation stitches can only be created on the root FortiGate in a Security Fabric. The root device pushes its active automation stitch settings down using the autod daemon, where downstream devices receive the settings and store them in RAM only. The settings do not persist through a reboot.

<!-- page 5076 -->

Automation stitches can also be used on FortiGates that are not part of a Security Fabric.

**To configure automation setting synchronization in a Security Fabric:**

```
config automation setting
    set fabric-sync {enable | disable}
end
```

An automation stitch consists of two parts: the trigger and the actions. The trigger is the condition or event on the FortiGate that activates the action, for example, a specific log, or a failed log in attempt. The action is what the FortiGate does in response to the trigger.

Automation stitches that use cloud-based actions (AWS Lambda, Azure Function, Google Cloud Function, and AliCloud Function) have the option to delay an action after the previous action is completed.

Diagnose commands are available in the CLI to test, log, and display the stitch history and settings.

## Creating automation stitches

To create an automation stitch, a trigger event and a response action or actions are selected. Automation stitches can be tested after they are created.

In the GUI, go to *Security Fabric > Automation* and click *Create New*. Automation stitches, actions, and triggers are configured in separate dialogs.

The stitch *Action execution* can be set to either *Sequential* or *Parallel*. In sequential execution, actions will execute one after another with a delay (if specified). If one action fails, then the action chain stops. This is the default setting. In parallel execution, all actions will execute immediately when the stitch is triggered.

When creating a stitch, clicking *Add Trigger* and *Add Action* displays a list of available triggers and actions, and the option to create a new one.

<!-- page 5077 -->

Once the stitch is configured, a process diagram of the trigger, actions, and delays is displayed. A delay can be added before an action if *Sequential* action execution is used. Executing the next action can be delayed by up to 3600 seconds (one hour).

Triggers and actions can be configured separately, and then added to an automation stitch.

The maximum number of automation stitches that are allowed to run concurrently can be configured in the CLI (32 - 256, default = 128).

**To configure the maximum number of concurrent automation stitches:**

```
config automation setting
    set max-concurrent-stitches <integer>
end
```

Starting in FortiOS 7.6.4, administrators can use the CLI to control memory pool usage by the automation daemon. The reserved memory scales with the number of concurrent automation stitches to reduce the overall memory overhead across all FortiGate models.

```
config automation setting
    set secure-mode {enable | disable}
end
```

<!-- page 5078 -->
### Tabs on the Automation page

On the *Security Fabric > Automation* page, there are tabs for *Stitch*, *Trigger*, and *Action*. The *Stitch* tab is the default view that lists the trigger and actions used in each stitch. Individual triggers and actions can be created or edited in the corresponding tabs.

Click *Trigger* to view the list of triggers.

<!-- page 5079 -->

Click *Action* to view the list of actions.

<!-- page 5080 -->

### Sample configuration

The following example shows how to configure an automation stitch with an Any Security Rating Notification trigger with AWS Lambda and Email actions. There is a 60-second delay before the Email action.

**To configure the automation stitch in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name and description. **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Select *Any Security Rating Notification*. **c.** Click *Apply*. **4.** Configure the AWS Lambda function action: **a.** Click *Add Action*. **b.** Click *Create* and select *AWS Lambda*. **c.** Enter the following:

| **Name** | *aws_no_delay* |
|---|---|
| **URL** | Enter the request API URI |
| **API key** | Enter the API key |
| **HTTP header** | *header2 : header2_value* |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Configure the Email notification action: **a.** Click *Add Action*. **b.** Click *Create* and select *Email*.

<!-- page 5081 -->

**c.** Enter the following:

| **Name** | *email_action* |
|---|---|
| **To** | Enter an email address |
| **Subject** | *email action for test* |
| **Replacement message** | Enable |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **6.** Click the *Add delay* located between both actions. Enter *60* and click *OK*. **7.** Click *OK*.

**To configure the automation stitch in the CLI:**

**1.** Configure the trigger:

```
config system automation-trigger
    edit "Any Security Rating Notification"
        set event-type security-rating-summary
        set report-type any
    next
end
```

**2.** Configure the actions:

```
config system automation-action
    edit "aws_no_delay"
        set action-type aws-lambda
        set aws-api-key xxxxxxxxxxxx
        set uri "xxxxxxxxxx.execute-api.us-east-1.amazonaws.com/xxxxxxxxxx"
        config http-headers
            edit 1
                set key "header2"
                set value "header2_value"
            next
        end
    next
    edit "email_action"
        set action-type email
        set email-to "test@fortinet.com"
        set email-subject "email action for test"
        set replacement-message enable
    next
end
```

<!-- page 5082 -->
**3.** Configure the stitch:

```
config system automation-stitch
    edit "aws_no_delay"
        set description "aws action test"
        set trigger "Any Security Rating Notification"
        config actions
            edit 1
                set action "aws_no_delay"
                set required enable
            next
            edit 2
                set action "email_action"
                set delay 60
                set required enable
            next
        end
    next
end
```

### Testing automation stitches

In the GUI, go to *Security Fabric > Automation*, right-click on the automation stitch and select *Test Automation* *Stitch*.

In the CLI, enter `diagnose automation test <automation-stitch name>`.

### Default automation stitches

The following default automation stitches are included in FortiOS:

| **Category** | **Name** |
|---|---|
| Compromised Host | • Compromised Host Quarantine |
| FortiOS Event Log | • Firmware Upgrade Cancelled • Firmware Upgrade Failure • Firmware Upgrade Scheduled |
| **Category** | **Name** |
|  | • Firmware Upgrade Success • FortiAnalyzer Connection Down • Network Down • Super Admin Creation Notification |
| HA Failover | • HA Failover |
| Incoming Webhook | • Incoming Webhook Quarantine |
| License Expiry | • License Expired Notification |
| Reboot | • Reboot |
| Security Rating Summary | • Security Rating Notification |

<!-- page 5083 -->

To view and edit the automation stitches in the GUI, go to *Security Fabric > Automation*.

### CLI configurations

**Compromised Host Quarantine**

```
config system automation-action
    edit "Access Layer Quarantine"
        set description "Quarantine the MAC address on access layer devices (FortiSwitch and
FortiAP)."
        set action-type quarantine
    next
    edit "FortiClient Quarantine"
        set description "Use FortiClient EMS to quarantine the endpoint device."
        set action-type quarantine-forticlient
    next
end
config system automation-trigger
    edit "Compromised Host"
        set description "An incident of compromise has been detected on a host endpoint."
    next
end
config system automation-stitch
    edit "Compromised Host Quarantine"
        set description "Quarantine a compromised host on FortiAPs, FortiSwitches, and FortiClient
EMS."
        set status disable
        set trigger "Compromised Host"
        config actions
            edit 1
                set action "Access Layer Quarantine"
            next
            edit 2
                set action "FortiClient Quarantine"
            next
        end
    next
end
```

<!-- page 5084 -->
**Firmware Upgrade Cancelled**

```
config system automation-action
    edit "Auto Upgrade Cancelled Email Notification"
        set description "Send auto upgrade cancelled email notification to the FortiCare email
address registered on this device."
        set action-type email
        set forticare-email enable
        set email-subject "Firmware Update Cancelled Notification : %%log.devname%%"
        set message "<br>An automated firmware update has been cancelled on FortiGate.</p>"
    next
end
config system automation-trigger
    edit "Auto Firmware Upgrade Cancelled"
        set description "Automatic firmware upgrade cancelled."
        set event-type event-log
        set logid 32325
    next
end
config system automation-stitch
    edit "Firmware Upgrade Cancelled"
        set description "Automatic firmware upgrade cancelled notification."
        set trigger "Auto Firmware Upgrade Cancelled"
        config actions
            edit 1
                set action "Auto Upgrade Cancelled Email Notification"
            next
        end
    next
end
```

<!-- page 5085 -->
**Firmware Upgrade Failure**

```
config system automation-action
    edit "Email Notification"
        set description "Send a custom email to the specified recipient(s)."
        set action-type email
        set forticare-email enable
        set email-subject "%%log.logdesc%%"
    next
end
config system automation-trigger
    edit "Auto Firmware Upgrade Failure"
        set description "Automatic firmware upgrade failure."
        set event-type event-log
        set logid 22095 22097
    next
end
config system automation-stitch
    edit "Firmware Upgrade Failure"
        set description "Automatic firmware upgrade failure notification."
        set status disable
        set trigger "Auto Firmware Upgrade Failure"
        config actions
            edit 1
                set action "Email Notification"
            next
        end
    next
end
```

**Firmware Upgrade Scheduled**

```
config system automation-action
    edit "Auto Upgrade Scheduled Email Notification"
        set description "Send scheduled auto upgrade email notification to the FortiCare email
address registered on this device."
        set action-type email
        set forticare-email enable
        set email-subject "Firmware Update Scheduled Notification : %%log.devname%%"
        set message "<p>An automated firmware update has been scheduled on
FortiGate.<br>%%log.msg%%</p>"
    next
end
config system automation-trigger
    edit "Auto Firmware Upgrade Scheduled"
        set description "Automatic firmware upgrade scheduled."
        set event-type event-log
        set logid 32263
    next
end
config system automation-stitch
    edit "Firmware Upgrade Scheduled"
        set description "Automatic firmware upgrade scheduled notification."
        set trigger "Auto Firmware Upgrade Scheduled"
        config actions
            edit 1
                set action "Auto Upgrade Scheduled Email Notification"
            next
        end
    next
end
```

<!-- page 5086 -->
**Firmware Upgrade Success**

```
config system automation-action
    edit "Auto Upgrade Success Email Notification"
        set description "Send auto upgrade success email notification to the FortiCare email
address registered on this device."
        set action-type email
        set forticare-email enable
        set email-subject "Firmware Update Notification : %%log.devname%%"
        set message "<p>An automated firmware upgrade has completed successfully. The device
<strong> %%log.devname%%</strong>(Serial Number: <strong>%%log.devid%%</strong>) was updated to
firmware version <strong>%%log.version%%</strong> on <strong>%%log.date%%
%%log.time%%</strong>.</p>"
    next
end
config system automation-trigger
    edit "Auto Firmware Upgrade Success"
        set description "Automatic firmware upgrade complete successfully."
        set event-type event-log
        set logid 22096 22094
    next
end
config system automation-stitch
    edit "Firmware Upgrade Success"
        set description "Automatic firmware upgrade success notification."
        set trigger "Auto Firmware Upgrade Success"
        config actions
            edit 1
                set action "Auto Upgrade Success Email Notification"
            next
        end
    next
end
```

<!-- page 5087 -->
**FortiAnalyzer Connection Down**

```
config system automation-action
    edit "Email Notification"
        set description "Send a custom email to the specified recipient(s)."
        set action-type email
        set forticare-email enable
        set email-subject "%%log.logdesc%%"
        set message "%%log%%"
    next
end
config system automation-trigger
    edit "FortiAnalyzer Connection Down"
        set description "A FortiAnalyzer connection is down."
        set event-type event-log
        set logid 22902
    next
end
config system automation-stitch
    edit "FortiAnalyzer Connection Down"
        set description "Send an email notification when the connection to FortiAnalyzer is lost."
        set status disable
        set trigger "FortiAnalyzer Connection Down"
        config actions
            edit 1
                set action "Email Notification"
            next
        end
    next
end
```

**Network Down**

```
config system automation-action
    edit "Email Notification"
        set description "Send a custom email to the specified recipient(s)."
        set action-type email
        set forticare-email enable
        set email-subject "%%log.logdesc%%"
        set message "%%log%%"
    next
end
config system automation-trigger
    edit "Network Down"
        set description "A network connection is down."
        set event-type event-log
        set logid 20099
        config fields
            edit 1
                set name "status"
                set value "DOWN"
            next
        end
    next
end
config system automation-stitch
    edit "Network Down"
        set description "Send an email when a network goes down."
        set status disable
        set trigger "Network Down"
        config actions
            edit 1
                set action "Email Notification"
            next
        end
    next
end
```

<!-- page 5088 -->
**HA Failover**

```
config system automation-action
    edit "Email Notification"
        set description "Send a custom email to the specified recipient(s)."
        set action-type email
        set forticare-email enable
        set email-subject "%%log.logdesc%%"
        set message "%%log%%"
    next
end
config system automation-trigger
    edit "HA Failover"
        set description "A HA failover has occurred."
        set event-type ha-failover
    next
end
config system automation-stitch
    edit "HA Failover"
        set description "Send an email when a HA failover is detected."
        set status disable
        set trigger "HA Failover"
        config actions
            edit 1
                set action "Email Notification"
            next
        end
    next
end
```

<!-- page 5089 -->
**Incoming Webhook Quarantine**

```
config system automation-action
    edit "Access Layer Quarantine"
        set description "Quarantine the MAC address on access layer devices (FortiSwitch and
FortiAP)."
        set action-type quarantine
    next
    edit "FortiClient Quarantine"
        set description "Use FortiClient EMS to quarantine the endpoint device."
        set action-type quarantine-forticlient
    next
end
config system automation-trigger
    edit "Incoming Webhook Call"
        set description "An incoming webhook call is received"
        set event-type incoming-webhook
    next
end
config system automation-stitch
    edit "Incoming Webhook Quarantine"
        set description "Quarantine a provided MAC address on FortiAPs, FortiSwitches, and
FortiClient EMS using an Incoming Webhook."
        set status disable
        set trigger "Incoming Webhook Call"
        config actions
            edit 1
                set action "Access Layer Quarantine"
            next
            edit 2
                set action "FortiClient Quarantine"
            next
        end
    next
end
```

**License Expired Notification**

```
config system automation-action
    edit "Email Notification"
        set description "Send a custom email to the specified recipient(s)."
        set action-type email
        set forticare-email enable
        set email-subject "%%log.logdesc%%"
        set message "%%log%%"
    next
end
config system automation-trigger
    edit "License Expiry"
        set description "A FortiGate license is near expiration."
        set event-type license-near-expiry
        set license-type any
    next
end
config system automation-stitch
    edit "License Expired Notification"
        set description "Send an email notification when a license is near expiration."
        set status disable
        set trigger "License Expiry"
        config actions
            edit 1
                set action "Email Notification"
            next
        end
    next
```

<!-- page 5090 -->
**Reboot**

```
config system automation-action
    edit "Email Notification"
        set description "Send a custom email to the specified recipient(s)."
        set action-type email
        set forticare-email enable
        set email-subject "%%log.logdesc%%"
        set message "%%log%%"
    next
end
config system automation-trigger
    edit "Reboot"
        set description "A FortiGate is rebooted."
        set event-type reboot
    next
end
config system automation-stitch
    edit "Reboot"
        set description "Send an email when a FortiGate is rebooted."
        set status disable
        set trigger "Reboot"
        config actions
            edit 1
                set action "Email Notification"
            next
        end
    next
end
```

<!-- page 5091 -->
**Security Rating Notification**

```
config system automation-action
    edit "Email Notification"
        set description "Send a custom email to the specified recipient(s)."
        set action-type email
        set forticare-email enable
        set email-subject "%%log.logdesc%%"
        set message "%%log%%"
    next
end
config system automation-trigger
    edit "Any Security Rating Notification"
        set description "A security rating summary report has been generated."
        set event-type security-rating-summary
        set report-type any
    next
end
config system automation-stitch
    edit "Security Rating Notification"
        set description "Send an email notification when a new Security Rating report is
available."
        set status disable
        set trigger "Any Security Rating Notification"
        config actions
            edit 1
                set action "Email Notification"
            next
        end
    next
end
```

### Incoming Webhook Quarantine stitch

The Incoming Webhook Quarantine stitch for API calls to the FortiGate accepts multiple parameters (MAC address and FortiClient UUID) from an Incoming Webhook trigger, which enacts either the Access Layer Quarantine action (MAC address) or the FortiClient Quarantine action (FortiClient UUID). This is a default automation stitch included in FortiOS.

<!-- page 5092 -->

**To trigger the Incoming Webhook Quarantine stitch in the GUI:**

**1.** Create a new API user: **a.** Go to *System > Administrators*. **b.** Click *Create New > REST API Admin*. **c.** Configure the *New REST API Admin* settings, and copy the API key to the clipboard.

**2.** Enable the stitch: **a.** Go to *Security Fabric > Automation*. **b.** Under *Incoming Webhook*, right-click *Incoming Webhook Quarantine*, and select *Select Status* *> Enable*. **3.** Get the sample cURL request: **a.** Click the *Trigger* trigger tab. **b.** Under *Incoming Webhook*, right-click *Incoming Webhook Call*, and select *Edit*. **c.** In the *API admin key* field, enter the API key you recorded previously. The *Sample cURL request* field updates.

**d.** Copy the *Sample cURL request* to the clipboard. **e.** Click *OK*. **4.** Execute the request: **a.** Edit the sample cURL request you just copied. **b.** Add parameters to the `data` field (`"mac"` and `"fctuid"`), and then execute the request.

<!-- page 5093 -->

```
root@pc:~# curl -k -X POST -H 'Authorization: Bearer cfgtct1mmx3fQxr4khb994p7swdfmk' --data '{
"mac":"0c:0a:00:0c:ce:b0", "fctuid": "0000BB0B0ABD0D00B0D0A0B0E0F0B00B"}'
https://172.16.116.226/api/v2/monitor/system/automation-
stitch/webhook/Incoming%20Webhook%20Quarantine
{
    "http_method":"POST",
    "status":"success",
    "http_status":200,
    "serial":"FGT00E0Q00000000",
    "version":"v6.4.0",
    "build":1545
```

Encode spaces in the automation stitch name with `%20`. For example, `Incoming%20Webhook%20Quarantine`

Once the automation stitch is triggered, the MAC address is quarantined by the FortiGate, and an event log is created. The FortiClient UUID is quarantined on the EMS server side.

**To trigger the Incoming Webhook Quarantine stitch in the CLI:**

**1.** Create a new API user and note the API key:

```
config system api-user
```

**2.** Enable the automation stitch:

```
config system api-user
    edit "api"
        set api-key ************
        set accprofile "api_profile"
        set vdom "root"
        config trusthost
            edit 1
                set ipv4-trusthost 10.6.30.0 200.200.200.0
            next
        end
    next
end
```

**3.** Edit the cURL request to include parameters in the `data` field (`"mac"` and `"fctuid"`), then execute the request:

```
root@pc56:~# curl -k -X POST -H 'Authorization: Bearer cfgtct1mmx0fQxr4khb000p70wdfmk' --data
'{ "mac":"0c:0a:00:0c:ce:b0", "fctuid": "3000BB0B0ABD0D00B0D0A0B0E0F0B00B"}'
https://100.10.100.200/api/v2/monitor/system/automation-
stitch/webhook/Incoming%20Webhook%20Quarantine
{
    "http_method":"POST",
    "status":"success",
    "http_status":200,
    "serial":"FGT00E0Q00000000",
    "version":"v6.4.0",
    "build":1545
```

<!-- page 5094 -->
Encode spaces in the automation stitch name with `%20`. For example, `Incoming%20Webhook%20Quarantine`.

Once the automation stitch is triggered, the MAC address is quarantined by the FortiGate, and an event log is created. The FortiClient UUID is quarantined on the EMS server side.

**Sample log**

```
date=2020-02-14 time=15:37:48 logid="0100046600" type="event" subtype="system" level="notice"
vd="root" eventtime=1581723468644200712 tz="-0800" logdesc="Automation stitch triggered"
stitch="Incoming Webhook Quarantine" trigger="Incoming Webhook Quarantine"
stitchaction="Compromised Host Quarantine_quarantine,Compromised Host Quarantine_quarantine-
forticlient" from="log" msg="stitch:Incoming Webhook Quarantine is triggered."
```

## Triggers

There are two types of automation triggers that can be configured in automation stitches: static and dynamic.

Static automation triggers are included in FortiOS by default. They require only a name, description, and one setting. Static automation triggers can be edited, but they cannot be deleted.

Dynamic automation triggers require multiple settings to be configured. Dynamic automation triggers can be created by clicking the *Create New* button on the *Trigger* tab, or clicking *Create* within the *Create Automation* *Stitch* page.

The following table outlines the available static triggers.

| **Trigger** | **Description** |
|---|---|
| **Anomaly Logs** | An anomalous event has occurred. See Event log category triggers on page 5109 for an example. |
| **Any Security Rating** **Notification** | A summary is available for a recently run Security Rating report. The default report type is Any. Other available options include: • Security Posture • Fabric Coverage • Optimization |
| **AV & IPS DB Update** | The antivirus and IPS database is updating. |
| **Compromised Host** | An indicator of compromise (IoC) is detected on a host endpoint. Additional actions are available only for *Compromised Host* triggers: • Access Layer Quarantine • FortiClient Quarantine |
| **Trigger** | **Description** |
|  | • VMware NSX Security Tag • IP Ban |
| **Configuration Change** | A FortiGate configuration change has occurred. |
| **Conserve Mode** | A FortiGate entered conserve mode due to low memory. See Execute a CLI script based on memory and CPU thresholds on page 5166 for an example. |
| **FortiGate Cloud-Based IOC** | IOC detection from the FortiGate Cloud IOC service. This option requires an IOC license, a web filter license, and FortiCloud logging must be enabled. |
| **HA Failover** | An HA failover is occurring. |
| **High CPU** | A FortiGate has high CPU usage. See Execute a CLI script based on memory and CPU thresholds on page 5166 for an example. |
| **IPS Logs** | An IPS event has occurred. |
| **License Expiry** | A FortiGuard license is expiring. The default license type is Any. The license type must be selected. Options include: • FortiCare Support • FortiGuard Web Filter • FortiGuard AntiSpam • FortiGuard AntiVirus • FortiGuard IPS • FortiGuard Management Service • FortiGate Cloud The license expiry trigger has no threshold of its own. It reacts to the daily license-expiry check, so near to expiration means within N days, where N depends on the license type: • For FortiGuard (FDS) contracts, N is configurable with `config system` `fortiguard` > `set FDS-license-expiring-days <n>` (default 15, range 1-100). • For VM licenses, the expiring event starts within 30 days and is not controlled by this setting. |
| **Local Certificate Expiry** | A local certificate is about to expire. See Certificate expiration trigger on page 5113 for an example. |
| **Reboot** | A FortiGate is rebooting. |
| **SSH Logs** | An SSH event has occurred. |
| **Traffic Violation** | A traffic policy has been violated. |
| **Virus Logs** | A virus event has occurred. |
| **Web Filter Violation** | A web filter policy has been violated. |

<!-- page 5095 -->

The following table outlines the available dynamic triggers.

<!-- page 5096 -->

| **Category** | **Trigger** | **Description** |
|---|---|---|

> **Security Fabric**

| **Fabric Connector Event** | An event has occurred on a specific Fabric connector. See Fabric connector event trigger on page 5101 for details. |
|---|---|
| **FortiAnalyzer Event** **Handler** | The specified FortiAnalyzer event handler has occurred. See FortiAnalyzer event handler trigger on page 5096 for details. |
| **FortiGate Cloud Event** **Handler** | The specified FortiGate Cloud event handler has occurred. This option requires a FortiGate Cloud log retention license. |

> **Miscellaneous**

| **FortiOS Event Log** | The specified FortiOS log has occurred. Multiple event log IDs can be selected, and log field filters can be applied. See FortiOS event log trigger on page 5106 for an example. |
|---|---|
| **Incoming Webhook** | An incoming webhook is triggered. |
| **Schedule** | A scheduled monthly, weekly, daily, hourly, or one-time trigger. Set to occur on a specific minute of an specific hour on a specific day. When using the one-time trigger, set to occur on specific date and time in the future. See Schedule trigger on page 5115 for an example. |

### FortiAnalyzer event handler trigger

You can trigger automation stitches based on FortiAnalyzer event handlers. This allows you to define rules based on complex correlations across devices, log types, frequencies, and other criteria.

To set up a FortiAnalyzer event handler trigger:

**1.** Configure a FortiGate event handler on the FortiAnalyzer **2.** Configure FortiAnalyzer logging on the FortiGate on page 5098 **3.** Configure an automation stitch that is triggered by a FortiAnalyzer event handler on page 5098

### Configure a FortiGate event handler on the FortiAnalyzer

On the FortiAnalyzer, configure an event handler for the automation stitch. In this example, the event handler is triggered by two or more invalid log in attempts to the FortiGate in less than one minute. See Creating a custom event handler in the FortiAnalyzer Administration Guide for more information.

**To configure an event handler on the FortiAnalyzer:**

**1.** Go to *Incidents & Events > Event Handlers* and click *Create New*. **2.** Set *Name* to *log-handler*. **3.** Set *Event Handler Type* to *Basic*. **4.** Enable *Automation Stitch*. **5.** Click *Add New Rule* and configure a rule with two conditions:

<!-- page 5097 -->

| **Field** | **Value** |
|---|---|
| Name | login |
| Event Severity | Medium |
| Log Device Type | FortiGate |
| Log Type | Event Log (event) |
| Log Subtype | System (system) |
| Log Field | Log ID (logid) |
| Log Filters | All Filters |
| Log Field | Level (pri) |
| Match Criteria | Equal To |
| Value | Alert |
| **Field** | **Value** |
| Log Field | Action (action) |
| Match Criteria | Equal To |
| Value | login |
| Trigger an event when | A group contains 2 or more log occurrences All logs were generated within a duration of 1m |
| Tags | (Optional) InvalidLogin |

<!-- page 5098 -->

**6.** Configure the other settings as needed then click *OK*. **7.** Click *OK*.

### Configure FortiAnalyzer logging on the FortiGate

See Configuring FortiAnalyzer on page 4859 for more information.

**To configure FortiAnalyzer logging:**

**1.** On the FortiGate, go to *Security Fabric > Fabric Connectors*, double-click the *Logging & Analytics* card, and go to the *FortiAnalyzer* tab. **2.** Check that the *Status* is *Enabled*. **3.** Set *Server* to the IP address of the FortiAnalyzer. **4.** Set *Upload option* as needed. **5.** Click *OK* and accept the FortiAnalyzer certificate. **6.** On the FortiAnalyzer, authorize the FortiGate. See Unauthorized devices in the FortiAnalyzer Administration Guide

### Configure an automation stitch that is triggered by a FortiAnalyzer event handler

When a FortiAnalyzer event handler is triggered, it sends a notification to the FortiGate automation framework, which generates a log and triggers the automation stitch.

**To configure an automation stitch that is triggered by a FortiAnalyzer event handler in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name, *auto-faz-1*. **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Click *Create* and select *FortiAnalyzer Event Handler*. **c.** Enter the following:

| **Name** | auto-faz-1 |
|---|---|
| **Event handler name** | log-handler |
| **Event severity** | Medium |
| **Event tag** | Optional. Enter only if you have specified a custom tag for the event handler. In this case, set to *InvalidLogin*. |

<!-- page 5099 -->

**d.** Click *OK*. **e.** Select the trigger in the list and click *Apply*. **4.** Configure the Email notification action: **a.** Click *Add Action*. **b.** Click *Create* and select *Email*. **c.** Enter the following:

| **Name** | auto-faz-1_email |
|---|---|
| **To** | Enter an email address |
| **Subject** | CSF stitch alert |
| **Body** | User login FortiGate failed attempts %%log%% |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Click *OK*.

**To configure an automation stitch that is triggered by a FortiAnalyzer event handler in the CLI:**

**1.** Create an automation trigger:

```
config system automation-trigger
    edit "auto-faz-1"
        set event-type faz-event
        set faz-event-name "log-handler"
        set faz-event-severity "medium"
        set faz-event-tags "InvalidLogin"
    next
end
```

**2.** Create an automation action:

```
config system automation-action
    edit "auto-faz-1_email"
        set action-type email
        set email-to "tsmith@ztnademo.com"
        set email-subject "CSF stitch alert"
        set message "User login FortiGate failed attempts %%log%%"
    next
end
```

**3.** Create the automation stitch:

```
config system automation-stitch
    edit "auto-faz-1"
        set trigger "auto-faz-1"
        config actions
            edit 1
                set action "auto-faz-1_email"
                set required enable
            next
        end
    next
end
```

<!-- page 5100 -->
### View the trigger event log

**To view the trigger event log:**

**1.** Attempt to log in to the FortiGate with the wrong password twice in a row. **2.** Check that two system logs with severity *Alert* are generated on the FortiGate:

```
# execute log filter field subtype system
# execute log filter category event
# execute log display
    ...
11: date=2025-06-06 time=11:59:14 eventtime=1749236354989858133 tz="-0700" logid="0100032002"
type="event" subtype="system" level="alert" vd="root" logdesc="Admin login failed" sn="0"
user="admin" ui="https(172.16.7.254)" method="https" srcip=172.16.7.254 dstip=172.16.7.1
action="login" status="failed" reason="passwd_invalid" msg="Administrator admin login failed
from https(172.16.7.254) because of invalid password"
12: date=2025-06-06 time=11:59:12 eventtime=1749236352450280347 tz="-0700" logid="0100032002"
type="event" subtype="system" level="alert" vd="root" logdesc="Admin login failed" sn="0"
user="admin" ui="https(172.16.7.254)" method="https" srcip=172.16.7.254 dstip=172.16.7.1
action="login" status="failed" reason="passwd_invalid" msg="Administrator admin login failed
from https(172.16.7.254) because of invalid password"
```

**3.** This triggers an event on the FortiAnalyzer that sends a notification to the FortiGate automation framework:

```
# diagnose debug application autod -1
# diagnose debug enable
__handle_req_body()-109: subscriber update: name subscr-node msg_type 0 msg_len 309:
{"format":0,"category_filter":2,"free_style":[{"category":"event","filter":"(logid 0100022040
0100065304 0100022041 0100065305 0100022042 0100065306 0100022043 0100022044 0100022045
0100022901 0100022902 0100022903 0100022808 0100022809 0100053400 0100053401 0100026004
0100065311)","filter_type":"include"}]}
pid:2086-__handle_msg()-414: Subscriber:4 received package. pubid:0 pkgid:97 pkg_index:0
pid:2086-__handle_pkg_logs()-356: Subscriber:4 processing package size:1512 logs:1 pickup:1
pid:2086-__subscr_close_cur_pkg()-140: close package size:1512 logs:1
__action_email_hdl()-190: email action (auto-faz-1_email) is called.
from:
to:tsmith@ztnademo.com;
subject:CSF stitch alert
```

An alert email is sent out and an automation stitch log is generated. The email sent by the action will look similar to the following:

<!-- page 5101 -->

**4.** To view the log in the GUI, go to *Log & Report > System Events*, select *General System Events*, and from the log location dropdown select *FortiAnalyzer*. **5.** To view the trigger event log in the CLI:

```
# execute log display
    ...
9: date=2025-06-06 time=11:59:37 eventtime=1749236376747950301 tz="-0700" logid="0100046600"
type="event" subtype="system" level="notice" vd="root" logdesc="Automation stitch triggered"
stitch="auto-faz-1" trigger="auto-faz-1" stitchaction="auto-faz-1_email" from="log"
msg="stitch:auto-faz-1 is triggered.
```

### Fabric connector event trigger

With the *Fabric Connector Event* trigger, any supported Fabric connector is able to trigger an automation stitch on the FortiGate based on a specific event defined on the Fabric connector. Currently, only FortiDeceptor 4.1 and later supports this trigger for the *Insider Threat*, *Notify Ban*, and *Notify Unban* events.

In the following example, an authorized FortiDeceptor in the Security Fabric deploys a decoy called ubuntu16 configured with SSH, SAMBA, HTTP, and HTTPS services.

This example assumes the Security Fabric is already configured. Refer to Configuring the root FortiGate and downstream FortiGates and FortiDeceptor for detailed configuration steps. On the root FortiGate, the *Allow* *downstream device REST API access* option must be enabled (`set downstream-access enable`). The minimum permission required for the selected *Administrator profile* is *Read/Write* for *User & Device* (`set authgrp read-write`).

Three stitches are configured, one for each FortiDeceptor trigger type:

| **Stitch name** | **Fabric connector event trigger** | **Actions** |
|---|---|---|
| fortideceptor_threat | Insider threat | Email and IP ban |
| fortideceptor_ban | Notify ban | Email and IP ban |
| fortideceptor_unban | Notify unban | Email and CLI script |

**To configure stitches with the Fabric connector event trigger in the GUI:**

**1.** Configure the triggers: **a.** Go to *Security Fabric > Automation*, select the *Trigger* tab, and click *Create New*. **b.** In the *Security Fabric* section, click *Fabric Connector Event* and enter the following:

<!-- page 5102 -->

| **Name** | *fdc_Insider_Threat* |
|---|---|
| **Description** | *Insider_Threat* |
| **Connector** | Select the FortiDeceptor connector |
| **Event Name** | *Insider Threat* |

**c.** Click *OK*. **d.** Repeat these steps to create two more triggers with the following settings:

| **Name** | *fdc_Notify_Ban* |
|---|---|
| **Description** | *Notify_Ban* |
| **Connector** | Select the FortiDeceptor connector |
| **Event Name** | *Notify Ban* |

| **Name** | *fdc_Notify_Unban* |
|---|---|
| **Description** | *Notify_Unban* |
| **Connector** | Select the FortiDeceptor connector |
| **Event Name** | *Notify Unban* |

**2.** Configure the actions (the default *IP Ban* action will be added later to the stitch): **a.** Go to *Security Fabric > Automation*, select the *Action* tab, and click *Create New*. **b.** In the *Notifications* section, click *Email* and enter the following:

| **Name** | *email_log* |
|---|---|
| **To** | Enter an email address |
| **Subject** | *CSF stitch alert* |

**c.** Click *OK*. **d.** Repeat these steps to create a *CLI Script* (in the *General* section) action with the following settings:

| **Name** | *fdc_unban* |
|---|---|
| **Script** | *diagnose user banned-ip delete src4 %%log.srcip%%* |
| **Administrator profile** | *super_admin* |

**3.** Configure the *fortideceptor_threat* stitch: **a.** Go to *Security Fabric > Automation*, select the *Stitch* tab, and click *Create New*. **b.** Enter the name, *fortideceptor_threat*. **c.** Click *Add Trigger*. Select *fdc_Insider_Threat* and click *Apply*. **d.** Click *Add Action*. Select *email_log* and click *Apply*. **e.** Click *Add Action*. Select *IP Ban* and click *Apply*. **f.** Click the *Add delay* located between both actions. Enter *5* and click *OK*. **g.** Click *OK*. **4.** Configure the *fortideceptor_ban* stitch:

<!-- page 5103 -->

**a.** Go to *Security Fabric > Automation*, select the *Stitch* tab, and click *Create New*. **b.** Enter the name, *fortideceptor_ban*. **c.** Click *Add Trigger*. Select *fdc_Notify_Ban* and click *Apply*. **d.** Click *Add Action*. Select *email_log* and click *Apply*. **e.** Click *Add Action*. Select *IP Ban* and click *Apply*. **f.** Click the *Add delay* located between both actions. Enter *5* and click *OK*. **g.** Click *OK*. **5.** Configure the *fortideceptor_unban* stitch: **a.** Go to *Security Fabric > Automation*, select the *Stitch* tab, and click *Create New*. **b.** Enter the name, *fortideceptor_unban*. **c.** Click *Add Trigger*. Select *fdc_Notify_Unban* and click *Apply*. **d.** Click *Add Action*. Select *email_log* and click *Apply*. **e.** Click *Add Action*. Select *fdc_unban* and click *Apply*. **f.** Click the *Add delay* located between both actions. Enter *5* and click *OK*. **g.** Click *OK*.

**To configure stitches with the Fabric connector event trigger in the CLI:**

**1.** Configure the triggers:

```
config system automation-trigger
    edit "fdc_Insider_Threat"
        set description "Insider_Threat"
        set event-type fabric-event
        set serial "FDC-VMTM210000**"
        set fabric-event-name "insider_threat"
    next
    edit "fdc_Notify_Ban"
        set description "Notify_Ban"
        set event-type fabric-event
        set serial "FDC-VMTM210000**"
        set fabric-event-name "notify_ban"
    next
    edit "fdc_Notify_Unban"
        set description "Notify_Unban"
        set event-type fabric-event
        set serial "FDC-VMTM210000**"
        set fabric-event-name "notify_unban"
    next
end
```

**2.** Configure the actions:

```
config system automation-action
    edit "IP Ban"
        set action-type ban-ip
    next
    edit "fdc_unban"
        set action-type cli-script
        set script "diagnose user banned-ip delete src4 %%log.srcip%%"
        set output-size 10
        set timeout 0
        set accprofile "super_admin"
    next
    edit "email_log"
        set action-type email
        set email-to "*******@fortinet.com"
        set email-subject "CSF stitch alert"
    next
end
```

<!-- page 5104 -->
**3.** Configure the stitches:

```
config system automation-stitch
    edit "fortideceptor_threat"
        set trigger "fdc_Insider_Threat"
        config actions
            edit 1
                set action "email_log"
                set required enable
            next
            edit 2
                set action "IP Ban"
                set delay 5
                set required enable
            next
        end
    next
    edit "fortideceptor_ban"
        set trigger "fdc_Notify_Ban"
        config actions
            edit 1
                set action "email_log"
                set required enable
            next
            edit 2
                set action "IP Ban"
                set delay 5
                set required enable
            next
        end
    next
    edit "fortideceptor_unban"
        set trigger "fdc_Notify_Unban"
        config actions
            edit 1
                set action "email_log"
                set required enable
            next
            edit 2
                set action "fdc_unban"
                set delay 5
                set required enable
            next
        end
    next
end
```

<!-- page 5105 -->
### Verification

A device with IP 172.16.200.33 uses SSH to access the decoy (ubuntu16) deployed in the FortiDeceptor. The FortiDeceptor will detect the attacker IP 172.16.200.33, automatically quarantine it, and send the insider threat notification to the FortiGate. This notification will trigger the *fortideceptor_threat* stitch due to the insider threat event trigger, so an email alert is sent and the attacker IP (172.16.200.33) is banned.

In FortiDeceptor, if the attacker IP (172.16.200.33) is manually blocked or unblocked, the FortiDeceptor will send out the internal block or unblock notification to FortiGate (see Quarantine Status for more details). This notification will trigger the *fortideceptor_ban* or *fortideceptor_unban* stitch due the notify ban or unban event trigger. An email alert is sent, and based on the event, the IP is banned or the CLI script runs to unban the IP.

**To view the quarantine details in FortiDeceptor:**

**1.** Go to *Fabric > Quarantine Status*. **a.** Automatic quarantine:

**b.** Manual block or unblock:

**To confirm that the stitch was triggered in the FortiOS GUI:**

**1.** Go to *Security Fabric > Automation* and select the *Stitch* tab. **a.** Triggered insider threat:

<!-- page 5106 -->

**b.** Triggered notify ban or unban:

**To view the quarantined IP details in the FortiOS CLI:**

```
# diagnose user banned-ip list
src-ip-addr
                  created
                                           expires
                                                                   cause
172.16.200.33
                  Wed Jan
                           5 15:57:41 2022 indefinite
                                                                   Administrative
```

If the IP is unbanned by the stitch, the list will be empty:

```
# diagnose user banned-ip list
src-ip-addr
                  created
                                           expires
                                                                   cause
```

### FortiOS event log trigger

You can configure a FortiOS event log trigger for when a specific event log ID occurs. You can select multiple event log IDs, and apply log field filters. FortiOS event log triggers can be configured from the *Security Fabric* *> Automation > Trigger* page, or by using the shortcut on the *Log & Report > System Events > Logs* page.

A maximum of 16 log IDs can be set as triggers for the event log.

**To configure a FortiOS event log trigger in the GUI:**

**1.** Go to *Security Fabric > Automation*, select the *Trigger* tab, and click *Create New*. **2.** In the *Miscellaneous* section, click *FortiOS Event Log*. **3.** Enter a name and description. **4.** In the *Event* field, click the *+* to select multiple event log IDs. The *Event* options correspond to the *Message Meaning* listed in the FortiOS Log Message Reference. Hover over an entry to view the tooltip that includes the event ID and log name. In this example, the *Admin login* *successful* event in the GUI corresponds to log ID *32001*, which is *LOG_ID_ADMIN_LOGIN_SUCC*.

<!-- page 5107 -->

**5.** In the *Field filter(s)* field, click the *+* to add multiple field filters. The configured filters must match in order for the stitch to be triggered. **a.** To view the list of available fields for a log, refer to the FortiOS Log Message Reference by appending the log ID to the document URL (https://docs.fortinet.com/document/fortigate/8.0.3/fortios-log-message-reference/<log_ID>).

**6.** Click *OK*.

**To configure a FortiOS event log trigger in the CLI:**

```
config system automation-trigger
    edit "event_login_logout"
        set description "trigger for login logout event"
        set event-type event-log
        set logid 32001 32003
        config fields
            edit 1
                set name "user"
                set value "csf"
            next
            edit 2
                set name "srcip"
                set value "10.6.30.254"
            next
        end
    next
end
```

<!-- page 5108 -->
### System Events page shortcut

A FortiOS Event Log trigger can be created using the shortcut on the *System Events > Logs* page. In this example, a trigger is created for a FortiGate update succeeded event log.

**To configure a FortiOS Event Log trigger from the System Events page:**

**1.** Go to *Log & Report > System Events* and select the *Logs* tab. **2.** Select a log for a successful FortiGate update, then right-click and select *Create Automation Trigger*.

The *Create New Automation Trigger* pane opens to configure the FortiOS Event Log settings. **3.** Enter a name (such as *trigger-update*). The *Event* field is already populated with *FortiGate update* *succeeded*.

<!-- page 5109 -->

**4.** Optionally in the *Field filter(s)* field, click the *+* to add multiple field filters. The configured filters must match in order for the stitch to be triggered. **5.** Click *OK*. The trigger is now listed on the *Security Fabric > Automation > Trigger* page.

### Event log category triggers

There are six default automation triggers based on event log categories:

- Anomaly logs

- IPS logs

- SSH logs

- Traffic violations

- Virus logs

- Web filter violations

When multi-VDOM mode is enabled, individual VDOMs can be specified so that the trigger is only applied to those VDOMs.

```
config system automation-trigger
    edit "Anomaly Logs"
        set trigger-type event-based
        set event-type anomaly-logs
        set vdom <name>
    next
    edit "IPS Logs"
        set trigger-type event-based
        set event-type ips-logs
        set vdom <name>
    next
    edit "SSH Logs"
        set trigger-type event-based
        set event-type ssh-logs
        set vdom <name>
    next
    edit "Traffic Violation"
        set trigger-type event-based
        set event-type traffic-violation
        set vdom <name>
    next
    edit "Virus Logs"
        set trigger-type event-based
        set event-type virus-logs
        set vdom <name>
    next
    edit "Webfilter Violation"
        set trigger-type event-based
        set event-type webfilter-violation
        set vdom <name>
    next
end
```

<!-- page 5110 -->
A maximum of 16 log IDs can be set as triggers for the event log.

### Example

In this example, an automation stitch is created that uses the anomaly logs trigger and an email notification action. The trigger specifies which VDOMs should be used. There is a three-second delay between the trigger and action.

**To configure an automation stitch with the anomaly logs trigger in the GUI:**

**1.** Configure the trigger: **a.** Go to *Security Fabric > Automation*, select the *Trigger* tab. **b.** Edit the *Anomaly Logs* trigger. **c.** Add the required VDOMs (*root*, *vdom-nat*, *vdom-tp*).

<!-- page 5111 -->

**d.** Click *OK*. **2.** Configure the action: **a.** Go to *Security Fabric > Automation*, select the *Action* tab, and click *Create New*. **b.** In the *Notifications* section, click *Email* and enter the following:

| **Name** | *email_default_rep_message* |
|---|---|
| **To** | Enter an email address |
| **Subject** | *CSF stitch alert* |
| **Replacement message** | Enable |

**c.** Click *OK*. **3.** Configure the stitch: **a.** Go to *Security Fabric > Automation*, select the *Stitch* tab, and click *Create New*. **b.** Enter the name, *anomaly-logs-stitch*. **c.** Click *Add Trigger*. Select *Anomaly Logs* and click *Apply*. **d.** Click *Add Action*. Select *email_default_rep_message* and click *Apply*. **e.** Click *Add delay* (between the trigger and action). Enter *3* and click *OK*. **f.** Click *OK*.

**To configure an automation stitch with the anomaly logs trigger in the CLI:**

**1.** Configure the trigger:

```
config system automation-trigger
    edit "Anomaly Logs"
        set event-type anomaly-logs
        set vdom "root" "vdom-nat" "vdom-tp"
    next
end
```

**2.** Configure the action:

```
config system automation-action
    edit "email_default_rep_message"
        set action-type email
        set email-to "admin@fortinet.com"
        set email-subject "CSF stitch alert"
        set replacement-message enable
    next
end
```

<!-- page 5112 -->
**3.** Configure the stitch:

```
config system automation-stitch
    edit "anomaly-logs-stitch"
        set description "anomaly-logs"
        set trigger "Anomaly Logs"
        config actions
            edit 1
                set action "email_default_rep_message"
                set delay 3
                set required enable
            next
        end
    next
end
```

**Verification**

Once the anomaly log is generated, the automation stitch is triggered end the email notification is sent.

**To confirm that the stitch was triggered in the GUI:**

**1.** Go to *Security Fabric > Automation* and select the *Stitch* tab. **2.** Verify the *Last Triggered* column.

<!-- page 5113 -->

**To confirm that the stitch was triggered in the CLI:**

```
# diagnose test application autod 2
...
stitch: anomaly-logs-stitch
        destinations: all
        trigger: Anomaly Logs
                type:anomaly logs
                field ids:
                        (id:6)vd=root,vdom-nat,vdom-tp
        local hit: 1 relayed to: 0 relayed from: 0
        actions:
                email_default_rep_message type:email interval:0
                        delay:3 required:yes
                        subject: CSF stitch alert
                        body: %%log%%
                        sender:
                        mailto:admin@fortinet.com;
```

### Certificate expiration trigger

The local certificate expiry trigger (`local-certificate-near-expiry`) can be used in an automation stitch if a user-supplied local certificate used for Agentless VPN, deep inspection, or other purpose is about to expire. This trigger relies on a VPN certificate setting in the CLI configuration setting for the certificate log expiring warning threshold:

```
config vpn certificate setting
    set cert-expire-warning <integer>
end
```

| `cert-expire-warning` `<integer>` | Set the certificate log expiring warning threshold, in days (0 - 100, default = 14). |
|---|---|

### Example

In this example, the default local certificate expiry trigger is used with an email notification action to remind an administrator to re-sign or load a new local certificate to avoid any service interruptions. The local certificate, fw-cert-30-days, will expire in 30 days. The certificate log expiring warning threshold is set to 31 days.

**To configure the certificate log expiring warning threshold:**

```
config vpn certificate setting
    set cert-expire-warning 31
end
```

<!-- page 5114 -->
**To configure an automation stitch with the local certificate expiry trigger in the GUI:**

**1.** Configure the action: **a.** Go to *Security Fabric > Automation*, select the *Action* tab, and click *Create New*. **b.** In the *Notifications* section, click *Email*, and enter the following:

| **Name** | *email_no_rep_message* |
|---|---|
| **To** | Enter an email address. |
| **Subject** | *CSF stitch alert* |

**c.** Click *OK*. **2.** Configure the stitch: **a.** Go to *Security Fabric > Automation*, select the *Stitch* tab, and click *Create New*. **b.** Enter the name, *cert-expiry*. **c.** Click *Add Trigger*. Select *Local Certificate Expiry* and click *Apply*. **d.** Click *Add Action*. Select *email_no_rep_message* and click *Apply*. **e.** Click *OK*.

**To configure an automation stitch with the local certificate expiry trigger in the CLI:**

**1.** Configure the trigger:

```
config system automation-trigger
    edit "Local Certificate Expiry"
        set description "A local certificate is near expiration."
        set event-type local-cert-near-expiry
    next
end
```

**2.** Configure the action:

```
config system automation-action
    edit "email_no_rep_message"
        set action-type email
        set email-to "*******@fortinet.com"
        set email-subject "CSF stitch alert"
    next
end
```

**3.** Configure the stitch:

```
config system automation-stitch
    edit "cert-expiry"
        set trigger "Local Certificate Expiry"
        config actions
            edit 1
                set action "email_no_rep_message"
                set required enable
            next
        end
    next
end
```

<!-- page 5115 -->
**Verification**

Once the event log is generated for the local certificate expiry, the automation stitch is triggered end the email notification is sent.

**To confirm that the stitch was triggered in the GUI:**

**1.** Go to *Security Fabric > Automation* and select the *Stitch* tab. **2.** Verify the *Last Triggered* column.

**To confirm that the stitch was triggered in the CLI:**

```
# diagnose test application autod 3
alert mail log count: 0
stitch: cert-expiry
        local hit: 1 relayed to: 0 relayed from: 0
        last trigger:Thu Jun 23 09:32:21 2022
        last relay:
        actions:
                email_no_rep_message:
                        done: 1 relayed to: 0 relayed from: 0
                        last trigger:Thu Jun 23 09:32:21 2022
                        last relay:
logid to stitch mapping:
id:22207
          local hit: 1 relayed hits: 0
        cert-expiry
```

### Schedule trigger

The schedule automation trigger can be used for monthly, weekly, daily, hourly, or one-time triggers, including a one-time configuration backup to a disk, a reboot, or a shutdown.

<!-- page 5116 -->

```
config system automation-trigger
    edit <name>
        set trigger-type scheduled
        set trigger-frequency {hourly | daily | weekly | monthly | once}
        set trigger-hour <integer>
        set trigger-minute <integer>
        set trigger-weekday {sunday | monday | tuesday | wednesday | thursday | friday | saturday}
        set trigger-day <integer>
        set trigger-datetime <YYYY-MM-DD HH:MM:SS>
    next
end
```

| `trigger-frequency {hourly \|` `daily \| weekly \|` `monthly \| once}` | Set the scheduled trigger frequency (default = daily). |
|---|---|
| `trigger-hour <integer>` | Set the hour of the day on which to trigger (0 - 23, default = 1), available for daily, weekly, and monthly schedule. |
| `trigger-minute <integer>` | Set the minute of the hour on which to trigger (0 - 59, default = 0), available for hourly, daily, weekly, and monthly schedule. |
| `trigger-weekday {sunday \|` `monday \| tuesday \|` `wednesday \| thursday \|` `friday \| saturday}` | Set the day of the week to trigger, available for weekly schedule. |
| `trigger-day <integer>` | Set the day within a month to trigger, available for monthly schedule. |
| `trigger-datetime <YYYY-MM-DD` `HH:MM:SS>` | Set the trigger time in YYYY-MM-DD HH:MM:SS format for one-time triggers. |

### Example

In this example, an automation stitch is created to trigger a one-time configuration backup to a disk. The backup will occur August 5, 2022 at 4:00 AM.

**To schedule a one-time automation stitch in the GUI:**

**1.** Configure the trigger: **a.** Go to *Security Fabric > Automation*, select the *Trigger* tab, and click *Create New*. **b.** In the *Miscellaneous* section, click *Schedule*. **c.** Enter a name (*schedule-once*) in the *Name* field. **d.** In the *Frequency* dropdown list, select *Once*. **e.** Select when the trigger will occur in the *Date/Time* fields.

<!-- page 5117 -->

**f.** Click *OK*. **2.** Configure the stitch: **a.** Go to *Security Fabric > Automation*, select the *Stitch* tab, and click *Create New*. **b.** Enter the name, *backup-once*. **c.** Click *Add Trigger*. Select *schedule-once* and click *Apply*. **d.** Click *Add Action*. Select *Backup Config Disk* and click *Apply*.

**e.** Click *OK*. The backup configuration will occur once at the date and time you set.

**To schedule a one-time automation stitch in the CLI:**

**1.** Configure the trigger:

```
config system automation-trigger
    edit "schedule-once"
        set trigger-type scheduled
        set trigger-frequency once
        set trigger-datetime 2022-08-05 04:00:00
    next
end
```

**2.** Configure the action:

```
config system automation-action
    edit "Backup Config Disk"
        set description "Backup the configuration on disk."
        set action-type system-actions
        set system-action backup-config
    next
end
```

<!-- page 5118 -->
**3.** Configure the stitch:

```
config system automation-stitch
    edit "backup-once"
        set trigger "schedule-once"
        config actions
            edit 1
                set action "Backup Config Disk"
                set required enable
            next
        end
    next
end
```

**4.** To view automation stitch information:

```
# diagnose test application autod 3
stitch: backup-once (scheduled)
        local hit: 0 relayed to: 0 relayed from: 0
        last trigger:
                        last relay:
        next scheduled trigger:Fri Aug
                                        5 05:00:00 2022
        actions:
                Backup Config Dis:
                        done: 0 relayed to: 0 relayed from: 0
                        last trigger:
                                                       last relay:
logid to stitch mapping:
id:0 (scheduled stitches) local hit: 0 relayed hits: 0
        backup-once
```

### FortiGate Rugged digital I/O trigger logging enhancement

FortiOS now includes event log triggers for status changes in the GPIO (general purpose input output) module on FortiGate Rugged (FGR) when digital I/O triggers are activated. See FGR-70F/FGR-70F-3G4G GPIO/DIO module for more information about the module. The event log triggers can be used for automation stitches. This enhancement allows FGR to execute user-defined stitch actions, such as enabling or disabling specific policies or VPNs, based on input from an external switch or button.

FortiOS now includes the following event log triggers for FGR:

```
show system automation-trigger GPIO ?
name Name.
GPIO Input1 Off event-based event-log forticare-support posture
GPIO Input1 On event-based event-log forticare-support posture
GPIO Input2 Off event-based event-log forticare-support posture
GPIO Input2 On event-based event-log forticare-support posture
```

<!-- page 5119 -->
### Example

This example describes how to use the GUI and CLI to create an automation stitch with the following actions for a GPIO trigger:

- Disable firewall policy 1

- Email a notification

**To configure automation stitches in the GUI:**

**1.** Go to *Security Fabric > Automation*. **2.** View the available triggers: **a.** Click the *Trigger* tab. **b.** Expand *FortiOS Event Log* and view the following triggers: *GPIO Input1 Off*, *GPIO Input2 On*, *GPIO* *Input2 Off*, and *GPIO Input2 On*.

**3.** Configure actions: This example describes how to add the following actions: email notification and CLI script. **a.** Click the *Actions* tab. **b.** Click *Create new*. **c.** Select *Email*, define the options, and click *OK*. The action is displayed.

<!-- page 5120 -->

**d.** Click *Create new*. **e.** Select *CLI Script*, define the options, and click *OK*. In this example, the automation stitch disables the firewall policy.

The action is displayed. **4.** Configure a stitch and select the actions you created: **a.** Click the *Stitch* tab. **b.** Click *Create new*. **c.** Enter a *Name*, such as *GPIO-2 off*. **d.** Click *Add Trigger*, select a GPIO trigger, and click *Apply*. This example uses the *GPIO Input2 Off* trigger. **e.** Click *Action*, select the email action you created, and click *OK*. **f.** Click *Action*, select the CLI script you created, and click *OK*. **g.** Click *OK* to save the stitch.

<!-- page 5121 -->

**To configure automation stitches in the CLI:**

**1.** View the GPIO trigger settings:

- Input1 on:

```
config system automation-trigger
    edit "GPIO Input1 On"
        set description "GPIO Input1 On"
        set event-type event-log
        set logid 22907
        config fields
            edit 1
                set name "connector"
                set value "input_IN1_REF"
            next
            edit 2
                set name "state"
                set value "open"
            next
        end
    next
end
```

- Input1 off:

```
config system automation-trigger
    edit "GPIO Input1 Off"
        set description "GPIO Input1 Off"
        set event-type event-log
        set logid 22907
        config fields
            edit 1
                set name "connector"
                set value "input_IN1_REF"
            next
            edit 2
                set name "state"
                set value "closed"
            next
        end
    next
end
```

<!-- page 5122 -->
- Input2 off:

```
config system automation-trigger
    edit "GPIO Input2 Off"
        set description "GPIO Input2 Off"
        set event-type event-log
        set logid 22907
        config fields
            edit 1
                set name "connector"
                set value "input_IN2_REF"
            next
            edit 2
                set name "state"
                set value "closed"
            next
        end
    next
end
```

- Input2 on:

```
config system automation-trigger
    edit "GPIO Input2 On"
        set description "GPIO Input2 Off"
        set event-type event-log
        set logid 22907
        config fields
            edit 1
                set name "connector"
                set value "input_IN2_REF"
            next
            edit 2
                set name "state"
                set value "open"
            next
        end
    next
end
```

**2.** Configure a stitch for a GPIO event: The automation stitch `GPIO-2 off` is configured to use the following actions: CLI script and email notification.

<!-- page 5123 -->

```
config system automation-stitch
    edit "GPIO-2 off"
        set trigger "GPIO Input2 Off"
        config actions
            edit 1
                set action "CLI Script POLICY-SWITCH"
                set required enable
            next
            edit 2
                set action "Email Notification"
                set required enable
            next
        end
    next
end
```

**3.** Configure the actions for the stitch: The CLI script is configured to disable policy `1`:

```
config system automation-action
    edit "CLI Script POLICY-SWITCH"
        set description "switch policy"
        set action-type cli-script
        set script "config firewall policy
            edit 1
                 set status disable
            next
        end"
        set accprofile "super_admin"
    next
end
```

The email notification is configured:

```
config system automation-action
    edit "Email Notification"
        set description "Send a custom email to the specified recipient(s)."
        set action-type email
        set forticare-email enable
        set email-to "<username>@<company>.com"
        set email-subject "%%log.logdesc%%"
    next
end
```

**To view the results:**

**1.** When a triggered event occurs, a log is generated:

```
3: date=2026-02-18 time=14:48:53 eventtime=1771454932961997569 tz="-0800" logid="0100022907"
type="event" subtype="system" level="notice" vd="root" logdesc="Digital-IO input state change"
connector="input_IN2_REF" mode="default" state="closed" msg="The state of IN2_REF terminals
has changed from open to closed"
```

<!-- page 5124 -->
**2.** The automation stitch is triggered:

```
2: date=2026-02-18 time=14:48:54 eventtime=1771454933072245950 tz="-0800" logid="0100046600"
type="event" subtype="system" level="notice" vd="root" logdesc="Automation stitch triggered"
stitch="GPIO-2 off" trigger="GPIO Input2 Off" stitchaction="CLI Script POLICY-SWITCH,Email
Notification" from="log" msg="stitch:GPIO-2 off is triggered."
1: date=2026-02-18 time=14:48:54 eventtime=1771454933105206552 tz="-0800" logid="0100032549"
type="event" subtype="system" level="information" vd="root" logdesc="Autoscript stop
automatically" msg="script autod.20 stopped automatically"
```

**3.** The script disables the firewall policy 1:

```
show firewall policy 1
config firewall policy
    edit 1
        set status disable
        set uuid b3cee3aa-0cfe-51f1-500c-9b12a2cd8fa0
        set srcintf "wan1"
        set dstintf "lan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

**4.** An email notification is sent:

```
ALERT : This message originated outside of the Fortinet network.
                                                                 BE CAUTIOUS before clicking
any link or opening an attachment.
Time: 2026-02-18 14:48:52
Device: FGR70GTK25000389 (root)
Level: notice
Event: Digital-IO input state change
Raw log:
date=2026-02-18 time=14:48:52 devid="FGR70GTK25000389" devname="FortiGateRugged-70G"
eventtime=1771454932961997569 tz="-0800" logid="0100022907" type="event" subtype="system"
level="notice" vd="root" logdesc="Digital-IO input state change" connector="input_IN2_REF"
mode="default" state="closed" msg="The state of IN2_REF terminals has changed from open to
closed"
```

**5.** Events triggered by FGR GPIO status changes are captured in event log ID 22907. Sample reference logs:

- GPIO IN1: When opened (unlink IN1 and REF), FGR generates a new log:

```
3: date=2026-02-18 time=14:08:44 eventtime=1771452524062323521 tz="-0800"
logid="0100022907" type="event" subtype="system" level="notice" vd="root"
logdesc="Digital-IO input state change" connector="input_IN1_REF" mode="default"
state="open" msg="The state of IN1_REF terminals has changed from closed to open"
```

- GPIO IN1: When closed (link IN1 and REF), FGR generates a new log:

<!-- page 5125 -->

```
9: date=2026-02-18 time=14:08:42 eventtime=1771452522023646550 tz="-0800"
logid="0100022907" type="event" subtype="system" level="notice" vd="root"
logdesc="Digital-IO input state change" connector="input_IN1_REF" mode="default"
state="closed" msg="The state of IN1_REF terminals has changed from open to closed"
```

- GPIO IN2: When opened (unlink IN2 and REF), FGR generates a new log:

```
18: date=2026-02-18 time=14:08:00 eventtime=1771452480343143518 tz="-0800"
logid="0100022907" type="event" subtype="system" level="notice" vd="root"
logdesc="Digital-IO input state change" connector="input_IN2_REF" mode="default"
state="open" msg="The state of IN2_REF terminals has changed from closed to open"
```

- GPIO IN2: When closed (link IN2 and REF), FGR generates a new log:

```
22: date=2026-02-18 time=14:07:59 eventtime=1771452479321079860 tz="-0800"
logid="0100022907" type="event" subtype="system" level="notice" vd="root"
logdesc="Digital-IO input state change" connector="input_IN2_REF" mode="default"
state="closed" msg="The state of IN2_REF terminals has changed from open to closed"
```

## Actions

There are two types of automation actions that can be configured in automation stitches: static and dynamic.

Static automation actions are included in FortiOS by default. They require only a name, description, and one setting. Static automation actions can be edited, but they cannot be deleted.

Dynamic automation actions require multiple settings to be configured. Dynamic automation actions can be created by clicking the *Create New* button on the *Action* tab, or clicking *Create* within the *Create Automation* *Stitch* page.

Multiple actions can be added to an automation stitch. Actions can be reorganized in the *Edit Automation Stitch* page by dragging and dropping the actions in the diagram.

The following table outlines the available static actions.

| **Action** | **Description** |
|---|---|
| **Access Layer Quarantine** | This option is only available for Compromised Host triggers. Quarantine the MAC address on access layer devices (FortiSwitch and FortiAP). |
| **FortiClient Quarantine** | This option is only available for Compromised Host triggers. Use FortiClient EMS to block all traffic from the source addresses that are flagged as compromised hosts. Quarantined devices are flagged on the Security Fabric topology views. Go to the *Dashboard > Assets & Identities > Quarantine* widget to view and manage quarantined IP addresses. |
| **FortiNAC Quarantine** | This option is only available for Compromised Host and Incoming Webhook triggers. |
| **Action** | **Description** |
|  | Use FortiNAC to quarantine a client PC and disable its MAC address. See FortiNAC Quarantine action on page 5128 for details. |
| **IP Ban** | This option is only available for Compromised Host triggers. Block all traffic from the source addresses flagged by the IoC. Go to the *Dashboard > Assets & Identities > Quarantine* widget to view and manage quarantined IP addresses. |
| **System Action > Backup** **Config Disk** | Back up the FortiGate's configuration. The default minimum interval is 0 seconds. See System actions on page 5188 for an example. |
| **System Action > Reboot** **FortiGate** | Reboot the FortiGate. The default minimum interval is 5 minutes (300 seconds in the CLI). See System actions on page 5188 for an example. |
| **System Action > Shutdown** **FortiGate** | Shut down the FortiGate. The default minimum interval is 0 seconds. |

<!-- page 5126 -->

The following table outlines the available dynamic actions.

| **Category** | **Action** | **Description** |
|---|---|---|

> **Security Response**

| **VMware NSX Security** **Tag** | This option is only available for Compromised Host triggers. If an endpoint instance in a VMware NSX environment is compromised, the configured security tag is assigned to the compromised endpoint. See VMware NSX security tag action on page 5132 and VMware NSX-T security tag action on page 5136 for details. |
|---|---|

> **Notifications**

| **Email** | Send a custom email message to the selected recipients. At least one recipient and an email subject must be specified. Enable *Send to FortiCare email* to send the message to the email address associated with the FortiCare Support entitlement. This is the FortiCloud email address visible on the *System* *> FortiGuard* page under the *FortiCare Support* license information. The email body can use parameters from logs or previous action results. Wrapping the parameter with %% will replace the expression with the JSON value for the parameter, for example: *%%results.source%%* is the source property from the previous action. Replacement messages can be enabled in the email body to create branded email alerts. See Replacement messages for email alerts on page 5140 for details. |
|---|---|
| **FortiExplorer** **Notification** | Send push notifications to FortiExplorer Go for iOS. |

<!-- page 5127 -->

| **Category** | **Action** | **Description** |
|---|---|---|
|  |  | The FortiGate must be registered to FortiCare on the mobile app that will receive the notification. |
|  | **Slack Notification** | Send a notification to a Slack channel. See Slack Notification action on page 5144 for details. |
|  | **Microsoft Teams** **Notification** | Send a notification to channels in Microsoft Teams. See Microsoft Teams Notification action on page 5149 for details. |

> **Cloud Compute**

| **AWS Lambda** | Send log data to an integrated AWS service. See AWS Lambda action on page 5155 for details. |
|---|---|
| **Azure Function** | Send log data to an Azure function. See Azure Function action on page 5156 for details. |
| **Google Cloud Function** | Send log data to a Google Cloud function. See Google Cloud Function action on page 5158 for details. |
| **AliCloud Function** | Send log data to an AliCloud function. See AliCloud Function action on page 5160 for details. |

> **General**

| **CLI Script** | Run one or more CLI scripts. See CLI script action on page 5162 for details. See Execute a CLI script based on memory and CPU thresholds on page 5166 for an example. |
|---|---|
| **Webhook** | Send an HTTP request using a REST callback. See Webhook action on page 5171 for details, and Slack integration webhook on page 5184 and Microsoft Teams integration webhook on page 5186 for examples. |
| **Alert** | Generate a FortiOS dashboard alert. This option is only available in the CLI. |
| **Disable SSID** | Disable the SSID interface. This option is only available in the CLI. |

### Variables in actions

A variable can be used to extract information from a trigger event, or the results of a previous action. When the variable is used within an action, the information can be inserted into the content of the new action.

For example, in an automation stitch where a trigger event is an event log and the action is an email notification, the email action can use the `%%log%%` variable to add the log into the email body. In an automation stitch which executes a webhook action followed by an email action, the email action can use the `%%results%%` variable to place the webhook results into the email body.

Both the `%%log%%` and `%%results%%` variables can use sub-variables to drill down on a portion of the source.

For instance, using the following trigger event log:

<!-- page 5128 -->

```
date=2025-02-06 time=18:32:21 devid="FGVM04TM2400xxxx" devname="FGDocs"
eventtime=1738895541338331122 tz="-0800" logid="0100032002" type="event" subtype="system"
level="alert" vd="root" logdesc="Admin login failed" sn="0" user="abc" ui="https(192.168.2.204)"
method="https" srcip=192.168.2.204 dstip=192.168.2.87 action="login" status="failed"
reason="passwd_invalid" msg="Administrator abc login failed from https(192.168.2.204) because of
invalid password"
```

- `%%log.user%%` returns `abc`

- `%%log.status%%` returns `failed`

- `%%log.devname%%` returns `FGDocs`

- Sub-variables are determined by the log format and output.

Conversely, `%%results%%` requires an input from a previous action that returns a valid JSON payload. For example, this could be a JSON payload from a webhook action:

```
{
    "x": "example content x",
    "y": "example content y",
    "results": {
        "port1": {
            "ip": "10.10.10.15",
            "allowaccess": "https"
        }
    },
    "speeds": [
        100,
        1000,
        10000
    ]
}
```

- `%%results.results.port1.ip%%` returns `10.10.10.15`

- `%%results.results.port1.allowaccess%%` returns `https`

- `%%results.x%%` returns `example content x`

- `%%results[set_ip].y%%` returns the value of property `y` from a previous action called `set_ip`

- `%%results.speeds.1%%` returns the item in the array index 1 from the array `speeds`

### FortiNAC Quarantine action

Users can configure an automation stitch with the FortiNAC Quarantine action with a Compromised Host or Incoming Webhook trigger. When the automation is triggered, the client PC will be quarantined and its MAC address is disabled in the configured FortiNAC.

In this example, the FortiNAC has been configured to join an enabled Security Fabric. See Configuring FortiNAC on page 4958 for more information.

The FortiNAC must also be configured to isolate disabled hosts:

- Endpoints connecting to FortiWiFi or wired ports on FortiGate:

- See the requisite *Configure FortiNAC* section in the FortiGate Endpoint Management Integration Guide.

- Endpoints connecting to FortiAP:

<!-- page 5129 -->

- Set the *Dead End* VLAN. See Model configuration.

- Endpoints connecting to FortiSwitch:

- Set the *Dead End* VLAN. See Model configuration.

- Add the switch to the physical address filtering group. See Systems groups and Modify a group.

**To configure an automation stitch with a FortiNAC quarantine action in the GUI:**

**1.** Create a new API user and generate the API key: **a.** Go to *System > Administrators* and click *Create New > REST API Admin*. **b.** Configure the settings as needed. **c.** Click *OK*. The *New API key* window opens. **d.** Copy the key to the clipboard and click *Close*.

**e.** Click *OK*. **2.** Configure the automation stitch trigger: **a.** Go to *Security Fabric > Automation* and click *Create New*. **b.** Enter the stitch name (*auto_webhook*). **c.** Click *Add Trigger*. **d.** Click *Create* and select *Incoming Webhook*. **e.** Enter a name (*auto_webhook*). **f.** Click *OK*. **g.** Paste the key in the *API admin key* field.

**h.** Click *OK*. **i.** Select the trigger in the list and click *Apply*. **3.** Configure the automation stitch action:

<!-- page 5130 -->

**a.** Click *Add Action*. **b.** Select *FortiNAC Quarantine*. **c.** Click *Apply*. **d.** Click *OK*. **4.** On a Linux PC accessible by the FortiGate, create a cURL request to trigger the automation stitch:

```
root@pc56:~# curl -k -X POST -H 'Authorization: Bearer ckx7d9xdzzx14Nztd1Ncr701dpwwy9' --data
'{ "srcip": "1.1.1.1", "mac":"00:0C:29:0B:A6:16", "fctuid":
"A8BA0B12DA694E47BA4ADF24F8358E2F"}'
https://172.17.48.225:4431/api/v2/monitor/system/automation-stitch/webhook/auto_webhook
```

**5.** In FortiOS, verify the automation stitch is triggered and the action is executed: **a.** Go to *Log & Report > System Events* to confirm that the stitch was activated. **b.** Go to *Security Fabric > Automation* to see the last time that the stitch was triggered.

In FortiNAC, the *Host View* shows the status of the client PC. It is quarantined and its MAC address is disabled.

**To configure an automation stitch with a FortiNAC quarantine action in the CLI:**

**1.** Create a new API user and generate the API key:

```
config system api-user
    edit "g-api-rw-user"
        set api-key ************
        set accprofile "super_admin"
        set vdom "root"
        config trusthost
            edit 1
                set ipv4-trusthost 10.6.30.0 255.255.255.0
            next
        end
    next
end
```

**2.** Configure the automation trigger:

<!-- page 5131 -->

```
config system automation-trigger
    edit "auto_webhook"
        set event-type incoming-webhook
    next
end
```

**3.** Configure the automation action:

```
config system automation-action
    edit "FortiNAC Quarantine"
        set action-type quarantine-fortinac
    next
end
```

**4.** Configure the automation stitch:

```
config system automation-stitch
    edit "auto_webhook"
        set trigger "auto_webhook"
        config actions
            edit 1
                set action "FortiNAC Quarantine"
                set required enable
            next
        end
    next
end
```

**5.** On a Linux PC accessible by the FortiGate, create a cURL request to trigger the automation stitch:

```
root@pc56:~# curl -k -X POST -H 'Authorization: Bearer ckx7d9xdzzx14Nztd1Ncr701dpwwy9' --data
'{ "srcip": "1.1.1.1", "mac":"00:0C:29:0B:A6:16", "fctuid":
"A8BA0B12DA694E47BA4ADF24F8358E2F"}'
https://172.17.48.225:4431/api/v2/monitor/system/automation-stitch/webhook/auto_webhook
```

**6.** In FortiOS, verify that the automation stitch is triggered and the action is executed:

```
# diagnose test application autod 2
csf: enabled
                root:yes
version:1592949233 sync time:Tue Jun 23 15:03:15 2020
total stitches activated: 1
stitch: auto_webhook
        destinations: all
        trigger: auto_webhook
                (id:15)service=auto_webhook
        local hit: 1 relayed to: 0 relayed from: 0
        actions:
                FortiNAC Quarantine type:quarantine-fortinac interval:0
date=2020-06-23 time=15:25:44 logdesc="Internal Message" path="system" name="automation-
stitch" action="webhook" mkey="auto_webhook" srcip="1.1.1.1" mac="00:0C:29:0B:A6:16"
fctuid="A8BA0B12DA694E47BA4ADF24F8358E2F" vdom="root" service="auto_webhook"
date=2020-06-23 time=15:25:44 logid="0100046600" type="event" subtype="system" level="notice"
vd="root" eventtime=1592951144401490054 tz="-0700" logdesc="Automation stitch triggered"
stitch="auto_webhook" trigger="auto_webhook" stitchaction="FortiNAC Quarantine" from="log"
msg="stitch:auto_webhook is triggered."
```

<!-- page 5132 -->
### VMware NSX security tag action

If an endpoint instance in a VMware NSX environment is compromised, this action will assign the configured security tag to the compromised endpoint.

This action is only available when the automation trigger is set to compromised host.

To set up the NSX quarantine action, you need to:

**1.** Configure a VMware NSX SDN connector **2.** Configure an NSX security tag automation stitch **3.** Configure FortiAnalyzer logging on the FortiGate

### Configure a VMware NSX SDN connector

The FortiGate retrieves security tags from the VMware NSX server through the connector.

**To configure a VMware NSX SDN connector in the GUI:**

**1.** Go to *Security Fabric > External Connectors*. **2.** Click *Create New*. **3.** Select *VMware NSX*. **4.** Configure the settings as needed.

<!-- page 5133 -->

**5.** Click *OK*.

**To configure a VMware NSX SDN connector in the CLI:**

```
config system sdn-connector
    edit "nsx"
        set type nsx
        set server "172.18.64.32"
        set username "admin"
        set password xxxxxxxxxxxx
    next
end
```

### Configure an NSX security tag automation stitch

Security tags are retrieved from the VMware NSX server through the NSX SDN connector.

**To configure an automation stitch with an NSX security tag in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name (*pcui-test*). **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Select *Compromised Host*. **c.** Click *Apply*. **4.** Configure the VMware NSX Security Tag action: **a.** Click *Add Action*. **b.** Click *Create* and select *VMware NSX Security Tag*.

<!-- page 5134 -->

**c.** Enter the following:

| **Name** | pcui-test_quarantine-nsx |
|---|---|
| **Specify NSX server(s)** | Enable and select the SDN connector |
| **Security tag** | Select an existing tag, or create a new one |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Click *OK*.

**To configure an automation stitch with an NSX security tag in the CLI:**

**1.** Create the automation trigger:

```
config system automation-trigger
    edit "Compromised Host"
    next
end
```

**2.** Create the automation action:

```
config system automation-action
    edit "pcui-test_quarantine-nsx"
        set action-type quarantine-nsx
        set security-tag "pcui-tag2"
        set sdn-connector "nsx"
    next
end
```

**3.** Create the automation stitch:

<!-- page 5135 -->

```
config system automation-stitch
    edit "pcui-test"
        set trigger "Compromised Host"
        config actions
            edit 1
                set action "pcui-test_quarantine-nsx"
                set required enable
            next
        end
    next
end
```

### Configure FortiAnalyzer logging on the FortiGate

The FortiAnalyzer is used to send endpoint compromise notification to the FortiGate.

See Configuring FortiAnalyzer on page 4859 for more information.

**To configure FortiAnalyzer logging in the GUI:**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Logging & Analytics* card. **2.** In the *FortiAnalyzer* tab, ensure the *Status* is *Enabled*, and configure the settings as needed.

**3.** Click *OK*.

<!-- page 5136 -->

**To configure FortiAnalyzer logging in the CLI:**

```
config log fortianalyzer setting
    set status enable
    set server "172.18.64.234"
    set serial "FL-8HFT000000000"
    set upload-option realtime
    set reliable enable
end
```

### When an endpoint instance is compromised

When an endpoint instance, such as *pcui-ubuntu2*, in the VMware NSX environment is compromised, the automation stitch is triggered. The FortiGate then assigns the configured security tag, *pcui-tag2* in this example, to the compromised NSX endpoint instance.

### VMware NSX-T security tag action

VMware NSX SDN connectors' vCenter server and credentials can be configured so the FortiGate resolves NSX-T VMs. The FortiGate uses the VMWare NSX Security Tag automation action to assign a tag to the VM through an automation stitch.

The FortiGate is notified of a compromised host on the NSX-T network by an incoming webhook or other means, such as FortiGuard IOC. An automation stitch can be configured to process this trigger and action it by assigning a VMware NSX security tag on the VM instance.

**To configure an automation stitch to assign a security tag to NSX-T VMs in the GUI:**

**1.** Configure the NSX SDN connector: **a.** Go to *Security Fabric > External Connectors* and click *Create New*. **b.** Select *VMware NSX*. **c.** Configure the connector settings. **d.** Enable *vCenter Settings* and configure as needed.

<!-- page 5137 -->

**e.** Click *OK*. **2.** Configure the automation stitch trigger: **a.** Go to *Security Fabric > Automation* and click *Create New*. **b.** Enter the stitch name (*auto_webhook*). **c.** Click *Add Trigger*. **d.** Click *Create* and select *Incoming Webhook*. **e.** Enter a name (*auto_webhook*). **f.** Click *OK* to close the *Incoming Webhook URL* prompt. **g.** Select the trigger in the list and click *Apply*. **3.** Configure the automation stitch action: **a.** Click *Add Action*. **b.** Click *Create* and select *VMware NSX Security Tag*. **c.** Enter the following:

| **Name** | auto_webhook_quarantine-nsx |
|---|---|
| **Specify NSX server(s)** | Enable and select the SDN connector |
| **Security tag** | Select an existing tag, or create a new one |

<!-- page 5138 -->

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **4.** Click *OK*. **5.** In NSX-T, create a cURL request to trigger the automation stitch on the FortiGate:

```
root@pc56:/home# curl -k -X POST -H 'Authorization: Bearer 3fdxNG08mgNg0fh4NQ51g1NQ1QHcxx' --
data '{ "srcip": "10.1.30.242"}' https://172.16.116.230/api/v2/monitor/system/automation-
stitch/webhook/auto_webhook
{
  "http_method":"POST",
  "status":"success",
  "http_status":200,
  "serial":"FGVM08TM20000000",
  "version":"v6.4.0",
  "build":1608
}
```

The automation stitch is triggered and the configured tag is added to the NSX-T VM.

In FortiOS, the *Security Fabric > Automation* page shows the last trigger time.

<!-- page 5139 -->

**To configure an automation stitch to assign a security tag to NSX-T VMs in the CLI:**

**1.** Configure the NSX SDN connector:

```
config system sdn-connector
    edit "nsx_t25"
        set type nsx
        set server "172.18.64.205"
        set username "admin"
        set password xxxxxxxxxxxx
        set vcenter-server "172.18.64.201"
        set vcenter-username "administrator@vsphere.local"
        set vcenter-password xxxxxxxxxxxx
    next
end
```

**2.** Configure the automation stitch:

```
config system automation-trigger
    edit "auto_webhook"
        set trigger-type event-based
        set event-type incoming-webhook
    next
end
config system automation-action
    edit "auto_webhook_quarantine-nsx"
        set action-type quarantine-nsx
        set security-tag "automation_tag"
        set sdn-connector "nsx_t25"
    next
end
config system automation-stitch
    edit "auto_webhook"
        set trigger "auto_webhook"
        config actions
            edit 1
                set action "auto_webhook_quarantine-nsx"
                set required enable
            next
        end
    next
end
```

<!-- page 5140 -->
**3.** In NSX-T, create a cURL request to trigger the automation stitch on the FortiGate:

```
root@pc56:/home# curl -k -X POST -H 'Authorization: Bearer 3fdxNG08mgNg0fh4NQ51g1NQ1QHcxx' --
data '{ "srcip": "10.1.30.242"}' https://172.16.116.230/api/v2/monitor/system/automation-
stitch/webhook/auto_webhook
{
  "http_method":"POST",
  "status":"success",
  "http_status":200,
  "serial":"FGVM08TM20000000",
  "version":"v6.4.0",
  "build":1608
}
```

**To verify the automation stitch is triggered and the action is executed:**

```
# diagnose test application autod 2
csf: enabled root:yes
version:1586883541 sync time:Tue Apr 14 11:04:05 2020
total stitches activated: 1
stitch: auto_webhook
destinations: all
trigger: auto_webhook
(id:15)service=auto_webhook
local hit: 1 relayed to: 0 relayed from: 0
actions:
auto_webhook_quarantine-nsx type:quarantine-nsx interval:0
security tag:automation_tag
sdn connector:
nsx_t25;
```

### Replacement messages for email alerts

Automation stitches with an Email action can leverage the formatting options provided by replacement messages to create branded email alerts.

You can enable a replacement message and edit the message body or select a customized replacement message group when you configure the automation action. When the automation stitch is triggered, the FortiGate will send the email with the defined replacement message.

<!-- page 5141 -->

In this example, a Security Rating report triggers an Email notification action. The email uses a customized replacement message group.

**To configure the replacement message group in the GUI:**

**1.** Go to *System > Replacement Message Groups* and click *Create New*. **2.** Enter the following:

| **Name** | group-sec1 |
|---|---|
| **Group Type** | Security |

**3.** Click *OK*. **4.** Select the group in the list and click *Edit*. **5.** Select *Automation Alert Email* and click *Edit*.

**6.** Edit the HTML code as needed, then click *Save*.

**To configure the email action in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name. **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Select *Any Security Rating Notification*. **c.** Click *Apply*. **4.** Configure the Email notification action:

<!-- page 5142 -->

**a.** Click *Add Action*. **b.** Click *Create* and select *Email*. **c.** Enter the following:

| **Name** | email-group1 |
|---|---|
| **To** | Enter an email address |
| **Subject** | CSF stitch alert group1 |
| **Replacement message** | Enable |
| **Customize messages** | Enable and select group-sec1 from the dropdown |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Click *OK*. **6.** Right-click the automation stitch, and click *Test Automation Stitch*. After the Security Rating report is finished, the automation is triggered, and the email is delivered with the customized replacement message in the email body.

<!-- page 5143 -->

**To configure the replacement message group in the CLI:**

```
config system replacemsg-group
    edit "group-sec1"
        set comment ""
        set group-type utm
        config automation
            edit "automation-email"
                set buffer "...<h1> Security Fabric Automation rating trigger </h1>..."
                ...
            next
        end
    next
end
```

**To configure the email action in the CLI:**

**1.** Configure the automation trigger:

```
config system automation-trigger
    edit "Any Security Rating Notification"
        set event-type security-rating-summary
        set report-type any
    next
end
```

**2.** Configure the automation action:

```
config system automation-action
    edit "email-group1"
        set action-type email
        set email-to "admin@fortinet.com"
        set email-subject "CSF stitch alert group1"
        set replacement-message enable
        set replacemsg-group "group-sec1"
    next
end
```

**3.** Configure the automation stitch:

```
config system automation-stitch
    edit "auto_rating"
        set trigger "Any Security Rating Notification"
        config actions
            edit 1
                set action "email-group1"
                set required enable
            next
        end
    next
end
```

**4.** To view the automation stitch information after it is triggered:

<!-- page 5144 -->

```
# diagnose test application autod 3
stitch: auto_rating
        local hit: 1 relayed to: 0 relayed from: 0
        last trigger:Tue Mar 16 15:11:29 2021
        last relay:
        actions:
                email-group1:
                        done: 1 relayed to: 0 relayed from: 0
                        last trigger:Tue Mar 16 15:11:29 2021
                        last relay:
logid2stitch mapping:
id:52000
          local hit: 1 relayed hits: 0
        auto_rating
```

### Slack Notification action

To configure an automation stitch with a Slack Notification action, you first need to configure an incoming webhook in Slack. Then you can enter the webhook URL when you configure the Slack Notification action.

This example uses the default Any Security Rating Notification trigger in the automation stitch with two Slack Notification actions with different notification messages. One message is a custom message, and the other is for the Security Rating Summary log with a 90 second delay.

**To create an Incoming Webhook in Slack:**

**1.** Go to the Slack website, and create a workspace. **2.** Create a Slack application for the workspace.

**3.** Add an Incoming Webhook to a channel in the workspace (see Sending messages using Incoming Webhooks for more details). **4.** Activate the Incoming Webhook, and copy the *Webhook URL* to the clipboard.

<!-- page 5145 -->

**To configure an automation stitch with Slack Notification actions in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name. **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Select *Any Security Rating Notification*. **c.** Click *Apply*. **4.** Configure the first Slack Notification action: **a.** Click *Add Action*. **b.** Click *Create* and select *Slack Notification*. **c.** Enter the following:

| **Name** | slack1 |
|---|---|
| **URL** | Paste the webhook URL from the clipboard |
| **Message** | Text |
| **Message text** | This is test for slack notification. |

<!-- page 5146 -->

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Configure the second Slack Notification action: **a.** Click *Add Action*. **b.** Click *Create* and select *Slack Notification*. **c.** Enter the following:

| **Name** | slack2 |
|---|---|
| **URL** | Paste the webhook URL from the clipboard |
| **Message** | Text |
| **Message text** | %%log%% |

<!-- page 5147 -->

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **f.** Click the *Add delay* located between both actions. Enter *90* and click *OK*.

**6.** Click *OK*. **7.** Trigger the automation stitch: **a.** Right-click the automation stitch and select *Test Automation Stitch*. After the Security Rating report is finished, the automation is triggered and an event log is created by the FortiGate. The two notifications are sent to the Slack channel.

<!-- page 5148 -->

**To configure an automation stitch with Slack Notification actions in the CLI:**

**1.** Configure the automation trigger:

```
config system automation-trigger
    edit "Any Security Rating Notification"
        set event-type security-rating-summary
        set report-type any
    next
end
```

**2.** Configure the automation actions:

```
config system automation-action
    edit "slack1"
        set action-type slack-notification
        set message "This is test for slack notification."
        set uri "hooks.slack.com/services/xxxxxxxxx/xxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxx"
    next
    edit "slack2"
        set action-type slack-notification
        set uri "hooks.slack.com/services/xxxxxxxxx/xxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxx"
    next
end
```

**3.** Configure the automation stitch:

```
config system automation-stitch
    edit "auto_rating"
        set trigger "Any Security Rating Notification"
        config actions
            edit 1
                set action "slack1"
                set required enable
            next
            edit 2
                set action "slack2"
                set delay 90
                set required enable
            next
        end
    next
end
```

<!-- page 5149 -->
**4.** Verify that the automation action was triggered:

```
# diagnose test application autod 3
stitch: auto-rating
    local hit: 1 relayed to: 0 relayed from: 0
    last trigger:Wed Feb 05 11:10:23 2020
    last relay:
    actions:
        slack1:
            done: 1 relayed to: 0 relayed from: 0
            last trigger:Wed Feb 11:10:23 2020
            last relay:
        slack2:
            done: 1 relayed to: 0 relayed from: 0
            last trigger:Wed Feb 05 11:10:23 2020
            last relay:
```

### Microsoft Teams Notification action

Microsoft Teams Notification actions can be configured to send notifications to channels in Microsoft Teams. To trigger the notifications, you need to create a webhook workflow in Microsoft Teams using the Workflows app, then configure the automation stitch with the generated webhook URL.

Microsoft Teams no longer supports Incoming Webhook connectors. Use the Workflows app to create a webhook instead.

In the following example, you will configure an automation stitch with the default Any Security Rating Notification trigger and two Microsoft Teams Notification actions with different notification messages. One message is for the Security Rating Summary log, and the other is a custom message with a ten second delay.

**To create a webhook workflow in Microsoft Teams:**

**1.** In Microsoft Teams, go to the target channel and click the *...* (*More options*) icon, then select *Workflows*. **2.** In the Workflows search bar, type *webhook alerts*. **3.** Select *Send webhook alerts to a channel* from the results.

<!-- page 5150 -->

**4.** Configure the workflow parameters:

- *Team the channel is in*: select the team that contains your target channel.

- *Channel*: select the target channel.

**5.** Click *Save*. **6.** On the confirmation page, click *Copy webhook link* and save the URL.

<!-- page 5151 -->

**To configure an automation stitch with Microsoft Teams Notification actions in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name. **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Select *Any Security Rating Notification*. **c.** Click *Apply*. **4.** Configure the first Microsoft Teams Notification action: **a.** Click *Add Action*. **b.** Click *Create* and select *Microsoft Teams Notification*. **c.** Enter the following:

| Name | teams_1 |
|---|---|
| URL | Paste the webhook URL copied from the Workflows app |
| Message | Text |
| Message text | %%log%% |

<!-- page 5152 -->

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Configure the second Microsoft Teams Notification action: **a.** Click *Add Action*. **b.** Click *Create* and select *Microsoft Teams Notification*. **c.** Enter the following:

| Name | teams_2 |
|---|---|
| URL | Paste the webhook URL copied from the Workflows app |
| Message | Text |
| Message text | This is for test. |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **f.** Click the *Add delay* located between both actions. Enter *10* and click *OK*.

<!-- page 5153 -->

**g.** Click *OK*. **6.** Trigger the automation stitch: **a.** Right-click the automation stitch and select *Test Automation Stitch*. After the Security Rating report is finished, the automation is triggered and an event log is created by the FortiGate. The two notifications are sent to the Microsoft Teams channel.

<!-- page 5154 -->

**To configure an automation stitch with Microsoft Teams Notification actions in the CLI:**

**1.** Configure the automation trigger:

```
config system automation-trigger
       edit "Any Security Rating Notification"
           set event-type security-rating-summary
           set report-type any
       next
   end
```

**2.** Configure the automation actions:

```
config system automation-action
       edit "teams_1"
           set action-type microsoft-teams-notification
           set message "%%log%%"
           set uri "<webhook-url-from-teams-workflows>"
       next
       edit "teams_2"
           set action-type microsoft-teams-notification
           set message "This is for test."
           set uri "<webhook-url-from-teams-workflows>"
       next
   end
```

**3.** Configure the automation stitch:

```
config system automation-stitch
       edit "Teams_action"
           set trigger "Any Security Rating Notification"
           config actions
               edit 1
                   set action "teams_1"
                   set required enable
               next
               edit 2
                   set action "teams_2"
                   set delay 10
                   set required enable
               next
           end
       next
   end
```

**4.** Verify that the automation action was triggered:

```
# diagnose test application autod 3
   stitch: Teams_action
       local hit: 2 relayed to: 0 relayed from: 0
       last trigger:Wed Jul 15 15:30:35 2026
       last relay:
       actions:
           teams_1:
           done: 2 relayed to: 0 relayed from: 0
               last trigger:Wed Jul 15 15:30:35 2026
               last relay:
           teams_2:
           done: 2 relayed to: 0 relayed from: 0
               last trigger:Wed Jul 15 15:30:35 2026
               last relay:
```

<!-- page 5155 -->
### AWS Lambda action

AWS Lambda functions can be called when an automation stitch is triggered. This example uses the default Any Security Rating Notification trigger in the automation stitch.

**To configure an AWS Lambda function automation stitch in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name. **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Select *Any Security Rating Notification*. **c.** Click *Apply*. **4.** Configure the AWS Lambda function action: **a.** Click *Add Action*. **b.** Click *Create* and select *AWS Lambda*. **c.** Enter the following:

| **Name** | aws-action-1 |
|---|---|
| **URL** | Enter the request API URI |
| **API key** | Enter the API key |
| **HTTP header** | header2 : header2_value |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Click *OK*.

**To configure an AWS Lambda function automation stitch in the CLI:**

**1.** Create the automation trigger:

```
config system automation-trigger
    edit "Any Security Rating Notification"
        set event-type security-rating-summary
        set report-type any
    next
end
```

<!-- page 5156 -->
**2.** Create the automation action:

```
config system automation-action
    edit "aws-action-1"
        set action-type aws-lambda
        set aws-api-key *************
        set uri "0100000000.execute-api.us-east-2.amazonaws.com/default/xxxxx-autobatoon-XXX-
lambdaXXX"
        config http-headers
            edit 1
                set key "header2"
                set value "header2_value"
            next
        end
    next
end
```

**3.** Create the automation stitch:

```
config system automation-stitch
    edit "auto-aws"
        set trigger "Any Security Rating Notification"
        config actions
            edit 1
                set action "aws-action-1"
                set required enable
            next
        end
    next
end
```

When the automation stitch is triggered, the *Security Fabric > Automation* page shows the stitch trigger time. In AWS, the log shows that the function was called, executed, and finished.

### Azure Function action

Azure functions can be called when an automation stitch is triggered. This example uses the default Any Security Rating Notification trigger in the automation stitch.

**To configure an Azure function automation stitch in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name. **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Select *Any Security Rating Notification*. **c.** Click *Apply*. **4.** Configure the Azure Function action: **a.** Click *Add Action*. **b.** Click *Create* and select *Azure Function*.

<!-- page 5157 -->

**c.** Enter the following:

| **Name** | azure_function |
|---|---|
| **URL** | Enter the request API URI |
| **Authorization** | Function |
| **API key** | Enter the API key |
| **HTTP header** | header1 : value1 |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Click *OK*.

**To configure an Azure function automation stitch in the CLI:**

**1.** Create an automation trigger:

```
config system automation-trigger
    edit "Any Security Rating Notification"
        set event-type security-rating-summary
        set report-type any
    next
end
```

**2.** Create an automation action:

```
config system automation-action
    edit "azure_function"
        set action-type azure-function
        set azure-function-authorization function
        set azure-api-key **********
        set uri "xxxxx00-no-delete-xxxx.azurewebsites.net/api/headersResponse"
        config http-headers
            edit 1
                set key "header1"
                set value "value1"
            next
        end
    next
end
```

**3.** Create the automation stitch:

```
config system automation-stitch
    edit "auto-azure"
        set trigger "Any Security Rating Notification"
        config actions
            edit 1
                set action "azure_function"
                set required enable
            next
        end
    next
end
```

<!-- page 5158 -->
When the automation stitch is triggered, the *Security Fabric > Automation* page shows the stitch trigger time. In Azure, the function log shows that the function was called, executed, and finished:

### Google Cloud Function action

Google Cloud functions can be called when an automation stitch is triggered. This example uses the default Any Security Rating Notification trigger in the automation stitch.

**To configure a Google Cloud function automation stitch in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name. **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Select *Any Security Rating Notification*. **c.** Click *Apply*. **4.** Configure the Google Cloud Function action: **a.** Click *Add Action*. **b.** Click *Create* and select *Google Cloud Function*. **c.** Enter the following:

| **Name** | google-echo |
|---|---|
| **URL** | Enter the request API URI |
| **HTTP header** | echo-header : echo-value |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*.

<!-- page 5159 -->

**5.** Click *OK*.

**To configure a Google Cloud function automation stitch in the CLI:**

**1.** Create an automation trigger:

```
config system automation-trigger
    edit "Any Security Rating Notification"
        set event-type security-rating-summary
        set report-type any
    next
end
```

**2.** Create an automation action:

```
config system automation-action
    edit "google-echo"
        set action-type google-cloud-function
        set uri "us-central1-xxx-xxxxxxx-000-000000.cloudfunctions.net/xxxx-echo"
        config http-headers
            edit 1
                set key "echo-header"
                set value "echo-value"
            next
        end
    next
end
```

**3.** Create the automation stitch:

```
config system automation-stitch
    edit "auto-google1"
        set trigger "Any Security Rating Notification"
        config actions
            edit 1
                set action "google-echo"
                set required enable
            next
        end
    next
end
```

When the automation stitch is triggered, the *Security Fabric > Automation* page shows the stitch trigger time. In Google Cloud, go to *Logs* to see the function log showing that the configured function was called, executed, and finished:

<!-- page 5160 -->

### AliCloud Function action

AliCloud functions can be called when an automation stitch is triggered. This example uses the default Any Security Rating Notification trigger in the automation stitch.

**To configure an AliCloud function automation stitch in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name. **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Select *Any Security Rating Notification*. **c.** Click *Apply*. **4.** Configure the AliCloud Function action: **a.** Click *Add Action*. **b.** Click *Create* and select *AliCloud Function*. **c.** Enter the following:

| **Name** | Ali-Action-1 |
|---|---|
| **URL** | Enter the request API URI |
| **Authorization** | Function |
| **AccessKey ID** | Enter the access key ID |
| **AccessKey Secret** | Enter the access key secret |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Click *OK*.

<!-- page 5161 -->

**To configure an AliCloud function automation stitch in the CLI:**

**1.** Create an automation trigger:

```
config system automation-trigger
    edit "Any Security Rating Notification"
        set event-type security-rating-summary
        set report-type any
    next
end
```

**2.** Create an automation action:

```
config system automation-action
    edit "Ali-Action-1"
        set action-type alicloud-function
        set alicloud-function-authorization function
        set alicloud-access-key-id "XXXXXxXXXXxxxxxx"
        set alicloud-access-key-secret xxxxxx
        set uri "0000000000000000.us-east-1.fc.aliyuncs.com/2099-99-99/proxy/test-
function/echoBodyAuth/"
    next
end
```

**3.** Create the automation stitch:

```
config system automation-stitch
    edit "auto-ali"
        set trigger "Any Security Rating Notification"
        config actions
            edit 1
                set action "Ali-Action-1"
                set required enable
            next
        end
    next
end
```

When the automation stitch is triggered, the *Security Fabric > Automation* page shows the stitch trigger time. In AliCloud, the function log shows that the function was called, executed, and finished:

<!-- page 5162 -->

### CLI script action

The CLI script action can run when an automation stitch is triggered. It executes a series of commands in the CLI, as defined by the administrator. The scripts commands can be entered manually, uploaded as a file, or recorded in the CLI console. The output of the script can be fed as a variable (`%%results%%`) into the next action in the stitch. This could then be sent as an email using the email action, for example.

The CLI script action utilizes the *auto-script* feature to perform the execution of the script commands. The output size of the auto-script feature controls the size of the output for the script execution (10MB by default). This output is read into a buffer for use by the automation stitch action, and that buffer is limited to 192K characters for the email action. This means that the total allowable limit for CLI script output that is used in an email action is 192K characters. The buffer sizes for other actions may vary, for example the buffer to use the results in a webhook action could be a different size.

```
config system automation-action
    edit <name>
        set action-type cli-script
        set minimum-interval <integer>
        set script <string>
        set output-size <integer>
        set timeout <integer>
        set execute-security-fabric {enable | disable}
        set accprofile <profile>
    next
end
```

| `minimum-interval <integer>` | Limit execution to no more than once in this interval, in seconds (0 - 2592000, 0 = no minimum, default = 0). |
|---|---|
| `script <string>` | The commands to be run by this CLI script action. |
| `output-size <integer>` | Set the size to limit the script output, in megabytes (1 - 1024, default = 10). |
| `timeout <integer>` | Set the maximum running time for this script, in seconds (0 - 300, 0 = no timeout, default = 0). |
| `execute-security-fabric` `{enable \| disable}` | Enable/disable execution of CLI script on all or only one FortiGate unit in the Security Fabric. • `enable`: the action will run on all fabric devices. • `disable` (default): the action will run only on the device where the action was triggered. |
| `accprofile <profile>` | Access profile for CLI script action to access FortiGate features. |

<!-- page 5163 -->

Certain diagnostic commands may not function as expected with CLI scripts and result in no output. For example, when used in a CLI script, the diagnostic command `dia test application dnsproxy` `6` fails to produce any output because the cli-script feature does not support `daemon message()` prints.

Execute on Security Fabric (execute-security-fabric enable) can be used in a way where an event triggered on a device causes all devices to take the same action. Some actions, such as `execute backup config ftp`, when taken on multiple devices could cause an overwrite on the FTP server when multiple devices run the same action at the same time.

### Example

In this example, the script sets the idle timeout value to 479 minutes, and sends an email with the script output.

**To configure a stitch with a CLI script action in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name (*auto-cli-1*). **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Select *Any Security Rating Notification*. **c.** Click *Apply*. **4.** Configure the CLI Script action: **a.** Click *Add Action*. **b.** Click *Create* and select *CLI Script*. **c.** Enter the following:

| **Name** | admintimeout |
|---|---|
| **Script** | `config system global` `set admintimeout 479` `end` |
|  | Alternatively, click *Upload* to upload a file, or click *>_Record in CLI* *console* and enter the CLI commands. |
| **Administrator profile** | Select a profile |

<!-- page 5164 -->

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Configure the Email notification action: **a.** Click *Add Action*. **b.** Click *Create* and select *Email*. **c.** Enter the following:

| **Name** | auto-cli-1_email |
|---|---|
| **To** | Enter an email address |
| **Subject** | CSF stitch alert |
| **Body** | %%results%% |

<!-- page 5165 -->

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **6.** Click *OK*.

**To configure a stitch with a CLI script action in the CLI:**

**1.** Create the automation trigger:

```
config system automation-trigger
    edit "Any Security Rating Notification"
        set event-type security-rating-summary
        set report-type any
    next
end
```

**2.** Create the automation actions:

```
config system automation-action
    edit "admintimeout"
        set action-type cli-script
        set script "config system global
            set admintimeout 479
            end"
        set output-size 10
        set timeout 0
        set accprofile "super_admin"
    next
    edit "auto-cli-1_email"
        set action-type email
        set email-to "admin@fortinet.com"
        set email-subject "CSF stitch alert"
        set message "%%results%%"
    next
end
```

<!-- page 5166 -->
**3.** Create the automation stitch:

```
config system automation-stitch
    edit "auto-cli-1"
        set trigger "Any Security Rating Notification"
        config actions
            edit 1
                set action "admintimeout"
                set required enable
            next
            edit 2
                set action "auto-cli-1_email"
                set required enable
            next
        end
    next
end
```

**Sample email**

The email sent by the action will look similar to the following:

### Execute a CLI script based on memory and CPU thresholds

Automation stitches can be created to run a CLI script and send an email message when memory or CPU usage exceeds specified thresholds.

CLI script action output that exceeds 64KB is sent as an attachment in the next email action.

**To define memory and CPU usage thresholds:**

```
config system global
    set cpu-use-threshold <percent>
    set memory-use-threshold-extreme <percent>
    set memory-use-threshold-green <percent>
    set memory-use-threshold-red <percent>
end
```

Where:

<!-- page 5167 -->

| `cpu-use-threshold` | Threshold at which CPU usage is reported, in percent of total possible CPU utilization (default = 90). |
|---|---|
| `memory-use-threshold-extreme` | Threshold at which memory usage is considered extreme, and new sessions are dropped, in percent of total RAM (default = 95). |
| `memory-use-threshold-green` | Threshold at which memory usage forces the FortiGate to exit conserve mode, in percent of total RAM (default = 82). |
| `memory-use-threshold-red` | Threshold at which memory usage forces the FortiGate to enter conserve mode, in percent of total RAM (default = 88). |

### Configuring a high memory usage stitch

In this example, an automation stitch is created that runs a CLI script to collect debug information, and then email the results of the script to a specified email address when the memory usage causes the FortiGate to enter conserve mode.

**To create an automation stitch for high memory usage in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name (*auto_high_memory*). **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Select *Conserve Mode*. **c.** Click *Apply*. **4.** Configure the CLI Script action: **a.** Click *Add Action*. **b.** Click *Create* and select *CLI Script*. **c.** Enter the following:

| **Name** | high_memory_debug |
|---|---|
| **Script** | `diagnose sys top 5 20 3` `diagnose sys session full-stat` `get system performance status` `diagnose sys session full-stat` `diagnose hardware sysinfo shm` `diagnose hardware sysinfo memory` |
| **Administrator profile** | Select a profile |

<!-- page 5168 -->

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Configure the Email notification action: **a.** Click *Add Action*. **b.** Click *Create* and select *Email*. **c.** Enter the following:

| **Name** | auto_high_memory_email |
|---|---|
| **To** | Enter an email address |
| **Subject** | CSF stitch alert: high_memory |
| **Body** | %%results%% |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **6.** Click *OK*.

**To create an automation stitch for high memory usage in the CLI:**

**1.** Create the automation trigger:

```
config system automation-trigger
    edit "Conserve Mode"
        set event-type low-memory
    next
end
```

**2.** Create the automation actions:

```
config system automation-action
    edit "high_memory_debug"
        set action-type cli-script
        set script "diagnose sys top 5 20 3
diagnose sys session full-stat
get system performance status
diagnose sys session full-stat
diagnose hardware sysinfo shm
diagnose hardware sysinfo memory"
        set output-size 10
        set timeout 0
        set accprofile "super_admin"
    next
    edit "auto_high_memory_email"
        set action-type email
        set email-to "person@fortinet.com"
        set email-subject "CSF stitch alert: high_memory"
        set message "%%results%%"
    next
end
```

<!-- page 5169 -->
**3.** Create the automation stitch:

```
config system automation-stitch
    edit "auto_high_memory"
        set trigger "Conserve Mode"
        config actions
            edit 1
                set action "high_memory_debug"
                set required enable
            next
            edit 2
                set action "auto_high_memory_email"
                set required enable
            next
        end
    next
end
```

**Results**

When the FortiGate enters conserve mode due to the `memory-use-threshold-red` being exceeded, the GUI displays a notice, and the *auto_high_memory* automation stitch is triggered. This causes the CLI script to run and the script results are emailed to the specified address.

<!-- page 5170 -->

Here is sample text from the email message:

```
CSF stitch alert: high_memory
DoNotReply@fortinet-notifications.com
Tue 05/16/2023 5:34 PM
########## script name: autod.0 ##########
========== #1, 2023-05-16 17:34:17 ==========
Client_Fgt $  diagnose sys top 5 20 3
Run Time:
           0 days, 0 hours and 0 minutes 61U, 0N, 6S, 33I, 0WA, 0HI, 0SI, 0ST; 1356T, 129F
       ipshelper
                     2601
                               S <
                                      61.6
                                               8.0
                                                     0
       ipsengine
                     2745
                               S <
                                       4.9
                                               8.5
                                                     0
         cmdbsvr
                     2528
                               S N
                                       0.0
                                               7.9
                                                     0
         cmdbsvr
                     2529
                               S
                                       0.0
                                               5.0
                                                     0
       scanunitd
                     2610
                               S <
                                       0.0
                                               3.8
                                                     0
         miglogd
                     2603
                               S
                                       0.0
                                               3.6
                                                     0
          cw_acd
                     2634
                               S
                                       0.0
                                               3.4
                                                     0
            node
                     2574
                               S
                                       0.0
                                               3.3
                                                     0
       forticron
                     2584
                               S
                                       0.0
                                               2.9
                                                     0
         miglogd
                     2693
                               S
                                       0.0
                                               2.8
                                                     0
         reportd
                     2604
                               S
                                       0.0
                                               2.5
                                                     0
          httpsd
                     2573
                               S
                                       0.0
                                               2.4
                                                     0
...
```

### Configuring a high CPU usage stitch

Similar to the previous example, an automation stitch can be created that runs a CLI script to collect debug information, and then email the results of the script to a specified email address when CPU usage threshold is exceeded (High CPU trigger).

The following commands are recommended for collecting debug information, but they are not the only options. Other commands can be used.

```
diagnose sys cmdb info
diagnose sys vd list | grep fib
diagnose sys top 5 20 2
diagnose sys session full-stat
diagnose sys session list | grep "\<dirty\>" –c
get system performance status
diagnose sys session full-stat
diagnose hardware sysinfo memory
diagnose sys cmdb info
diagnose sys vd list | grep fib
```

<!-- page 5171 -->
### Webhook action

The webhook automation stitch action makes HTTP and HTTPS requests to a specified server, with custom headers, bodies, ports, and methods. It can be used to leverage the ubiquity of HTML requests and APIs to integrate with other tools.

The URI and HTTP body can use parameters from logs or previous action results. Wrapping the parameter with %% will replace the expression with the JSON value for the parameter, for example: *%%results.source%%* is the source property from the previous action.

In this example, a specific log message (failed administrator log in attempt) triggers the FortiGate to send the contents of the log to a server. The server responds with a generic reply. This example assumes that the server is already configured and able to communicate with the FortiGate.

**To configure the webhook automation stitch in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name (*badLogin*). **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Click *Create* and select *FortiOS Event Log*. **c.** Enter the following:

| **Name** | badLogin |
|---|---|
| **Event** | Admin login failed |

**d.** Click *OK*. **e.** Select the trigger in the list and click *Apply*. **4.** Configure the automation stitch action: **a.** Click *Add Action*. **b.** Click *Create* and select *Webhook*. **c.** Enter the following:

| **Name** | Send Log To Server |
|---|---|
| **Protocol** | HTTP |
| **URL** | 172.16.200.44 |
| **Custom port** | Enable and enter 80 |
| **Method** | POST |
| **HTTP body** | %%log%% |
| **HTTP header** | Header : 1st Action |

<!-- page 5172 -->

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Click *OK*.

**To configure the webhook automation stitch in the CLI:**

**1.** Create an automation trigger:

```
config system automation-trigger
    edit "badLogin"
        set event-type event-log
        set logid 32002
    next
end
```

**2.** Create the automation action:

```
config system automation-action
    edit "Send Log To Server"
        set action-type webhook
        set uri "172.16.200.44"
        set http-body "%%log%%"
        set port 80
        config http-headers
            edit 1
                set key "Header"
                set value "1st Action"
            next
        end
    next
end
```

<!-- page 5173 -->
**3.** Create the automation stitch:

```
config system automation-stitch
    edit "badLogin"
        set trigger "badLogin"
        config actions
            edit 1
                set action "Send Log To Server"
                set required enable
            next
        end
    next
end
```

**To test the automation stitch:**

**1.** Attempt to log in to the FortiGate with an incorrect username or password. **2.** On the server, check the log to see that its contents were sent by the FortiGate.

The body content is replaced with the log from the trigger. **3.** On the FortiGate, go to *Log & Report > System Events* to confirm that the stitch was activated. **4.** Go to *Security Fabric > Automation* to see the last time that the stitch was triggered.

### Diagnose commands

**To enable log dumping:**

```
  # diagnose test application autod 1
  autod dumped total:1 logs, num of logids:1
  autod log dumping is enabled
  vdom:root(0) logid:32002 len:408 log:
  date=2019-05-30 time=17:41:03 logid="0100032002" type="event" subtype="system" level="alert"
  vd="root" eventtime=1559263263858888451 tz="-0700" logdesc="Admin login failed" sn="0"
  user="admin" ui="http(10.6.30.254)" method="http" srcip=10.6.30.254 dstip=10.6.30.5 action="login"
  status="failed" reason="passwd_invalid" msg="Administrator admin login failed from http
  (10.6.30.254) because of invalid password"
  autod log dumping is disabled
  autod logs dumping summary:
         logid:32002 count:1
autod dumped total:1 logs, num of logids:1
```

<!-- page 5174 -->
**To show the automation settings:**

```
# diagnose test application autod 2
csf: enabled
               root:yes
total stitches activated: 2
stitch: badLogin
       destinations: all
       trigger: badLogin
       local hit: 6 relayed to: 6 relayed from: 6
       actions:
               Send Log To Server type:webhook interval:0
                       delay:0 required:no
                       proto:0 method:0 port:80
                       uri: 172.16.200.44
                       http body: %%log%%
                       headers:
                       0. Header:1st Action
```

**To show the automation statistics:**

```
# diagnose test application autod 3
stitch: badLogin
       local hit: 1 relayed to: 1 relayed from: 1
       last trigger:Wed Jul 10 12:14:14 2019
       last relay:Wed Jul 10 12:14:14 2019
       actions:
               Send Log To Server:
                       done: 1 relayed to: 1 relayed from: 1
                       last trigger:Wed Jul 10 12:14:14 2019
                       last relay:Wed Jul 10 12:14:14 2019
logid2stitch mapping:
id:32002
          local hit: 3 relayed to: 3 relayed from: 3
       badLogin
action run cfg&stats:
total:55 cur:0 done:55 drop:0
       email:
               flags:10
               stats: total:4 cur:0 done:4 drop:0
       fortiexplorer-notification:
               flags:1
               stats: total:0 cur:0 done:0 drop:0
       alert:
               flags:0
               stats: total:0 cur:0 done:0 drop:0
       disable-ssid:
               flags:7
               stats: total:0 cur:0 done:0 drop:0
       quarantine:
               flags:7
               stats: total:0 cur:0 done:0 drop:0
       quarantine-forticlient:
               flags:4
               stats: total:0 cur:0 done:0 drop:0
       quarantine-nsx:
               flags:4
               stats: total:0 cur:0 done:0 drop:0
       ban-ip:
               flags:7
               stats: total:0 cur:0 done:0 drop:0
       aws-lambda:
               flags:11
               stats: total:21 cur:0 done:21 drop:0
       webhook:
               flags:11
               stats: total:6 cur:0 done:6 drop:0
       cli-script:
               flags:10
               stats: total:4 cur:0 done:4 drop:0
       azure-function:
               flags:11
               stats: total:0 cur:0 done:0 drop:0
       google-cloud-function:
               flags:11
               stats: total:0 cur:0 done:0 drop:0
       alicloud-function:
               flags:11
               stats: total:20 cur:0 done:20 drop:0
```

<!-- page 5175 -->
**To enable debug output and turn on automation debug messages for about 30 minutes:**

```
# diagnose debug enable
# diagnose debug application autod -1
__auto_generate_generic_curl_request()-358: Generating generic automation CURL request for action
(Send Log To Server).
__auto_generate_generic_curl_request()-406: Generic automation CURL request POST data for action
(Send Log To Server):
date=2019-05-30 time=16:44:43 logid="0100032002" type="event" subtype="system" level="alert"
vd="root" eventtime=1559259884209355090 tz="-0700" logdesc="Admin login failed" sn="0"
user="admin" ui="http(10.6.30.254)" method="http" srcip=10.6.30.254 dstip=10.6.30.5 action="login"
status="failed" reason="passwd_invalid" msg="Administrator admin login failed from http
(10.6.30.254) because of invalid password"
__auto_generic_curl_request_close()-512: Generic CURL request response body from
http://172.16.200.44:
{
  "userId": 1,
  "id": 1,
  "title": "Test Response",
  "body": "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
}
```

<!-- page 5176 -->
### Webhook action with Twilio for SMS text messages

The FortiGate automation stitch framework can be used to interact with third-party services with webhooks to perform various tasks. A webhook action to Twilio can be used to automate tasks that send alerts and information to administrators by SMS text messages.

This topic includes two examples where the FortiGate uses webhooks to trigger Twilio to send SMS text messages to an administrator.

- Example 1: using an SD-WAN health check to trigger a Twilio webhook action

- Example 2: using an incoming webhook to trigger a Twilio webhook action

### Prerequisites

- An active Twilio account with a virtual phone number that is able to send SMS text messages to the receiver in the desired region

- A valid Twilio Account SID and Auth token for sending SMS text messages

These examples assume that the Twilio account is already configured. For more information, see Creating or Updating Resources with the POST Method in the Twilio documentation.

### Example 1: using an SD-WAN health check to trigger a Twilio webhook action

In this example, an administrator wants to monitor the FortiGate’s SD-WAN health, particularly when a dead health check is reported. An automation stitch will trigger the alert based on an SD-WAN log event (log ID 0113022931, SD-WAN SLA information warning) and perform a webhook action to inform Twilio to send an SMS message.

**Sample SD-WAN log event**

```
date=2023-01-13 time=10:39:26 eventtime=1673635167489361827 tz="-0800" logid="0113022931"
type="event" subtype="sdwan" level="warning" vd="root" logdesc="SDWAN SLA information warning"
eventtype="Health Check" healthcheck="Google" interface="VLAN1101" probeproto="ping"
oldvalue="alive" newvalue="dead" msg="SD-WAN health-check member changed state."
```

<!-- page 5177 -->
**To configure the automation stitch in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name (*SD-WAN-HC-Down-SMS*). **3.** Configure the FortiOS event log trigger: **a.** Click *Add Trigger*. **b.** Click *Create* and select *FortiOS Event Log*. **c.** Enter the following:

| **Name** | *SD-WAN-HC-Down* |
|---|---|
| **Event** | *SDWAN SLA information warning* |
| **Field filter(s)** | Set *Field name* to *newvalue*. Set *Value* to *dead*. |

**d.** Click *OK*. **e.** Select the trigger in the list and click *Apply*. **4.** Configure the webhook action: **a.** Click *Add Action*. **b.** Click *Create* and select *Webhook*. **c.** Enter the following:

| **Name** | *Twilio-SMS-HC* |
|---|---|
| **Protocol** | *HTTPS* |
| **URL** | Enter the URL provided by Twilio for sending SMS messages using the POST method. The URL can be found in the cURL code sample in the following format: *https://api.twilio.com/2010-04-* *01/Accounts/<Twilio _Account_SID>/Messages.json*. |
| **Method** | *POST* |
| **HTTP body** | *Body=%%log%%&From=%2B1360x*******&To=%2B1604******** This string for the body text includes the SD-WAN log message, and the Twilio from and to phone numbers. |
| **HTTP header** | *Content-Type : application/x-www-form-urlencoded* *Authorization : Basic <Base64_encoded_authentication_code>* |

<!-- page 5178 -->

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Click *OK* to save the stitch.

**To configure the automation stitch in the CLI:**

**1.** Configure the automation trigger:

```
config system automation-trigger
    edit "SD-WAN-HC-Down"
        set event-type event-log
        set logid 22931
        config fields
            edit 1
                set name "newvalue"
                set value "dead"
            next
        end
    next
end
```

**2.** Configure the automation action:

```
config system automation-action
    edit "Twilio-SMS-HC"
        set action-type webhook
        set protocol https
        set uri "api.twilio.com/2010-04-
01/Accounts/**********************************/Messages.json"
        set http-body "Body=%%log%%&From=%2B1360*******&To=%2B1604*******"
        set port 443
        config http-headers
            edit 1
                set key "Content-Type"
                set value "application/x-www-form-urlencoded"
            next
            edit 2
                set key "Authorization"
                set value "Basic ************"
            next
        end
    next
end
```

<!-- page 5179 -->
**3.** Configure the automation stitch:

```
config system automation-stitch
    edit "SD-WAN-HC-Down-SMS"
        set trigger "SD-WAN-HC-Down"
        config actions
            edit 1
                set action "Twilio-SMS-HC"
                set required enable
            next
        end
    next
end
```

**Verification:**

**1.** Simulate an SD-WAN health check failure to trigger the automation stitch. **2.** Twilio sends an SMS message to the administrator.

**3.** Go to *Security Fabric > Automation* and locate the *SD-WAN-HC-Down-SMS* stitch. The *Trigger Count* value has increased by one.

<!-- page 5180 -->

**System log after the stitch was triggered:**

```
date=2023-01-13 time=10:51:47 eventtime=1673635907720476287 tz="-0800" logid="0100046600"
type="event" subtype="system" level="notice" vd="root" logdesc="Automation stitch triggered"
stitch="SD-WAN-HC-Down-SMS" trigger="SD-WAN-HC-Down" stitchaction="Twilio-SMS-HC" from="log"
msg="stitch:SD-WAN-HC-Down-SMS is triggered."
```

### Example 2: using an incoming webhook to trigger a Twilio webhook action

In this example, an administrator wants to trigger an automation stitch remotely to retrieve the device uptime with an SMS text message. An incoming webhook will be used to send an HTTP POST request to trigger the event to occur. Subsequently, the FortiGate performs a CLI action followed by a webhook action to inform Twilio to send an SMS text message.

A REST API administrator with write privileges must be configured to apply an API key to this incoming webhook. See REST API administrator on page 4174 for more information.

**To configure the automation stitch in the GUI:**

**1.** Go to *Security Fabric > Automation* and click *Create New*. **2.** Enter the stitch name (*Check-Uptime*). **3.** Configure the incoming webhook trigger: **a.** Click *Add Trigger*. **b.** Click *Create* and select *Incoming Webhook*. **c.** Enter the trigger name (*Check-Uptime-Webhook*). **d.** Click *OK*. **e.** Select the trigger in the list and click *Apply*. **4.** Configure the CLI script action: **a.** Click *Add Action*. **b.** Click *Create* and select *CLI Script*. **c.** Enter the following:

| **Name** | *Uptime* |
|---|---|
| **Script** | `get system performance status \| grep Uptime` |
| **Administrator profile** | Select a profile with REST API write privileges (*prof_admin*) |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Configure the webhook action:

<!-- page 5181 -->

**a.** Click *Add Action*. **b.** Click *Create* and select *Webhook*. **c.** Enter the following:

| **Name** | *Twilio-SMS-Uptime* |
|---|---|
| **Protocol** | *HTTPS* |
| **URL** | Enter the URL provided by Twilio for sending SMS messages using the POST method. The URL can be found in the cURL code sample in the following format: *https://api.twilio.com/2010-04-01/Accounts/<Twilio _* *Account_SID>/Messages.json*. |
| **Method** | *POST* |
| **HTTP body** | *Body=%%results%%&From=%2B1360x*******&To=%2B1604******** This string for the body text includes the results from the preceding CLI script action. |
| **HTTP header** | *Content-Type : application/x-www-form-urlencoded* *Authorization : Basic <Base64_encoded_authentication_code>* |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **6.** Click *OK* to save the stitch.

**To configure the automation stitch in the CLI:**

**1.** Configure the automation trigger:

```
config system automation-trigger
    edit "Check-Uptime-Webhook"
        set event-type incoming-webhook
    next
end
```

**2.** Configure the automation actions:

```
config system automation-action
    edit "Uptime"
        set action-type cli-script
        set script "get system performance status | grep Uptime"
        set accprofile "prof_admin"
    next
    edit "Twilio-SMS-Uptime"
        set action-type webhook
        set protocol https
        set uri "api.twilio.com/2010-04-
01/Accounts/**********************************/Messages.json"
        set http-body "Body=%%results%%&From=%2B1360*******&To=%2B1604*******"
        set port 443
        config http-headers
            edit 1
                set key "Content-Type"
                set value "application/x-www-form-urlencoded"
            next
            edit 2
                set key "Authorization"
                set value "Basic ************"
            next
        end
    next
end
```

<!-- page 5182 -->
**3.** Configure the automation stitch:

```
config system automation-stitch
    edit "Check-Uptime"
        set trigger "Check-Uptime-Webhook"
        config actions
            edit 1
                set action "Uptime"
                set required enable
            next
            edit 2
                set action "Twilio-SMS-Uptime"
                set required enable
            next
        end
    next
end
```

**Verification:**

**1.** From a command prompt, issue the sample cURL command as recommended by the Check-Uptime-Webhook incoming webhook:

```
>curl -k -X POST -H "Authorization: Bearer <API_token>" --data "{ 'srcip': '1.1.1.1',
'mac':'11:11:11:11:11:11', 'fctuid': '********************************'}"
https://x.x.x.x/api/v2/monitor/system/automation-stitch/webhook/Check-Uptime-Webhook
```

Response:

```
{
  "http_method":"POST",
  "status":"success",
  "http_status":200,
  "serial":"FGVM04TM20000000",
  "version":"v7.2.4",
  "build":1368
}
```

**2.** This triggers the automation stitch on the FortiGate to send a HTTP POST request to Twilio. In response, Twilio sends an SMS text message to the recipient.

<!-- page 5183 -->

**3.** From the Twilio dashboard, go to *Messaging > Overview* and verify the *Recent Messages* section to confirm that the SMS text message was delivered.

**To view automation stitch diagnostics:**

```
# diagnose debug enable
# diagnose debug application autod -1
2023-01-13 11:23:19 __action_cli_script_open()-180: cli script action:Uptime is called. svc
ctx:0x10b4d5c0
accprof:prof_admin script:
get system performance status | grep Uptime
2023-01-13 11:23:19 0: get system performance status | grep Uptime
2023-01-13 11:23:20 __cli_script_close()-115: cli script:
autod.569
 output:
########## script name: autod.569 ##########
========== #1, 2023-01-13 11:23:19 ==========
FGDocs $  get system performance status | grep Uptime
Uptime: 49 days,
                  2 hours,
                            14 minutes
2023-01-13 11:23:20 0: config system auto-script
2023-01-13 11:23:20 0: delete "autod.569"
2023-01-13 11:23:20 0: end
2023-01-13 11:23:20 __action_cli_script_close()-207: cli script action is done. script:
get system performance status | grep Uptime
output:
########## script name: autod.569 ##########
========== #1, 2023-01-13 11:23:19 ==========
FGDocs $  get system performance status | grep Uptime
Uptime: 49 days,
                  2 hours,
                            14 minutes
2023-01-13 11:23:20 auto_generate_generic_curl_request()-443: Generating generic automation CURL
request for action (Twilio-SMS-Uptime).
2023-01-13 11:23:20 auto_generate_generic_curl_request()-462: Formatting HTTP body with action
parameters.
2023-01-13 11:23:20 auto_generate_generic_curl_request()-495: Generic automation CURL request POST
data for action (Twilio-SMS-Uptime):
Body=########## script name: autod.569 ##########
========== #1, 2023-01-13 11:23:19 ==========
FGDocs $  get system performance status | grep Uptime
Uptime: 49 days,
                  2 hours,
                            14 minutes
&From=%2B1360*******&To=%2B1604*******
2023-01-13 11:23:20 auto_generate_generic_curl_request()-550: Generic automation CURL request Host
header: api.twilio.com
2023-01-13 11:23:20 auto_generate_generic_curl_request()-553: Adding 2 user defined headers
2023-01-13 11:23:23 auto_curl_perform()-114: Failed to send curl request. http status code: 201
```

<!-- page 5184 -->
Although the final line in this debug output shows `Failed to send curl request. http status code: 201`, the HTTP status code 201 indicates that the request was successful and a response code was created.

### Slack integration webhook

A webhook can be created to post messages and notifications to Slack.

In this example, a configuration change triggers the FortiGate to post a message to Slack.

**To create a webhook automation stitch for Slack integration in the GUI:**

**1.** Create an incoming webhook in Slack. See Sending messages using Incoming Webhooks for more information. **2.** Go to *Security Fabric > Automation* and click *Create New*. **3.** Enter the stitch name. **4.** Configure the trigger:

<!-- page 5185 -->

**a.** Click *Add Trigger*. **b.** Select *Configuration Change*. **c.** Click *Apply*. **5.** Configure the action: **a.** Click *Add Action*. **b.** Click *Create* and select *Webhook*. **c.** Enter the following:

| **Name** | send to Slack |
|---|---|
| **Protocol** | HTTPS |
| **URL** | Enter the incoming webhook URL created in Slack |
| **Custom port** | Enable and enter 443 |
| **Method** | POST |
| **HTTP body** | {\"channel\": \"#delivery\", \"username\": \"tleela\", \"text\": \"Configuration changed\", \"icon_emoji\": \":worried:\"} |
| **HTTP header** | Content-type : application/json |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **6.** Click *OK*.

**To create a webhook automation stitch for Slack integration in the CLI:**

**1.** Create an incoming webhook in Slack. See Sending messages using Incoming Webhooks for more information. **2.** Create the automation trigger:

<!-- page 5186 -->

```
config system automation-trigger
    edit "Configuration Change"
        set event-type config-change
    next
end
```

**3.** Create the automation action:

```
config system automation-action
    edit "send to Slack"
        set action-type webhook
        set protocol https
        set uri "hooks.slack.com/services/XXXXXXXX"
        set http-body "{\"channel\": \"#delivery\", \"username\": \"tleela\", \"text\":
\"Configuration changed\", \"icon_emoji\": \":worried:\"}"
        set port 443
        config http-headers
            edit 1
                set key "Content-type"
                set value "application/json"
            next
        end
    next
end
```

**4.** Create the automation stitch:

```
config system automation-stitch
    edit "Slack"
        set trigger "Configuration Change"
        config actions
            edit 1
                set action "send to Slack"
                set required enable
            next
        end
    next
end
```

### Microsoft Teams integration webhook

A webhook can be created to post messages and notifications to Microsoft Teams.

In this example, a configuration change triggers the FortiGate to post a message to Teams.

**To create a webhook automation stitch for Teams integration in the GUI:**

**1.** Create an incoming webhook in Teams. See Create an incoming webhook for information. **2.** Go to *Security Fabric > Automation* and click *Create New*. **3.** Enter the stitch name. **4.** Configure the trigger:

<!-- page 5187 -->

**a.** Click *Add Trigger*. **b.** Select *Configuration Change*. **c.** Click *Apply*. **5.** Configure the action: **a.** Click *Add Action*. **b.** Click *Create* and select *Webhook*. **c.** Enter the following:

| **Name** | send to Teams |
|---|---|
| **Protocol** | HTTPS |
| **URL** | Enter the incoming webhook URL created in Teams |
| **Custom port** | Enable and enter 443 |
| **Method** | POST |
| **HTTP body** | { \"text\": \"<message to send>\" } |
| **HTTP header** | Content-type : application/json |

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **6.** Click *OK*.

**To create a webhook automation stitch for Teams integration in the CLI:**

**1.** Create an incoming webhook in Teams. See Create an incoming webhook for information. **2.** Create the automation trigger:

<!-- page 5188 -->

```
config system automation-trigger
    edit "Configuration Change"
        set event-type config-change
    next
end
```

**3.** Create the automation action:

```
config system automation-action
    edit "send to Teams"
        set action-type webhook
        set protocol https
        set uri
"outlook.office.com/webhook/XXXXXXXXXXXX/IncomingWebhook/XXXXXXXXXXXX/XXXXXXXXXXXX"
        set http-body "{ \"text\": \"<message to send>\" }"
        set port 443
        config http-headers
            edit 1
                set key "Content-type"
                set value "application/json"
            next
        end
    next
end
```

**4.** Create the automation stitch:

```
config system automation-stitch
    edit "Teams"
        set trigger "Configuration Change"
        config actions
            edit 1
                set action "send to Teams"
                set required enable
            next
        end
    next
end
```

For information about more advanced messages that can be configured and sent to the Teams incoming webhook, see Sending messages to connectors and webhooks.

### System actions

The system actions can be used to back up the configuration of the FortiGate, reboot the FortiGate, or shut down the FortiGate.

These actions can occur even if the FortiGate is in conserve mode, and allows the automation stitch to bypass the CLI user confirmation prompts, which the CLI script action does not support.

<!-- page 5189 -->

```
config system automation-action
    edit "Backup Config Disk"
        set action-type system-actions
        set system-action backup-config
    next
    edit "Reboot FortiGate"
        set action-type system-actions
        set system-action reboot
    next
    edit "Shutdown FortiGate"
        set action-type system-actions
        set system-action shutdown
    next
end
```

### Example

In this example, an automation stitch is created that uses the Conserve Mode trigger, a Backup Config Disk action to back up the configuration to the FortiGate's disk (see Configuration backup and restore on page 4555 for more details), and then a Reboot FortiGate action. There is a 120-second delay between the two actions.

**To configure an automation stitch with system actions in the GUI:**

**1.** Go to *Security Fabric > Automation*, select the *Stitch* tab, and click *Create New*. **2.** Enter the name, *system-action-stitch*. **3.** Click *Add Trigger*. Select *Conserve Mode* and click *Apply*. **4.** Click *Add Action*. Select *Backup Config Disk* and click *Apply*. **5.** Click *Add Action*. Select *Reboot FortiGate* and click *Apply*. **6.** Click *Add delay* (between the actions). Enter *120* and click *OK*.

<!-- page 5190 -->

**7.** Click *OK*.

**To configure an automation stitch with system actions in the CLI:**

**1.** Configure the trigger:

```
config system automation-trigger
    edit "Conserve Mode"
        set event-type low-memory
    next
end
```

**2.** Configure the back up and reboot actions:

```
config system automation-action
    edit "Backup Config Disk"
        set description "Backup the configuration on disk."
        set action-type system-actions
        set system-action backup-config
    next
    edit "Reboot FortiGate"
        set description "Reboot this FortiGate unit."
        set action-type system-actions
        set system-action reboot
        set minimum-interval 300
    next
end
```

**3.** Configure the stitch:

<!-- page 5191 -->

```
config system automation-stitch
    edit "system-action-stitch"
        set trigger "Conserve Mode"
        config actions
            edit 1
                set action "Backup Config Disk"
                set required enable
            next
            edit 2
                set action "Reboot FortiGate"
                set delay 120
                set required enable
            next
        end
    next
end
```

**Verification**

When the FortiGate enters conserve mode due to low memory, the automation stitch will be triggered and it will back up the configuration to the FortiGate disk, then reboot the FortiGate.

**To confirm that the stitch was triggered in the GUI:**

**1.** Go to *Security Fabric > Automation* and select the *Stitch* tab. **2.** Verify the *Last Triggered* column.

**To confirm that the stitch was triggered in the CLI:**

```
  # diagnose test application autod 3
  alert mail log count: 0
  stitch: system-action-stitch
     local hit: 1 relayed to: 0 relayed from: 0
     last trigger:Thu Jun 23 11:31:25 2022
     last relay:
     actions:
         Backup Config Disk:
             done: 1 relayed to: 0 relayed from: 0
             last trigger:Thu Jun 23 11:31:25 2022
             last relay:
         Reboot FortiGate:
             done: 0 relayed to: 0 relayed from: 0
             last trigger:Thu Jun 23 11:31:25 2022
             last relay:
  logid to stitch mapping:
  id:22011
           local hit: 1 relayed hits: 0
     system-action-stitch
log category to stitch mapping:
```

<!-- page 5192 -->
**To locate the backed up configuration in the GUI:**

**1.** Click on the user name in the upper right-hand corner of the screen and select *Configuration > Revisions*. **2.** Click the *+* in the table to expand and view more details.

**To locate the backed up configuration in the CLI:**

```
# execute revision list config
Last Firmware Version: V0.0.0-build000-REL0
1
    2022-04-01 09:27:26
                           daemon_admin
                                             V7.2.0-build1157-REL0
                                                                       Automatic backup (upgrade)
2
    2022-06-20 13:41:02
                           daemon_admin
                                             V7.2.1-build1254-REL0
                                                                       Automatic backup (upgrade)
3
    2022-06-23 11:31:25
                           daemon_admin
                                             V7.2.1-build1254-REL0
                                                                       Autod backup config by
stitch: system-action-stitch
```
