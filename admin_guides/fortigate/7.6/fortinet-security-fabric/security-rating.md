---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Fortinet Security Fabric"
title: "Security rating"
pages: [4317, 4333]
---

# Security rating

<!-- page 4317 -->

The security rating uses real-time monitoring to analyze your Security Fabric deployment, identify potential vulnerabilities, and highlight best practices that can be used to improve the security and performance of your network.

The *Security Fabric > Security Rating* page contains the following tabs:

- Security Controls on page 4317

- Vulnerabilities on page 4322

This section also includes:

- Security rating insights on page 4324

- Logging the security rating on page 4326

- Security rating visibility on page 4326

- Security rating tooltip controls on page 4330

## Security Controls

On the *Security Fabric > Security Rating* page, the *Security Controls* tab displays the results for all security rating checks:

<!-- page 4318 -->

- A summary chart identifies of how many items passed, failed, or are exempt from security rating checks.

- Categories against which the security rating tests were run are identified (such as *Uncategorized*, *Audit* *Logging & Monitoring*, *Data Protection*, and so on) and the assigned grade for each category is displayed (such as *A*, *B*, *F*, and so on). The letter grade is calculated based on the percent of tests in a category that passed:

- A = 90% and above

- B = 80% to <90%

- C = 70% to <80%

- D = 60% to <70%

- E = 50% to <60%

- F = Less than 50% For example, if eight out of ten tests in a category passed, then 80% of the tests passed, and the category would be given a B grade.

- A report of details that is organized in the following security rating categories: *Fabric Coverage* (available for devices in a Security Fabric), *Optimization*, *Security Posture*, and *Uncategorized*. Expand each category to display rows of test details. Click each row to display the *Test Details* pane.

The following licensing options are available for security rating checks:

- A base set of free checks

- A licensed set that requires a FortiGuard Security Rating Service subscription The base set of free checks can be run locally on FortiGate. Full details about security rating including the free and licensed checks available can be found in the Security Rating Reference Guide.

<!-- page 4319 -->

**To view security controls:**

**1.** On the root FortiGate, go to *Security Fabric > Security Rating*. The *Security Controls* pane opens. **2.** For the graded test categories, hover the cursor over a test category to view the calculation breakdown. **3.** For the summary chart, click the *Passed*, *Failed*, or *Exempt* words or associated colors in the chart to filter the report results. For example, click *Failed* to display only failed tests in the report. Click *Result* to remove the filter, or click the *X* beside the filter in the *Search* bar **4.** Expand each security rating category in the report to view its details.

**5.** In the report, click each row to view its *Test details* pane, which includes two tabs: *Results* and *Info* *& Compliance*. Click *Details* to hide and display the *Test details* pane for a selected row in the report. If a test category failed, the *Results* section includes a link to the GUI page where you can resolve the problem. The *Info & Compliance* tab includes the security controls used for the test and links to specific FSBP, PCI, or CIS compliance policies.

**6.** Select *FSBP*, *PCI*, or *CIS* to filter the report for the selected compliance policy.

The FortiGate must have a valid Attack Surface Security Rating license to view security ratings grouped by CIS.

**7.** Click *Export* to export the report to a CSV or JSON file.

<!-- page 4320 -->

**8.** Click the gear icon to customize the report table by adding more columns.

To exit the current view, click the x beside the search item to return to the summary view.

### Multi-VDOM mode

In multi-VDOM mode, security rating reports can be generated in the Global VDOM for all of the VDOMs on the device. Administrators with read/write access can run the security rating report in the Global VDOM. Administrators with read-only access can only view the report.

On the report scorecards, the *Scope* column shows the VDOMs that the check was run on.

Global scope:

<!-- page 4321 -->

VDOM scope:

The security rating event log is available on the root VDOM.

### Security rating check scheduling

By default, security rating checks are scheduled to run automatically every eight hours.

The security rating also runs automatically for only the specific check when the relevant configuration changes are made.

<!-- page 4322 -->

## Vulnerabilities

On the *Security Fabric > Security Rating* page, the *Vulnerabilities* tab displays *PSIRT advisory* and *Outbreak* *detection* entries that are included in the downloaded Security Rating package:

### PSIRT-related notifications

