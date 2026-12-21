---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "High Availability"
title: "Monitoring HA status"
pages: [1392, 1393]
---

# Monitoring HA status

<!-- page 1392 -->

Go to *System Settings > HA* to monitor the status of the FortiManager units in an HA cluster. The FortiManager HA status pane displays information about the role of each cluster unit, the HA status of the cluster, and the HA configuration of the cluster.

You can use the CLI command `get system ha` to display the same HA status information.

<!-- page 1393 -->

The following information is displayed:

| **Cluster Status** | The cluster status can be *Up* if this unit is received HA heartbeat packets from all of its configured peers. The cluster status will be *Down* if the cluster unit is not receiving HA heartbeat packets from one or more of its configured peers. |
|---|---|
| **Mode** | The role of the FortiManager unit in the cluster. The role can be: • *Primary*: for the primary unit. • *Secondary*: for the backup units. |
| **Module Data Synchronized** | The amount of data synchronized between this cluster unit and other cluster units. |
| **Pending Module Data** | The amount of data waiting to be synchronized between this cluster unit and other cluster units. |
