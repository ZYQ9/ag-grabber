---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Dashboard"
title: "Examples"
pages: [217, 236]
---

# Examples

<!-- page 217 -->

This section provides the following dashboard examples:

- Top websites and sources by category on page 217

- Cloud application view on page 220

- Application performance monitoring analytics on page 230

## Top websites and sources by category

You can use FortiGuard web categories to populate the category fields in various FortiView monitors such as *FortiView Web Categories*, *FortiView Websites* or *FortiView Sources*. To view the categories in a monitor, the web filter profile must be configured to at least monitor for a FortiGuard category based on a web filter and applied to a firewall policy for outbound traffic.

**To verify the web filter profile is monitor-only:**

**1.** Go to *Security Profiles > Web Filter*. **2.** Double-click a web filter that is applied to an outbound traffic firewall policy. The *Edit Web Filter Profile* window opens. **3.** Ensure *FortiGuard Category Based Filter* is enabled. In this example, the *General Interest - Business* categories are monitor-only.

<!-- page 218 -->

**To create a Web categories monitor:**

**1.** Under *Dashboard*, click *+ (Add dashboard/monitor*. The *Add dashboard tab* window opens. **2.** Enter a name for the dashboard/monitor. **3.** Set *Layout type* to *Monitor*, and click *Choose monitor*. **4.** In the *Search* field, type *FortiView Web Categories* and click the *Add* button next to the monitor name.

**5.** In the *FortiGate* area, select the FortiGate(s) from the dropdown. **6.** In the *Data Source* area, click *Best Available Device* or *Specify* to select a device in the security fabric. **7.** From the *Time Period* dropdown, select a time period greater than *Now*. **8.** From the *Sort By* dropdown, select *Browsing Time*, *Threat Score*, *Bytes*, or *Sessions*. **9.** Click *OK*. The monitor is added. **10.** Click *OK* to close the *Add dashboard/monitor* tab.

### Viewing the web filter category

The web filter category name appears in the *Category* column of the dashboard.

Drill down an entry in the table.

<!-- page 219 -->

Click the *Web Sites* tab. The category name appears in the *Category* column.

Click *View session logs* to a view a list of the session logs. The category name appears in the *Category* column.

The category name also appears in the *Category* column in the *FortiView Websites* monitor and when drilling down in the *FortiView Sources* monitor.

<!-- page 220 -->

## Cloud application view

To see different cloud application views, set up the following:

- A FortiGate with a firewall policy that uses the *Application Control* security profile.

- A FortiGate with log data from the local disk or FortiAnalyzer.

- Optional but highly recommended: *SSL Inspection* set to *deep-inspection* in the related firewall policies.

### Viewing cloud applications

All cloud applications require *SSL Inspection* set to *deep-inspection* on the firewall policy. For example, `Facebook_File.Download` can monitor Facebook download behavior which requires *SSL deep-inspection* to parse the deep information in the network packets.

**To view cloud applications:**

**1.** Go to *Security Profiles > Application Control*. **2.** Select an Application Control profile that is used by the firewall policy and click *Edit*. **3.** On the *Edit Application Sensor* page, click *View Application Signatures*. **4.** Hover over a column heading or the *Application Signature* bar. On the right, click the filter icon to filter the applications.

<!-- page 221 -->

Cloud applications have a cloud icon next to them. The lock icon indicates that the application requires SSL deep inspection.

**5.** Hover over an item to see its details. This example shows *Gmail_Attachment.Download*, a cloud application signature based sensor which requires SSL deep inspection. If any local network user behind the firewall logs into Gmail and downloads a Gmail attachment, that activity is logged.

### Applications with cloud behavior

Applications with cloud behavior is a superset of cloud applications.

Some applications do not require SSL deep inspection, such as Facebook, Gmail, and YouTube. This means that if any traffic trigger application sensors for these applications, there is a FortiView cloud application view for that traffic.

Other applications require SSL deep inspection, such as Gmail attachment, Facebook_Workplace, and so on.

<!-- page 222 -->

**To view applications with cloud behavior:**

**1.** In the *Application Signature* page, ensure the *Behavior* column is displayed. If necessary, add the *Behavior* column. **a.** Hover over the left side of the table column headings to display the *Configure Table* icon. **b.** Click *Configure Table* and select *Behavior*. **c.** Click *Apply*.

**2.** Click the filter icon in the *Behavior* column and select *Cloud* to filter by Cloud. Then click *Apply*.

**3.** The *Application Signature* page displays all applications with cloud behavior.

**4.** Use the *Search* box to search for applications. For example, you can search for *youtube*.

<!-- page 223 -->

**5.** Hover over an item to see its details. This example shows an application sensor with no lock icon which means that this application sensor does not require SSL deep inspection. If any local network user behind the firewall tries to navigate to the YouTube website, that activity is logged.

### Configuring the Cloud Applications monitor

Go to *Security Profiles > Application Control* and edit a profile. On the *Edit Application Sensor* page in the *Categories* section, the eye icon next to a category means that category is monitored and logged.

<!-- page 224 -->

**To add the Cloud Applications monitor in the GUI:**

**1.** Under *Dashboard*, click *+ (Add dashboard/monitor)*. The *Add dashboard tab* window opens. **2.** Enter a name for the dashboard/monitor. **3.** Set *Layout type* to *Monitor*, and click *Choose monitor*. **4.** In the *Search* field, enter *FortiView Cloud Applications* and click the *Add* button next to the monitor.

**5.** In the *FortiGate* area, select the FortiGate(s) from the dropdown. **6.** In the *Data Source* area, click *Best Available Device* or *Specify* to select a device in the security fabric. **7.** From the *Time Period* dropdown, select a time period greater than *Now*. **8.** From the *Sort By* dropdown, select *Bytes*, *Sessions*, *Files (Up/Down)*, or *Videos Played*. **9.** Click *OK*. The monitor is added. **10.** Click *OK* to close the *Add dashboard* tab. **11.** Open the monitor. If SSL deep inspection is enabled in the related firewall policy, then the monitor shows the additional details that are logged, such as *Files (Up/Down)* and *Videos Played*.

- For YouTube, the *Videos Played* column is triggered by the *YouTube_Video.Play* cloud application sensor. This shows the number of local network users who logged into YouTube and played YouTube videos.

- For Dropbox, the *Files (Up/Down)* column is triggered by *Dropbox_File.Download* and *Dropbox_* *File.Upload* cloud application sensors. This shows the number of local network users who logged into Dropbox and uploaded or downloaded files.

<!-- page 225 -->

### Using the Cloud Applications monitor

**To see additional information in the Cloud Applications monitor:**

**1.** Under *Dashboard*, click the new monitor to open it.

**2.** For details about a specific entry, double-click the entry or right-click the entry and select *Drill Down to* *Details*. **3.** To see all the sessions for an application, click *Sessions*. In this example, the *Application Name* column shows all applications related to YouTube.

**4.** To view log details, double-click a session to display the *Log Details* pane.

<!-- page 226 -->

Sessions monitored by SSL deep inspection (in this example, Youtube_Video.Play) captured deep information such as *Application User*, *Application Details*, and so on. The *Log Details* pane also shows additional deep information such as application *ID*, *Message*, and so on. Sessions not monitored by SSL deep inspection (YouTube) did not capture the deep information.

**5.** To display a specific time period, select and drag in the timeline graph to display only the data for that time period.

### Top application: YouTube example

### Monitoring network traffic with SSL deep inspection

This example describes how to monitor network traffic for YouTube using *FortiView Applications* view with SSL deep inspection.

**To monitor network traffic with SSL deep inspection:**

**1.** Create a firewall policy with the following settings:

- *Application Control* is enabled.

- *SSL Inspection* is set to *deep-inspection*.

- *Log Allowed Traffic* is set to *All Sessions*.

<!-- page 227 -->

**2.** Go to *Security Profiles > Application Control*. **3.** Select a related Application Control profile used by the firewall policy and click *Edit*. **4.** Because YouTube cloud applications are categorized into *Video/Audio*, ensure the *Video/Audio* category is monitored. Monitored categories are indicate by an eye icon. **5.** Click *View Application Signatures* and hover over YouTube cloud applications to view detailed information about YouTube application sensors. **6.** Expand *YouTube* to view the Application Signatures associated with the application.

| **Application Signature** | **Description** | **Application** **ID** |
|---|---|---|
| *YouTube_Video.Access* | An attempt to access a video on YouTube. | 16420 |
| *YouTube_Channel.ID* | An attempt to access a video on a specific channel on YouTube. | 44956 |
| *YouTube_Comment.Posting* | An attempt to post comments on YouTube. | 31076 |
| *YouTube_HD.Streaming* | An attempt to watch HD videos on YouTube. | 33104 |
| *YouTube_Messenger* | An attempt to access messenger on YouTube. | 47858 |
| *YouTube_Video.Play* | An attempt to download and play a video from YouTube. | 38569 |
| *YouTube_Video.Upload* | An attempt to upload a video to YouTube. | 22564 |
| *YouTube* | An attempt to access YouTube. This application sensor does not depend on SSL deep inspection so it does not have a cloud or lock icon. | 31077 |
| *YouTube_Channel.Access* | An attempt to access a video on a specific channel on YouTube. | 41598 |

To view the application signature description, click the ID link in the information window.

**7.** On the test PC, log into YouTube and play some videos. **8.** On the FortiGate, go to *Log & Report > Security Events*, select *Application Control*, and look for log entries for browsing and playing YouTube videos.

<!-- page 228 -->

In this example, note the *Application User* and *Application Details*. Also note that the *Application Control ID* is *38569* showing that this entry was triggered by the application sensor *YouTube_Video.Play*.

**9.** Go to *Dashboard > FortiView > Applications*. **10.** In the *Applications* monitor, double-click *YouTube* to view the drilldown information. **11.** Click *View session logs* to see all the entries for the videos played. Check the sessions for *YouTube_* *Video.Play* with the ID *38569*.

### Monitoring network traffic without SSL deep inspection

This example describes how to monitor network traffic for YouTube using FortiView cloud application view without SSL deep inspection.

**To monitor network traffic without SSL deep inspection:**

**1.** Create a firewall policy with the following settings.

- *Application Control* is enabled.

- *SSL Inspection* is set to *certificate-inspection*.

- *Log Allowed Traffic* is set to *All Sessions*.

**2.** On the test PC, log into YouTube and play some videos. **3.** On the FortiGate, go to *Log & Report > Security Events* and look for log entries for browsing and playing YouTube videos in the *Application Control* card.

<!-- page 229 -->

In this example, the log shows only applications with the name YouTube. The log cannot show YouTube application sensors which rely on SSL deep inspection.

**4.** Go to *Dashboard > FortiView > Applications*. The *FortiView Application by Bytes* monitor shows the YouTube cloud application without the video played information that requires SSL deep inspection. **5.** Double-click *YouTube* and click *View session logs*. These sessions were triggered by the application sensor *YouTube* with the ID *31077*. This is the application sensor with cloud behavior which does not rely on SSL deep inspection.

## Application risk levels

Application pose different levels of risk to the network, represented by a color code. The application risk levels are shown on various FortiView monitors, such as FortiView Applications, and related GUI pages. See Cloud application view on page 220 for example.

Applications within the same category can have different levels defined by FortiGuard analysts. Considerations may include whether an application is known to be malicious, has known vulnerabilities, or is a trusted enterprise application.

<!-- page 230 -->

**Application risk levels**

| **Indicator** | **Risk** | **Description** |
|---|---|---|
|  | Risk Level 1 *Low* | These applications have little to no risk level. This is the default value when no risk is specified. Example categories: Update, Business |
|  | Risk Level 2 *Elevated* | These applications have an elevated risk level. Example categories: Game, Collaboration, Social Media, Video/Audio, VoIP, Industrial, General Interest, Network Service, Web Client, Mobile |
|  | Risk Level 3 *Medium* | These applications have a medium risk level. Example categories: Email, Storage Backup, Cloud-IT |
|  | Risk Level 4 *High* | These applications have a high risk level. Example categories: P2P, Remote Access |
|  | Risk Level 5 *Critical* | These applications have the highest risk level and are most prone to malware or vulnerabilities. Example categories: Botnet, Proxy |

## Application performance monitoring analytics

The *FortiView SD-WAN Application Performance* widget leverages the passive WAN application performance monitoring of SD-WAN to log and monitor application performance metrics. See also Application performance monitoring on page 1401. These metrics are aggregated into the following FortiView report types:

- Application performance overview: Overview of different performance metrics of monitored applications.

- Application response time: Shows response time of a given application.

- Application connection stability: Shows application connection stability in terms of jitter.

- Application retransmission: Shows application traffic packet retransmission.

- Application reliability monitor: Shows packet loss and abrupt connection termination by TCP reset.

A new GUI option, *Log application health metrics*, is added to the firewall policy logging options section to enable the required logging for this widget.

### Example

<!-- page 231 -->

**To test the application performance monitoring analytics in the GUI:**

**1.** Create the SD-WAN zone and assign WAN ports.

**2.** Create a policy with the following settings:

- Set the *SD-WAN zone* as the destination interface.

- Attach an *Application Control* profile to specify which applications are monitored.

- Enable *Log application health metrics* under *Logging Options*. This replaces the *Passive health check* option under *Firewall > Network Options*. Enabling this toggle enables both *passive-wan-health-measurement* and *app-monitor* values in the policy. When it is disabled, both are turned off.

**3.** From a client PC, generate traffic using various applications, such as YouTube or ChatGPT. **4.** Go to *Dashboard > FortiView* and add the *FortiView SD-WAN Application Performance Monitor*. See Editing dashboards of widgets and monitors on page 208. Verify that filtering by *Applications* works and check that sorting by *Latency*, *Jitter*, *Packet Loss*, *TCP* *Retransmission*, and *SYN/ACK Retransmission* is functional.

<!-- page 232 -->

**5.** Drill down into an entry and verify that the following four charts are available:

- **Response Time**

- **Connection Stability**

- **Retransmissions**

<!-- page 233 -->

- **Reliability Monitor**

**6.** Go to the Dashboard and confirm that the *FortiView SD-WAN Application Performance* widget can be added.

**To test the application performance monitoring analytics in the CLI:**

**1.** Create the SD-WAN zone and assign WAN ports:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "port3"
            set gateway 172.16.200.254
        next
        edit 2
            set interface "port4"
            set gateway 172.16.222.2
        next
    end
end
```

<!-- page 234 -->
**2.** Create a policy:

```
config firewall policy
    edit 1
        set name "sdwan-test"
        set srcintf "port2"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set passive-wan-health-measurement enable
        set app-monitor enable
        set utm-status enable
        set application-list "g-default"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
    next
end
```

**3.** Configure a health-check:

```
config system sdwan
    config health-check
        edit "test_h"
            set detect-mode passive
            set recoverytime 10
            set embed-measured-health enable
            set members 1 2
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 50
                next
            end
        next
    end
end
```

**4.** Configure an SD-WAN service and rule:

```
config system sdwan
    config service
        edit 1
            set name "sdwan_test"
            set mode sla
            set internet-service enable
            set internet-service-name "8X8-8X8.Cloud"
            set internet-service-app-ctrl 31077
            config sla
                edit "test_h"
                    set id 1
                next
            end
            set priority-zone "virtual-wan-link"
            set passive-measurement enable
        next
    end
end
```

<!-- page 235 -->
**5.** From a client PC, generate traffic using YouTube.

<!-- page 236 -->