On a FortiGate with a valid Firmware license, the separate Security Rating package downloaded from FortiGuard supports PSIRT vulnerabilities, which are highlighted in security rating results. PSIRT Package Definitions are part of the Firmware entitlement.

**To verify the FortiGuard license entitlement in the GUI:**

**1.** Go to *System > FortiGuard* and expand the *License Information* table. **2.** Expand the *Firmware & General Updates* section. **3.** Check that *PSIRT Check definitions* appears in the list and the license is valid.

<!-- page 4323 -->

**To verify the FortiGuard license entitlement in the CLI:**

```
# diagnose autoupdate versions
...
Security Rating Data Package
---------
Version: 5.00022
Contract Expiry Date: Fri Nov 24 2023
Last Updated using scheduled update on Mon Sep 11 09:44:21 2023
Last Update Attempt: Tue Sep 12 16:29:10 2023
Result: No Updates
```

The following notifications are visible in the GUI.

- Warning message: if the security rating result indicates a vulnerability with a critical severity, then the FortiOS GUI displays a warning message in the header and a new notification under the bell icon. The *View* *Vulnerability* link appears in the header for global administrators.

Clicking the warning message redirects to the *System > Firmware & Registration* page, where administrators are encouraged to update any affected Fortinet Fabric devices to the latest firmware releases to resolve the critical vulnerabilities.

- Tooltip: a tooltip for the *critical vulnerability* label on the *System > Firmware & Registration* page lists the vulnerability, and it links to the *Security Fabric > Security Rating* page where more details about the vulnerability are displayed.

**To view vulnerability results after performing security rating scan:**

```
# diagnose report-runner vuln-read
Index: 0
Name: FG-IR-23-001: FortiOS / FortiManager / FortiAnalyzer / FortiWeb / FortiProxy /
FortiSwitchManager - Heap buffer underflow in administrative interface
FortiGate Serial: FGVM02TM23000000
```

**To clear the vulnerability result:**

```
# diagnose report-runner vuln-
clean
Deleted temporary critical vulnerability file
```

<!-- page 4324 -->
### FortiGuard IoT vulnerability-related checks

There are two rating checks in the *Security Posture* report related to IoT vulnerabilities:

- The *FortiGuard IoT Detection Subscription* rating check will pass if the *System > FortiGuard* page shows that the *IoT Detection Definitions* (under the *Attack Surface Security Rating* entitlement) is licensed. In this example, the result is marked as *Passed* because the license is valid.

- The *FortiGuard IoT Vulnerability* rating check will fail if any IoT vulnerabilities are found. Hover over the device name to display the tooltip, which includes an option to *View IoT Vulnerabilities*.

To detect IoT vulnerabilities, the FortiGate must have a valid IoT Definitions license, device detection must be configured on a LAN interface used by IoT devices, and a firewall policy with an application control sensor must be configured.

## Security rating insights

Objects, such as firewall policies or interfaces, with security rating recommendations are highlighted in the GUI. Hover over highlighted objects to display a *Security Rating Insights* tooltip. A *Security Rating Insights* button also displays at the bottom of the table.

Dismissed issues are unique for each administrator. Hashes for dismissed notifications are saved in local storage. If a user clears the local storage, all issues will show up again as not dismissed.

Once an issue is resolved, the notification disappears after the next security rating report runs.

<!-- page 4325 -->

**To view security rating insights for firewall policies:**

**1.** Go to *Policy & Objects > Firewall Policy*. Objects with security rating recommendations are highlighted. **2.** Hover over any highlighted object to display a tooltip that shows *Security Rating Insights*:

**3.** Below the table, click *Security Rating Insights* to display relevant issues. **4.** Select an issue, such as *Unused Policies* to display a banner and filter that you can use to filter down to the applicable entries.

**5.** Click the *X* in the banner to close the issue.

**To view security rating insights for network interfaces:**

**1.** Go to *Network > Interfaces*. Objects with security rating recommendations are highlighted. **2.** Hover over any highlighted object to display a tooltip that shows *Security Rating Insights*:

<!-- page 4326 -->

**3.** Below the table, click *Security Rating Insights* to display relevant issues. **4.** Select an issue to display a banner and filter that you can use to filter down to the applicable entries. **5.** Click the *X* in the banner to close the issue.

