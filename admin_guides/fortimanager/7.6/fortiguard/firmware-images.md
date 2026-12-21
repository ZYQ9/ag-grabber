---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "FortiGuard"
title: "Firmware images"
pages: [934, 935]
---

# Firmware images

<!-- page 934 -->

Go to *FortiGuard > Firmware Images* to manage the firmware images stored on the FortiManager device. You can import firmware images for FortiGate, FortiAnalyzer, FortiManager, FortiAP, FortiExtender, FortiSwitch, and FortiProxy.

You can download only those images that are needed from the FDS systems, and customize which firmware images are available for deployment.

FortiGate devices must have a valid Firmware & General Updates (FMWR) contract in order for firmware updates to be performed through FortiManager. This applies to firmware images from FortiGuard and images that are manually uploaded to FortiManager. When a FortiGate device is added to the FortiManager, a 24 hour grace period is provided in which firmware updates can be applied without a license to allow time for the FMWR contract information to synchronize from FortiCare. FortiManager expects the managed device to be on the same FortiCloud account, or have the device serial number added in FortiGuard's auth list.

The following information and settings are available:

| **Import Images** | Select to open the firmware image import list. |
|---|---|
| **Models** | From the dropdown list, select *All* to show all the available models on the FortiGuard server, or select *Managed* to show only the models that are currently being managed by the FortiManager device. |
| **Product** | Select a managed product type from the dropdown list. |
| **Search** | Use the search field to find a specific entry in the table. |
| **Seq.#** | The sequence number. |
| **Model** | The device model number that the firmware is applicable to. |
| **Latest Version (Release** **Date/Time)** | The latest version of the firmware that is available. |
| **Preferred Version** | The firmware version that you would like to use on the device. Click *Change* to open the *Change Version* dialog box, then select the desired version from the dropdown list and select *OK* to change the preferred version. |
| **Size** | The size of the firmware image. |
| **Status** | The status of the image, that is, from where it is available. |
| **Action Status** | The status of the current action being taken. |
| **Release Notes** | A link to a copy of the release for the firmware image that has been downloaded. |
| **Download/Delete** | Download the firmware image from the FDS if it is available. If the firmware images has already been downloaded, then delete the firmware image from the FortiManager device. |

<!-- page 935 -->

For information about upgrading your FortiManager device, see the FortiManager Release Notes or contact Fortinet Customer Service & Support.

**To import a firmware image:**

**1.** Go to *FortiGuard > Firmware Images*, and click *Import Images* in the toolbar. **2.** Select a device in the list, and click *Import* in the toolbar. The *Firmware Upload* dialog box, opens. **3.** Click *Browse* to browse to the desired firmware image file, or drag and drop the file onto the dialog box. **4.** Click *OK* to import the firmware image.

Firmware images can be downloaded from the Fortinet Customer Service & Support site at https://support.fortinet.com/ (support account required).

**To delete firmware images:**

**1.** Go to *FortiGuard > Firmware Images*, and click *Import Images* in the toolbar. **2.** Select the firmware images you would like to delete. **3.** Click *Delete* in the toolbar. A confirmation dialog box appears. **4.** Click *OK* to delete the firmware images.
