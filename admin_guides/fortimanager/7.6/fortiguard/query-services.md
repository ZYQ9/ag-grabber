---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "FortiGuard"
title: "Query services"
pages: [927, 934]
---

# Query services

<!-- page 927 -->

Query Services shows when managed devices query FortiManager acting as a local FDS. It displays when managed devices receive updates from the server, the update version, the size of the update, and the update history. It also has graphs showing the number of queries from all the managed FortiGate units made to FortiManager.

## Receive status

The view the received packages, go to *FortiGuard > Query Services > Receive Status*.

The following information is displayed:

| **Refresh** | Select to refresh the table. |
|---|---|
| **Export** | Select a package, and click *Export*. The package is compressed and downloaded to your management computer. You can import the package into another FortiManager. |
| **Import** | Click *Import* to select a package exported from another FortiManager and import it into this FortiManager. |
| **Search** | Use the search field to find a specific entry in the table. |
| **History** | The record of received packages. |
| **Package Received** | The name of the received package. |
| **Latest Version (Release** **Date/Time)** | The latest version of the received package. |
| **Size** | The size of the package. |
| **Update History** | Click to view the package update history. |

<!-- page 928 -->

**Update history**

When you click the *Update History* button for a package, the *Update History* pane is displayed for the package.

It shows the update times, the events that occurred, the statuses of the updates, and the versions downloaded.

## Query status

Go to *FortiGuard > Query Services > Query Status* to view graphs that show:

- The number of queries made from all managed devices to the FortiManager unit over a user selected time period

- The top ten unrated sites

- The top ten devices for a user selected time period

The following information is displayed:

| **Top 10 Unrated Sites** | Displays the top 10 unrated sites and the number of events. Hover the cursor over a row to see the exact number of queries. |
|---|---|
| **Top 10 Devices** | Displays the top 10 devices and number of sessions. Hover the cursor over a row to see the exact number of queries. Click a row to see a graph of the queries for that device. |
| **Number of Queries** | Displays the number of queries over a period of time. |

## Exporting web filter databases example

You can export one or more web filter databases from FortiManager to a compressed file, so you can import the web filter database into another FortiManager. This is useful when you want to add a web filter database to a FortiManager operating in a closed network.

**To export web filter databases:**

**1.** Go to *FortiGuard > Query Services > Receive Status*. **2.** Select *Webfilter*, and click *Export*. The *Confirm* dialog box is displayed.

<!-- page 929 -->

**3.** Click *OK*. The progress of the process is displayed while the object is compressed and downloaded to your management computer.

**4.** Click *Close* to close the dialog box.

## Importing web filter databases example

You can import web filter databases that you exported from another FortiManager.

**To import web filter databases:**

**1.** Go to *FortiGuard > Query Services > Receive Status*. **2.** Click *Import* box. The Import dialog box is displayed.

<!-- page 930 -->

**3.** Drag and drop the exported package onto the dialog box. The dialog box updates.

**4.** Click *OK*. A confirmation dialog box is displayed.

**5.** Click *OK*. The progress of the process is displayed while the object is imported to FortiManager.

<!-- page 931 -->

**6.** Click *Close*.

## Providing delta updates to downstream FortiManagers in cascade mode

FortiManagers connected to FDS have the option to download delta packages from FortiGuard when exporting FortiGuard packages.

When the package is imported into the upstream FortiManager, the upstream FortiManager can provide the delta package update to downstream FortiManagers instead of the entire merged package, saving bandwidth.

**To provide delta updates to downstream FortiManager:**

**1.** On the online FortiManager, go to *FortiGuard > Query Services > Receive Status*, and *Export* the FortiGuard package. A dialog appears with the option to enable or disable delta package downloads. **2.** Enable the *Download Delta Data* toggle. When enabled, the merged FortiGuard package will be downloaded with delta packages.

<!-- page 932 -->

**3.** On the upstream FortiManager, go to *FortiGuard > Query Services > Receive Status* and *Import* the package with the delta packages. The download history shows the imported delta packages.

**4.** The downstream FortiManager can pull delta packages from the upstream FortiManager instead of getting the entire merged package, saving bandwidth.

<!-- page 933 -->

## Enabling IoT query services

In FortiManager 7.4.1 and later, the IoT Query, IoT Vulnerability Query, and IoT Collection Query services must be enabled or disabled separately using the following FortiManager CLI commands:

| **Command** | **Description** |
|---|---|
| `query-iot` | Enable/disable IOT query service (default = disable). |
| `query-iot-collection` | Enable/disable IOT collection query service (default = disable). |
| `query-iot-vulnerability` | Enable/disable IOT vulnerability query service (default = disable). |

**To enable the IoT query services:**

**1.** Enter the FortiManager CLI. **2.** Enable the required IoT query service(s):

```
config fmupdate service
   set query-iot {enable | disable}
   set query-iot-vulnerability {enable | disable}
   set query-iot-collection {enable | disable}
end
```

For more information, see the FortiManager CLI Reference.

<!-- page 934 -->
