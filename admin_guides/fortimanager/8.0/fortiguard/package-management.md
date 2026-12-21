---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiGuard"
title: "Package management"
pages: [1039, 1052]
---

# Package management

<!-- page 1039 -->

FortiManager's package management settings allow administrators to manage various security packages that are essential for maintaining the security and performance of managed devices.

<!-- page 1040 -->

When FortiManager is configured to act as a local FortiGuard Distribution Server (FDS), it manages antivirus and IPS signature packages in the *FortiGuard > Packages* section. Packages received from FortiGuard and the service status of managed devices are listed in *Receive Status* and *Service Status*, respectively.

In closed network environments where the FortiManager cannot receive package updates directly from FortiGuard, packages can instead be downloaded from the Fortinet Support Portal or exported from an online FortiManager and then imported into the air-gapped FortiManager. See Exporting packages on page 1044 and Importing packages on page 1046.

This section includes the following topics:

- Receive status on page 1040

- Service status on page 1041

- IoT packages on page 1043

- Exporting packages on page 1044

- Importing packages on page 1046

- Choosing a preferred package version to deploy on page 1048

- Managing the default packages available on FortiManager on page 1050

## Receive status

To view packages received from FortiGuard, go to *FortiGuard > Packages > Receive Status*. This page lists received packages, grouped by platform.

The following information is displayed:

| **Refresh** | Select to refresh the table. |
|---|---|
| **Show Used Object Only** | Clear to show all package information. Select to show only relevant package information. |
| **Export** | Select one or more packages, and click *Export*. The package is compressed and downloaded to your management computer. If multiple packages are selected, the packages are compressed into a single export file. You can import the package(s) into another FortiManager. |
| **Import** | Click *Import* to select packages exported from another FortiManager or from the Fortinet Support Portal and import it into this FortiManager. |
| **Search** | Use the search field to find a specific object in the table. |
| **Package Name** | The name of the package downloaded from FortiGuard. |
| **Product** | The name of the product supported by the package, such as FortiGate. Click the *Filter* icon to display the filter options. When a filter is active, the *Filter* icon is green. When the *Filter* icon is gray, no filter is applied. |
| **Version** | The package version. Click the *Filter* icon to display the filter options. When a filter is active, the *Filter* icon is green. When the *Filter* icon is gray, no filter is applied. |
| **Service Entitlement** | The name of the service entitlement that includes the package support. |
| **Latest Version (Release** **Date/Time)** | The package version. |
| **Size** | The size of the package. |
| **To Be Deployed Version** | The package version that is to be deployed. By default, the latest version is deployed. Select *Change* to change the version. When you export a package, only one version is exported. The *To Be* *Deployed Version* identifies what version is exported. See also Exporting packages on page 1044. |
| **Update History** | Click the icon to view the package update history. |

<!-- page 1041 -->

**Deployed version**

To change the to be deployed version of a received packaged, click *Change* in the *To Be Deployed Version* column for the package.

The *Change Version* dialog box is displayed, allowing you to select an available version from the dropdown list.

**Update history**

When you click the *Update History* button for a package, the *Update History* pane is displayed for the package.

It shows the update times, the events that occurred, the statuses of the updates, and the versions downloaded.

## Service status

To view service statuses, go to *FortiGuard > Packages > Service Status*. The service status information can be displayed by installed package name or by device name.

The following options are available in the toolbar:

| **Push Pending** | Select the device or devices in the list, then click *Push Pending* in the toolbar to push pending updates to the device or devices. |
|---|---|
| **Push All Pending** | Select *Push All Pending* in the toolbar to push pending updates to all of the devices in the list. |
| **Refresh** | Select to refresh the list. |
| **Column Settings** | Select which fields are included in the service status table. |
| **Display Options** | Displays the available display options including *Show Pending Device Only* and *Group by ADOMs*. This option is only available while viewing service status *By Device*. |
| **By ADOM** | Displays the service status information for all devices in the selected ADOM (s). By default, this is set to *All ADOMs*. This option is only available while viewing service status *By Device*. |
| **By Package** | Displays the service status information by installed package name. |
| **By Device** | Displays the service status information by device name. |
| **Search** | Use the search field to find a specific device or package in the table. |

<!-- page 1042 -->

**Service status by Device**

When you click the *By Device* button in the toolbar, the *Service Status* page displays a list of all the managed FortiGate devices, their last update time, and their status.

