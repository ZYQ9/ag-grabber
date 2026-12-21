---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Fabric View"
title: "Security Rating"
pages: [762, 766]
---

# Security Rating

<!-- page 762 -->

The *Fabric View > Security Rating* pane displays Security Fabric Ratings of configurations for FortiGate Security Fabric groups or a single FortiGate device (version 7.0 and later).

The security rating on FortiManager is based on the security rating reports from FortiGate. If security rating reports are unavailable from FortiGate devices, the report on FortiManager will not include its data.

You can view the results for multiple FortiGate Security Fabric groups by choosing a group in the *Select a* *CSF* dropdown menu.

Click *Run Now* to run the Security Rating report at any time directly from FortiManager.

The *Security Rating* pane is separated into three major scorecards: *Security Posture*, *Fabric Coverage*, and *Optimization*, which provide an executive summary of the three largest areas of security focus in the Security Fabric.

<!-- page 763 -->

The scorecards show an overall letter grade and breakdown of the performance in sub-categories. Clicking a scorecard drills down to a detailed report of itemized results and compliance recommendations. The point score represents the net score for all passed and failed items in that area.

The report includes the security controls that were tested against, linking to specific FSBP or PCI compliance policies. Click the *FSBP* and *PCI* buttons to reference the corresponding standard. Users can search or filter the report results.

<!-- page 764 -->

To exit the detailed report view, click the scorecard title to return to the summary view.

For more information about security ratings, and details about each of the checks that are performed, go to Security Best Practices & Security Rating Feature.

Security rating licenses are required to run security rating checks across all the devices in the Security Fabric. It also allows ratings scores to be submitted to and received from FortiGuard for ranking networks by percentile. See https://www.fortinet.com/support/support-services/fortiguard-security-subscriptions/security-rating.html for information.

## Viewing Security Fabric Ratings

The *Security Rating* summary is displayed when FortiManager is managing FortiGate units that have Security Fabric enabled and are part of a Security Fabric group.

You can view Security Fabric Ratings of configurations for all FortiGate units in a Security Fabric Group or for individual FortiGate units in a Security Fabric group.

**To run and view the Security Ratings check:**

**1.** Ensure you are in an ADOM which includes a Security Fabric group. **2.** Go to *Fabric View > Security Rating*. **3.** Select the Security Fabric group from the *Select a CSF* dropdown menu, and click *Run Now* in the toolbar.

<!-- page 765 -->

- Security Fabric Rating results are displayed in the content pane for the selected Security Fabric group.

- Click one of the scorecards, for example *Security Posture*, to view the detailed report.

- In the detailed report view, you can view results by expanding the *Failed*, *Exempt*, and *Passed* categories.

- In the detailed report view, select *All* to view results for all devices in the group, or select individual Fabric devices or device categories to filter results by the selection.

## Security Fabric score

The Security Fabric score is calculated when a security rating check is run, based on the severity level of the checks that are passed or failed. A higher scores represents a more secure network. Points are added for passed checks and removed for failed checks.

| **Severity level** | **Weight (points)** |
|---|---|
| Critical | 50 |
| High | 25 |
| Medium | 10 |
| Low | 5 |

To calculate the number of points awarded to a device for a passed check, the following equation is used:

<severity level weight> score = × <secure FortiGate multiplier> <# of FortiGates>

The secure FortiGate multiplier is determined using logarithms and the number of FortiGate devices in the Security Fabric.

For example, if there are four FortiGate devices in the Security Fabric that all pass the compatible firmware check, the score for each FortiGate device is calculated with the following equation:

50 × 1.292 = 16.15 points 4

All of the FortiGate devices in the Security Fabric must pass the check in order to receive the points. If any one of the FortiGate devices fails a check, the devices that passed are not awarded any points. For the device that failed the check, the following equation is used to calculated the number of points that are lost:

score = <severity level weight> x <secure FortiGate multiplier>

For example, if the check finds two critical FortiClient vulnerabilities, the score is calculated with the following equation:

-50  × 2 = -100 points

Scores are not affected by checks that do not apply to your network. For example, if there are no FortiAP devices in the Security Fabric, no points will be added or subtracted for the FortiAP firmware version check.

<!-- page 766 -->
