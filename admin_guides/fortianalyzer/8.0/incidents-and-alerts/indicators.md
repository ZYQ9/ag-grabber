---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Incidents & Alerts"
title: "Indicators"
pages: [368, 377]
---

# Indicators

<!-- page 368 -->

The *Incidents & Alerts > Indicators* pane consolidates all detected indicators for centralized analysis. This streamlines threat evaluation and enables SOC analysts to take swift action to mitigate risks.

<!-- page 369 -->

## Managing indicators

Indicators can be found in *Incidents & Alerts > Indicators*. This pane contains a chart view and table view of the indicators.

There are four charts in the chart view:

- *Indicator Type*

- *Reputation*

- *Enrichment Status*

- *Block Status*

By default, all the charts are displayed. From the *Show Charts* dropdown, you can toggle which charts display. You can also toggle *Show Charts* to hide all charts, when needed.

Select a value in any of the charts to apply the filter to all charts and the table view. To remove the filter, click the chart title.

The following actions are available in the toolbar:

| **Action** | **Description** |
|---|---|
| **Create New** | Create a new indicator. Once the indicator is created, the *Source* column will display the admin that created it. Indicators cannot be edited. Instead, you can delete the indicator and create a new indicator if needed. |
| **Delete** | Delete the indicator. |
| **Enrich** | Enrich the indicator. |
| **Block / Unblock** | Block the indicator. |

The following columns are available in the table view:

| **Column** | **Description** |
|---|---|
| **Indicator** | The indicator name. |
| **Type** | The indicator type: • *IP* • *URL* • *Domain* • Mac |
| **Block Status** | The block status for the indicator: • *TBD* • *Blocked (Pending)* • *Blocked* • *Unblocked* By default, new indicators are saved with the status as *TBD*. |
| **Column** | **Description** |
| **Delivery Channel** | The delivery channel for the block (FortiMQ connector or FortiManager connector). |
| **Rating Confidence** | The rating confidence from FortiGuard. |
| **Reputation** | The reputation from VirusTotal: • *Malicious* • *Suspicious* • *Harmless* • *Undetected* |
| **Enrichment Status** | The enrichment status: • *Enriched (completed)* • *No enrichment* • *No data* |
| **Source** | The source of the enrichment: • *<administrator name>* • *auto-created* |

<!-- page 370 -->

**To create an indicator:**

**1.** Go to *Incidents & Alerts > Indicators*. **2.** Click *Create New*. **3.** From the *Indicator* dropdown, select the indicator type. **4.** In the *Indicator Value* field, enter the appropriate value for the indicator type (IP, URL, domain, or Mac). **5.** Click *Create*.

**To delete an indicator:**

**1.** Go to *Incidents & Alerts > Indicators*. **2.** Select and indicator, and click *Delete*. **3.** To confirm the deletion, click *OK*.

**To enrich an indicator:**

**1.** Go to *Incidents & Alerts > Indicators*. **2.** Select and indicator, and click *Enrich*. Alternatively, you can double-click the indicator or right-click the indicator and click *Enrich*. The *Enrich* pane displays. **3.** Review the details in the *Enrich* pane. **4.** Click *Save Enrichment* or *Cancel* according to the review. The indicator will only be processed and enriched after clicking *Save Enrichment*.

For more information about indicator enrichment, see Indicator enrichment on page 371.

<!-- page 371 -->

**To block an indicator:**

If there the FortiAnalyzer does not have an authorized FortiManager connector, the *Block* option will be grayed out.

**1.** Go to *Incidents & Alerts > Indicators*. **2.** Select a suspicious indicator, and click *Block*. When an indicator is blocked, the *Block Status* column will initially display *Blocked (Pending)*. In the backend, a playbook called *Block_indicator* runs every five minutes to send the information to FortiManager. After the playbook is run, the status for the indicator will change to *Blocked*. If a blocked indicator must be unblocked, select the blocked indicator and click *Unblock*.

For more information about blocking and unblocking indicators, see Blocking indicators on page 372.

## Indicator enrichment

The indicator enrichment feature empowers security analysts by providing them with comprehensive threat intelligence on identified IP addresses, domains, and URLs. This enriched context allows for a deeper understanding of security incidents, leading to more informed and effective response decisions.