You can pushing pending updates to the devices, either individually or all at the same time. You can refresh the list by clicking *Refresh* in the toolbar.

| **Device** | The device serial number or host name is displayed. |
|---|---|
| **Status** | The service update status. A device's status can be one of the following: • *Up to Date*: The latest package has been received by the FortiGate unit. • *Never Updated*: The FortiGate unit has never requested or received the package. • *Pending*: The FortiGate unit has an older version of the package due to an acceptable reason (such as the scheduled update time having not come yet). Hover the mouse over a pending icon to view the package to be installed. • *Problem*: The FortiGate unit missed the scheduled query, or did not correctly receive the latest package. • *Unknown*: The FortiGate unit’s status is not currently known. |
| **Last Update Time** | The date and time of the last update. |

**Service status by Package**

When you click the *By Package* button, the *Service Status* page shows a list of all the installed packages, the applicable firmware version, the package version, and the progress on package installation to devices. You can drill-down to view the installed device list.

The content pane displays the following information:

| **Installed Packages Name** | The name of the installed package. |
|---|---|
| **Applicable Firmware Version** | The firmware version of the device for which the installed package is created. |
| **Package Version** | The version of the installed package. |
| **Installed Devices** | The package installation progress for the devices. Click the *<number> of* *<number>* link to view the installed device list. |

<!-- page 1043 -->

**To view the installed device list:**

**1.** Go to *FortiGuard > Packages > Service Status*. **2.** In the toolbar, click *By Package*. The list of installed packages is displayed. **3.** In the *Installed Devices* column, click the *<number> of <number>* link for the installed package. Device details are displayed.

| **Device Name** | The name of the device. |
|---|---|
| **Current Version** | The version of the package. |
| **Status** | The device update status. |
| **Last Update Time** | The time of the last package update. |

**4.** Click the *Back* arrow to return to the previous page.

## IoT packages

You can enable download of packages for the Internet of Things (IoT) service by using the CLI. Following is a summary of how FortiManager handles the IoT packages:

**1.** FortiManager downloads packages from FortiGuard. **2.** FortiManager merges the downloaded packages into *Run Database*. **3.** FortiManager provides the query service.

Downloads of IoT packages from FortiGuard to FortiManager are currently supported only when Anycast is enabled on FortiManager.

In FortiManager 7.4.1 and later, the IoT query services must be enabled separately using the FortiManager CLI. See Enabling IoT query services on page 1058.

Several databases are used for IoT packages. Use the `diagnose fmupdate fgd-dbver` command to view the following databases for IoT packages:

- `iots`: IoT single MAC database object ID: `00000000IOTS0000` Contains IoT info with entry of a single MAC. Considered a *delta* object because each version contains parts of data, and FortiManager merges all valid data, which is the same as the URL query service.

- `iotr`: IoT range MAC database object ID: `00000000IOTR0000` Contains IoT info with entry of a MAC range. Considered a *regular* object, and FortiManager uses only the latest version.

- `iotm`: IoT mapping database object ID: `00000000IOTR0000` Regular object used to map the info data to strings in tag-length-value (TLV) format.

<!-- page 1044 -->

**To configure IoT package download:**

**1.** Enable Anycast on FortiManager:

```
config fmupdate fds-setting
   set fortiguard-anycast enable
end
```

**2.** Enable the IoT query service:

```
config fmupdate service
   set query-iot enable
end
```

**3.** Configure downloading of IoT packages:

```
config fmupdate web-spam fgd-setting
   set iot-log nofilequery
   set iot-preload enable
   set restrict-iots-dbver <string>
end
```

## Exporting packages

You can export one or more packages from FortiManager to a compressed file, so you can import the packages into another FortiManager. This is useful when you want to add packages to a FortiManager operating in a closed network.

You can specify what version of the package to export.

**To export packages:**

**1.** Go to *FortiGuard > Packages > Receive Status*. **2.** In the *Search* box, type the name of the product, and press *Enter*. The search results are displayed.

**3.** Specify the version to export by using the *To Be Deployed* column.

<!-- page 1045 -->

By default, the latest version is deployed, and the latest version is included in the export. However, you can specify a different version for deployment, and the specified version is included in the export. **a.** In the *To Be Deployed* column, click *Change*. The *Change Version* dialog box is displayed. **b.** In the *Change to Version* box, select the version to deploy, and click *OK*. The *To Be Deployed* column displays the selected version. **4.** Select one or more packages in the Receive Status table, and click *Export* in the toolbar. The *Confirm* dialog box is displayed.

