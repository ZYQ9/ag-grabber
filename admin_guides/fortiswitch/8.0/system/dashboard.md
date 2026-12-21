---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "System"
title: "Dashboard"
pages: [13, 17]
---

# Dashboard

<!-- page 13 -->

<!-- page 14 -->

Go to System > Dashboard to see your FortiSwitch operational status and data for the last day and last week of the switchʼs CPU usage, RAM usage, temperature, bandwidth, and losses. The operation status reports on the following:

- Port information Hover your cursor over the port to see the link status, port speed, maximum transmission unit (MTU), number of packets sent, and number of packets received.

- Status of power supply units (PSUs) NOTE: The PSU status is shown only on FortiSwitch models with redundant PSUs.

- FortiLink status The FortiLink widget shows whether the FortiSwitch unit is managed by a FortiGate device.

- FortiLAN Cloud status Click FortiLAN Cloud to go to the System > FortiLAN Cloud page

- How long the switch has been running (uptime)

- Time of last backup Click Last Backup to go to the System > Config > Revisions page.

- Current CPU usage

- Current RAM usage

- Current temperature for FortiSwitch models that have temperature sensors

- Current power over Ethernet (PoE) usage (on FortiSwitch PoE models)

- The airflow direction (front to back or back to front) NOTE: The airflow direction is shown when there are variants of the same switch model of supported platforms. This information is also shown in the About This Switch dialog, which is available from the title bar dropdown menu.

## FortiLAN Cloud

Click FortiLAN Cloud to go to the System > FortiLAN Cloud page.

Select the Enable checkbox and then expand Advanced Settings to configure your FortiSwitch unit to be managed by FortiLAN Cloud.

<!-- page 15 -->

To switch to FortiLAN Cloud management:

1. On the FortiLAN Cloud page, select the Enable checkbox and then expand Advanced Settings. 2. Enter the domain name for FortiLAN Cloud. 3. Enter the port number used to connect to FortiLAN Cloud. 4. Enter the time in seconds allowed for domain name system (DNS) resolution. 5. Click Update to save your changes.

## CPU usage

The CPU Usage graphs show how much of the CPU is used by the FortiSwitch unit over a day and over a week. Hover your cursor over the graph to display the data for a specific day and time.

<!-- page 16 -->

## RAM usage

The RAM Usage graphs show how much of the RAM is used by the FortiSwitch unit over a day and over a week. Hover your cursor over the graph to display the data for a specific day and time.

## Temperature

The Temperature graphs show the printed circuit board (PCB) temperature over a day and over a week. Hover your cursor over the graph to display the data for a specific day and time.

If the FortiSwitch model has multiple temperature sensors, the temperature displayed is an average of the readings from all sensors.

## Bandwidth

The Bandwidth graphs show the inbound and outbound bandwidth for the entire FortiSwitch unit over a day and over a week. Hover your cursor over the graph to display the data for a specific day and time.

<!-- page 17 -->

## Losses

The Losses graphs show the inbound errors, outbound errors, inbound drops, and outbound drops for the entire FortiSwitch unit over a day and over a week. Hover your cursor over the graph to display the data for a specific day and time.