FortiAnalyzer uses FortiGuard and VirusTotal enrichment services to evaluate the risk possessed by the indicators. These services are used by means of a predefined playbook in FortiAnalyzer: *Indicator Enrichment*. This playbook is enabled by default and is read-only. It can be found in *Incidents & Alerts > Automation >* *Playbook.*

The FortiGuard enrichment services are built-in and ready to use, but VirusTotal requires an API Key in the fabric connector.

**To setup the VirusTotal Connector:**

**1.** Go to *Incidents & Alerts > Automation > Active Connectors*. **2.** Double-click the *VirusTotal* connector. **3.** In the *API Key* field, update the API key. **4.** Click *OK*. **5.** Enable the *VirusTotal* connector. When this connector is enabled, indicator enrichment will provide the VirusTotal information.

You can enrich indicators from the *Indicator* pane, or from an incident that contains the indicator. When an incident is raised from an alert, the alert's indicators are attached to the incident.

**To enrich an indicator from and incident:**

**1.** Go to *Incident & Alerts > Incidents > Incidents*. **2.** Select the related incident and click *Analysis*. You can also enrich the indicator from the toolbar in the table view.

The *Enrich* option is only available when there are indicators that can be enriched. Private IP addresses are not valid IP indicators.

<!-- page 372 -->

**3.** Click *Enrich*. The *Enrich* pane displays. **4.** Review the details in the *Enrich* pane. **5.** Click *Save Enrichment* or *Cancel* according to the review. The indicator will only be processed and enriched after clicking *Save Enrichment*.

When indicators are enriched, FortiAnalyzer will display the following information:

| **Section** | **Description** |
|---|---|
| **FortiGuard CTS** | Displays the indicator confidence, IOC tags, IOC, antivirus, and web filter categories. |
| **VirusTotal Summary** | Displays a Risk Summary, a *Detection* tab, and a *Details* tab. |

| **Risk Summary** | Displays detailed security vendor analysis, presenting a comprehensive list indicating whether each vendor has detected the indicator, along with their assigned risk category if detected. |
|---|---|
| **Detection** | Displays detailed security vendor analysis, presenting a comprehensive list indicating whether each vendor has detected the indicator, along with their assigned risk category if detected. |
| **Details** | Displays the *Whois Summary* and *Whois Lookup*, providing essential information such as organization details, address, data source, and contact information. |

Saving the same enrichment would update the existing entry in the history. A new entry will only be created when there are changes in the enrichment.

## Blocking indicators

You can block suspicious indicators directly from FortiAnalyzer. This can help you to reduce potential risks and quickly respond to known threats by blocking suspicious IPs, URLs, domains, or MAC addresses.

FortiAnalyzer can use the following connectors to block indicators:

- *FortiMQ Connector*: This connector enables direct transmission of blocked indicators to FortiGate devices. For configuration instructions, see To setup the FortiMQ connector on FortiAnalyzer: on page 374.

- *FortiManager Connector*: This connector distributes block lists to FortiGate devices from the FortiManager. For configuration instructions, see To setup the FortiManager connector on FortiAnalyzer: on page 376.

When both FortiManager and FortiMQ connectors are active, priority is given to the FortiMQ connector. Blocking via FortiManager remains supported; however, indicators are sent via FortiManager only if the FortiMQ connector is disabled.

Unlike FortiManager, which operates at a global level, the FortiMQ connector is ADOM-specific. Blocked indicators through FortiMQ are applied only to FortiGate devices within the same Fabric or FortiGate ADOM in FortiAnalyzer.

<!-- page 373 -->

If both connectors are not setup or active, the *Block* option will be grayed out in the *Incidents* and *Indicators* panes.

When the FortiMQ connector is setup and active, a tooltip displays when mousing over the *Block* option: “Block/Unblock will be carried out by FortiMQ connector.”

The *Block* indicator option is available in:

- *Incidents & Alerts > Indicators*

- *Incidents & Alerts > Incidents > Incidents*

- *Incidents & Alerts > Incidents > Incidents > Incident Analysis*

You can also block indicators from *Log View* by right-clicking the ip, url, domain, or mac-address in the table view or detailed view and selecting *Create indicator and block* from the shortcut menu. This action adds a new indicator and blocks it automatically.

<!-- page 374 -->

Indicators can also be unblocked from the FortiAnalyzer GUI as well. When a blocked indicator is selected in *Incidents & Alerts > Indicators*, the *Unblock* action becomes available in the toolbar and shortcut menu.