**5.** Click *OK*. The progress of the process is displayed with the object is compressed and downloaded to your management computer.

**6.** Click *Close* to close the dialog box.

<!-- page 1046 -->

## Importing packages

You can import packages that you exported from another FortiManager or FortiGuard service updates downloaded from FortiCare.

**To import packages:**

**1.** Go to *FortiGuard > Packages > Receive Status*. **2.** Click *Import* box. The Import dialog box is displayed.

**3.** Drag and drop the exported package onto the dialog box. The dialog box updates.

<!-- page 1047 -->

**4.** Click *OK*. A confirmation dialog box is displayed.

**5.** Click *OK*. The progress of the process is displayed while the object is imported to FortiManager.

<!-- page 1048 -->

**6.** Click *Close* and then *Finish*.

## Choosing a preferred package version to deploy

You can specify which version of a package is available for deployment on devices when FortiManager is acting as the FortiGuard server.

By default, FortiManager provides the latest object versions to FortiGate when it requests an update. FortiManager administrators can change this configuration by specifying a *To Be Deployed Version* of the package.

For example, administrators can search for application signature objects and set the *To Be Deployed Version* to be any previous version of the package. FortiManager will only provide that version to FortiGate devices instead of the latest version.

If the device is currently on a more recent package version, FortiManager can optionally downgrade the package to the selected preferred version.

**To choose the version of a FortiGuard package to be deployed:**

**1.** Go to *FortiGuard > Packages > Receive Status*. **2.** Uncheck *Show Used Objects Only* and then search for the package (for example, application signature objects). **3.** In the *To Be Deployed Version* column, select *Change*.

<!-- page 1049 -->

The *Change Version* window opens. **4.** In the *Change to Version* field, select the desired version to be deployed to managed FortiGates. By default, this field is set to *Latest*. The device table displays the current package version assigned to managed devices.

By default, FortiManager retains a maximum of 20 object versions.

**5.** Click *OK* to save your selection. After the change, FortiManager will hold the latest packages and only provide your selected version to FortiGate devices.

If the managed FortiGate device is currently using a more recent package version then the one selected, the *Setting Package Preferred Version* dialog is displayed with the following options:

<!-- page 1050 -->

- **Just Set Preferred Version**: The FortiGate will remain on its current package version and will not be downgraded. FortiManager will not provide any package versions that are newer than the preferred version.

- **Downgrade**: The FortiGate will be downgraded to the selected package version.

## Managing the default packages available on FortiManager

When FortiManager is configured to operate as a FortiGuard Distribution Server (FDS), it downloads update packages from FortiGuard for its managed devices.

By default, FortiManager only downloads packages required by devices that are currently connected and managed. Packages for unmanaged or unregistered devices are not retrieved.

Administrators can use the Manage Default Packages option to manually define additional packages for download, ensuring required content is available regardless of device connectivity.

Once a package has been added to the package list, it will be downloaded from the FortiGuard server after the next scheduled update.

**Example: Downloading packages in an air-gapped environment**

In air-gapped environments, administrators may export packages from an online FortiManager to an offline, air-gapped FortiManager. Because the online FortiManager does not directly manage the air-gapped devices, it does not automatically download the required packages. To address this, administrators can use the *Manage Default Packages* option to manually specify the required packages for download from FortiGuard. These packages can then be exported from the online FortiManager and imported into the air-gapped FortiManager.

<!-- page 1051 -->

**To manually add a package for download:**

**1.** Go to *FortiGuard > Packages*. **2.** Select *Manage Default Package*. The current list of packages that are added for download are displayed. **3.** Click *Add Package* to add a new package. **4.** Enter the following information for the package:

| **Product** | Select the product for which you want to download packages. The list of available products is determined by the settings enabled in the *FortiGuard > Settings* menu. |
|---|---|
| **Version** | Select the product's version. The list of available versions is determined by the settings enabled in the *FortiGuard > Settings* menu. |
| **ID** | Specify the package object ID. Administrators can view a list of object IDs for a device's package using the following CLI on the FortiManager that is acting as. `diagnose fmupdate fds-dump oblt <product>` Objects must be provided in the expected format, which is a 17- character value. For example: `00000000BLCK00000`. |

**5.** Click *OK*. After the next scheduled update, the package will be downloaded from the FortiGuard server.

<!-- page 1052 -->
