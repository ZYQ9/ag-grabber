---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Device Manager"
title: "Device groups"
pages: [112, 114]
---

# Device groups

<!-- page 112 -->

Device groups are displayed in *Device Manager > Device & Groups*. All devices added to FortiAnalyzer are included in a default device group. You can create custom device groups as well to organize devices for convenient selection in other features of FortiAnalyzer.

Type in the *Search* field to search for device groups by name. Click to sort the list of device groups in ascending or descending alphabetical order. The default device group will always remain at the top of the list. Select the device group to display its list of devices in the *Device Manager* pane.

The maximum number of device groups that can be created is the same as the maximum number of devices/VDOMs supported for your VM license or model. See the FortiAnalyzer data sheet on https://www.fortinet.com/ for information about the maximum number of supported devices/VDOMs for your VM license or device.

## Adding device groups

Once created, custom device groups can be selected in device filters for *FortiView* and *Log View*, and they can also be used in alert handlers and reports.

<!-- page 113 -->

**To create a custom device group:**

**1.** Go to *Device Manager*. **2.** From the *Device Group* dropdown in the toolbar, click *Create New Group*. The *Create New Device Group* dialog opens. **3.** In the *Group Name* field, type a name to identify the group of devices. *Description* is optional. **4.** Click *Add Member* to view the list of devices and existing device groups. **5.** Select the check box for each device to add to the group, and click *Add*.

FortiAnalyzer allows nested device groups. For example, you can create *Device Group A* and add it under *Device Group B*.

**6.** Click *OK*. The device group is now available in *Device Manager*.

## Managing device groups

You can manage device groups from *Device Manager*. The device groups display in the left-pane. This includes default device groups, such as *All Logging Devices* and *Unauthorized Devices*. Right-click a device group to open the shortcut menu, which is also available from the *Device Group* dropdown.

From the *Device Group* dropdown in the toolbar, select one of the following options:

| **Option** | **Description** |
|---|---|
| **Create New Group** | Create a new device group. |
| **Edit Group** | Edit the selected device group. You cannot edit default device groups. |
| **Delete Group** | Delete the selected device group. You cannot delete default device groups. |

<!-- page 114 -->