In *Incidents & Alerts > Indicators*, there is a pie chart and column to display the *Block Status* of the indicators: *TBD*, *Blocked*, and *Unblocked*.

### Blocking indicators with the FortiMQ connector

After blocking or unblocking indicators using the FortiMQ connector, the *block_indicator* playbook runs in the background and sends the indicators to FortiMQ.

FortiGate retrieves these indicators from FortiMQ and updates them in the external feeds. These feeds can then be used in policies or profiles to deny access. External feeds are updated on FortiGate with the indicators sent from FortiAnalyzer. For example, see below:

**To setup the FortiMQ connector on FortiAnalyzer:**

**1.** Go to *Incidents & Alerts > Automation > Active Connectors*, and enable the *FortiMQ Connector*. The FortiMQ connector is available and disabled by default in all Fabric and FortiGate-type ADOMs. When enabled, this connector automatically establishes a connection to the FortiMQ cloud service; no additional configuration is required. The connector status reflects its health, indicating whether the API connection is successful.

<!-- page 375 -->

To use the *FortiMQ Connector* to block indicators, you must also complete the following in addition to enabling the connector:

- Enable logging from the FortiGate devices to FortiAnalyzer. For more information, see the FortiAnalyzer Administration Guide and the FortiGate/FortiOS Administration Guide.

- Verify that both FortiAnalyzer and FortiGate are registered under the same FortiCare account to allow proper communication and integration.

- Enable and configure Cloud-based Fabric Feed synchronization on FortiGate to consume and enforce the block indicators received. For more information, see the FortiGate / FortiOS 8.0 New Features Guide.

After blocking indicators using the FortiMQ connector, the *block_indicator* playbook runs in the background and sends the indicators to FortiMQ.

FortiGate retrieves these indicators from FortiMQ and updates them in the external feeds. These feeds can then be used in policies or profiles to deny access. External feeds are updated on FortiGate with the indicators sent from FortiAnalyzer. For example, see below:

### Blocking indicators with the FortiManager connector

When an indicator is blocked using the FortiManager connector, the *Block Status* column in *Indicators* will initially display *Blocked (Pending)*. In the backend, the *block_indicator* playbook runs every five minutes to send the information to FortiManager. After the playbook is run, the status for the indicator will change to *Blocked*. In this case, the *Blocked* status on FortiAnalyzer confirms that the list is updated on FortiManager, but it is not synced to the FortiGate.

When the *block_indicator* playbook is successfully run, the blocked indicator will be pushed to FortiManager's *External Resource* list. This list will be used to create threat feeds, security profiles, and policy blocks on FortiManager to push the policies to the identified FortiGate. It can also be used to update all FortiGates to block the suspicious indicators.

<!-- page 376 -->

The *External Resource* is saved in FortiManager as "`<FortiAnalyzer ADOM name>-BLK<indicator-type>`". For example the root ADOM's blocked IPs will be named `root-BLKIP`. For example, see below.

The FortiManager firmware version must be the same as FortiAnalyzer for the block list to be pushed to FortiGates.

Unblocking the indicator updates the *External Resource* on FortiManager by removing the unblocked indicator information. Once complete, the status of the indicator changes to *Unblocked*.

**To setup the FortiManager connector on FortiAnalyzer:**

The following configuration is required in the FortiManager CLI before adding a FortiAnalyzer using a fabric connection:

```
config system csf
   set status enable
   set accept-auth-by-cert enable
end
```

In both the FortiAnalyzer and FortiManager CLI, under `config system interface`, the port's `allowaccess` setting must include `fabric`.

For more information, see the FortiManager Administration Guide.

**1.** In the FortiAnalyzer, go to *Incidents & Alerts > Automation > Active Connectors*. **2.** Double-click the *FMG Connector*. The *Edit FortiManager Connector* pane displays. **3.** In the *FortiManager IP/FQDN* field, enter the IP of the FortiManager. **4.** Toggle the *Status* to *Enabled*. **5.** Click *OK* and wait for the connection. **6.** Once the connection status is *Pending Authorization*, click *Authorize*. **7.** In the authorization page, select the ADOM to add the FortiAnalyzer to and click *Next*.

<!-- page 377 -->

**8.** After authorizing, the FortiAnalyzer is added to FortiManager under *Device Manager > Device & Groups >* *Managed FortiAnalyzer*. Alternatively, you can authorize the FortiAnalyzer from the FortiManager GUI.
