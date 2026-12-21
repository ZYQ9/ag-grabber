---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "High Availability"
title: "Monitoring HA status"
pages: [678, 679]
---

# Monitoring HA status

<!-- page 678 -->

In *System Settings > HA*, the *Cluster Status* pane shows the HA status. This pane displays information about the role of each cluster unit, the HA status of the cluster, and the HA configuration of the cluster.

You can use the CLI command `diagnose ha status` to display the same HA status information.

The *Cluster Status* pane displays the following information:

| **Column** | **Description** |
|---|---|
| **Role** | Role of each cluster member. |
| **Serial Number** | Serial number of each cluster member. |
| **IP** | IP address of each cluster members including the host. |
| **Host Name** | Host name of the HA cluster. |
| **Uptime/Downtime** | Uptime or downtime of each cluster member. |
| **Initial Logs Sync** | Status of the initial logs synchronization. |
| **Configuration Sync** | Status of synchronizing configuration data. |
| **Message** | Status or error messages, if any. |

## If the primary unit fails

If the primary unit becomes unavailable, another unit in the cluster is selected as the primary unit using the following rules:

- All cluster units are assigned a priority from 1 – 120. The default priority is 100. If the primary unit becomes unavailable, an available unit with the highest priority is selected as the new primary unit. For example, a unit with a priority of 110 is selected over a unit with a priority of 100.

- If multiple units have the same priority, the unit whose primary IP address has the greatest value is selected as the new primary unit. For example, 123.45.67.124 is selected over 123.45.67.123.

After a secondary unit has been selected as the new primary in a failover scenario, new units can be added to the cluster and the old primary unit can rejoin when it is back online. The following rules apply in this scenario:

- If a new unit with *secondary* as the preferred role and a higher priority or a greater value IP address joins the cluster, the new unit does not replace (or preempt) the current primary unit. For example, when a new secondary unit is added to the cluster, it will not replace the current primary.

<!-- page 679 -->

- If a new unit with *primary* as the preferred role joins the cluster, it will replace (or preempt) the current primary unit. For example, when the old primary unit rejoins the cluster, it will replace the current primary unit. This is due to the preferred role in the HA configuration for the unit. When the preferred role is primary, `preempt` is automatically set in the keepalived config and `120` added to the keepalived priority, ensuring the unit can be selected as the primary for the cluster.
