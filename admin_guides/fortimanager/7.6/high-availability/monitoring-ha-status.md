---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "High Availability"
title: "Monitoring HA status"
pages: [1238, 1239]
---

# Monitoring HA status

<!-- page 1238 -->

Go to *System Settings > HA* to monitor the status of the FortiManager units in an HA cluster. The FortiManager HA status pane displays information about the role of each cluster unit, the HA status of the cluster, and the HA configuration of the cluster.

The FortiManager GUI browser window title changes to indicate that the FortiManager unit is operating in HA mode. The following text is added to the title *HA (Group ID:* *<group_id>*). Where <group_id> is the HA Group ID.

You can use the CLI command `get system ha` to display the same HA status information.

The following information is displayed:

| **Cluster Status** | The cluster status can be *Up* if this unit is received HA heartbeat packets from all of its configured peers. The cluster status will be *Down* if the cluster unit is not receiving HA heartbeat packets from one or more of its configured peers. |
|---|---|
| **Mode** | The role of the FortiManager unit in the cluster. The role can be: • *Primary*: for the primary unit. • *Secondary*: for the backup units. |
| **Module Data Synchronized** | The amount of data synchronized between this cluster unit and other cluster units. |
| **Pending Module Data** | The amount of data waiting to be synchronized between this cluster unit and other cluster units. |

<!-- page 1239 -->