## Logging the security rating

The results of past security checks are available on the *Log & Report > System Events* page. Click the *Security* *Rating Events* card to see the detailed log.

An event filter subtype can be created for the Security Fabric rating so event logs are created on the root FortiGate that summarize the results and show detailed information for the individual tests.

**To configure security rating logging using the CLI:**

```
config log eventfilter
    set security-rating enable
end
```

## Security rating visibility

Security ratings tests that are not relevant can be hidden, streamlining the user experience by displaying only pertinent information.

<!-- page 4327 -->

A Security Fabric is not required for this feature. If multiple FortiGates are in a Security Fabric, hidden security ratings can be synchronized from the root FortiGate device to downstream FortiGate devices, or overridden locally on the downstream devices.

**To disable showing a security rating control in the default report:**

**1.** Go to *Security Fabric > Security Rating*. **2.** Find *Unsecure Protocol - Telnet* in the table, right-click on it, and select *Report Visibility > Hide*.

The *Unsecure Protocol - Telnet* control is no longer shown in the list.

**3.** Change the *View* to *All* to show the *Unsecure Protocol - Telnet* control in the table when *Report Visibility* is set to *Hide*.

<!-- page 4328 -->

All hidden controls are then shown in the table.

The *Visibility* column is not shown by default. Edit the column settings to show it in the table. See Column settings on page 58 for details.

**To disable showing a security rating control as an insight across the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Edit an interface to enable *TELNET* administrative access. **3.** Click on the *Security Rating Insights*, or hover over the interface name to see the *Unsecure Protocol -* *Telnet* warning.

<!-- page 4329 -->

**4.** Go to *Security Fabric > Security Rating*. **5.** Find *Unsecure Protocol - Telnet* in the table, right-click on it, and select *Insight Visibility > Hide*.

**6.** Go to *Network > Interfaces*. **7.** Click on the *Security Rating Insights*, or hover over the interface name to see that the *Unsecure Protocol -* *Telnet* warning is no longer shown.

<!-- page 4330 -->

**To configure security rating control in the CLI:**

```
config system security-rating controls
   edit <control name>
      set display-report {enable | disable}
      set display-insight {enable | disable}
    next
end
```

| **Variable** | **Description** |
|---|---|
| `display-report {enable \|` `disable}` | Enable/disable displaying the Security Rating control in the default report (default = enable). |
| `display-insight {enable \|` `disable}` | Enable/disable displaying the Security Rating control as an insight across the GUI (default = enable). |

Security rating control names are hidden in the CLI until they are configured.

**To configure synchronizing security rating visibility settings on downstream devices in a Security Fabric:**

```
config system csf
    set configuration-sync {default | local}
end
config system security-rating settings
    set override-sync {enable | disable}
end
```

| **Variable** | **Description** |
|---|---|
| `configuration-sync {default` `\| local}` | Configuration sync mode. • `default`: Synchronize configuration for IPAM, FortiAnalyzer, FortiSandbox, and Central Management to root node (default). • `local`: Do not synchronize configuration with root node. |
| `override-sync {enable \|` `disable}` | Enable/disable overriding Security Rating control settings that are synchronized from the Security Fabric's root FortiGate (default = disable). |

When `configuration-sync` is set to `local`, the `system security-rating settings` command is not available.

## Security rating tooltip controls

Security Rating tooltips include a footer button to view all insights for a configuration object, plus individual controls to hide specific insights directly from the tooltip. Hidden insights are still indicated, improving visibility

<!-- page 4331 -->

and user control.

In the Security Rating Insight, tooltips to allow actions for the individual insights so they can be hidden directly from the tooltip.

The insights can also be hidden or unhidden using the CLI:

```
config system security-rating controls
    edit "DeviceDiscovery"
        set display-insight {enable | disable}
    next
end
```

In the tooltip, the *View all insights* button will open the Security Rating page, where a special filter is pre-applied that shows all the insights (hidden or not) for the specific entry.

<!-- page 4332 -->

Security Rating is visible in the VDOM scope for global administrators, and is displayed in both the Global and VDOM scopes.

- Global

- Root VDOM

<!-- page 4333 -->

- VDOM
