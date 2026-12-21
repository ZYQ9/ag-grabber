---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiGuard"
title: "Firmware images"
pages: [1059, 1060]
---

# Firmware images

<!-- page 1059 -->

Go to *FortiGuard > Firmware Images* to manage the firmware images stored on the FortiManager device.

You can import firmware images for supported devices. For more information on supported device types, see the FortiManager Release Notes.

You can download only those images that are needed from the FDS systems, and customize which firmware images are available for deployment.

FortiGate devices must have a valid Firmware & General Updates (FMWR) contract in order for firmware updates to be performed through FortiManager. This applies to firmware images from FortiGuard and images that are manually uploaded to FortiManager. When a FortiGate device is added to the FortiManager, a 24 hour grace period is provided in which firmware updates can be applied without a license to allow time for the FMWR contract information to synchronize from FortiCare. FortiManager expects the managed device to be on the same FortiCloud account, or have the device serial number added in FortiGuard's auth list.

The following information and settings are available:

| **Local Images** | View a table displaying the local images that are available on the FortiManager. |
|---|---|
| **Import Image** | Select to open the firmware image import dialog where you can drag-and- drop or select firmware images to upload. |
| **Expand/Collapse All** | Expand or collapse the list of firmware images presented in the table. |
| **Models** | From the dropdown list, select *All* to show all the available models on the FortiGuard server, or select *Managed* to show only the models that are currently being managed by the FortiManager device. |
| **Product** | Select a managed product type from the dropdown list. |
| **Search** | Use the search field to find a specific entry in the table. |
| **Seq.#** | The sequence number. |
| **Platform** | The device model number that the firmware is applicable to. |
| **Version** | The firmware version. |
| **Image Size** | The size of the firmware image. |
| **File Name** | The firmware file name. |
| **Release Date** | The release date for the selected firmware version. |
| **Action** | Download firmware images from the FDS if it is available. If the firmware images has already been downloaded, then delete the firmware image from the FortiManager device. |

For information about upgrading your FortiManager device, see the FortiManager Release Notes or contact Fortinet Customer Service & Support.

<!-- page 1060 -->

**To import a firmware image:**

**1.** Go to *FortiGuard > Firmware Images*, and click *Import Image* in the toolbar. The *Firmware Management* dialog box, opens. **2.** Click *Add File* to browse to the desired firmware image file, or drag and drop the file onto the dialog box. **3.** Click *OK* to import the firmware image.

Firmware images can be downloaded from the Fortinet Customer Service & Support site at https://support.fortinet.com/ (support account required).

**To delete firmware images:**

**1.** Go to *FortiGuard > Firmware Images*. **2.** Select the firmware images you would like to delete. **3.** Click *Delete* in the *Action* column. A confirmation dialog box appears. **4.** Click *OK* to delete the firmware images.
