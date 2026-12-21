---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Setting up FortiAnalyzer"
title: "Connecting to the GUI"
pages: [14, 22]
---

# Connecting to the GUI

<!-- page 14 -->

The FortiAnalyzer unit can be configured and managed using the GUI or the CLI. This section describes how to connect to FortiAnalyzer using the GUI.

If you are connecting to the GUI for a FortiAnalyzer virtual machine (VM) for the first time, you are required to activate a license. See Activating VM licenses on page 20.

**To connect to the GUI:**

**1.** Connect the FortiAnalyzer unit to a management computer using an Ethernet cable. **2.** Configure the management computer to be on the same subnet as the internal interface of the FortiAnalyzer unit:

- IP address: `192.168.1.X`

- Netmask: `255.255.255.0` **3.** On the management computer, start a supported web browser and browse to `https://192.168.1.99`. The login dialog box is displayed. **4.** Log in with your username and password. The default username is admin and the default password is blank. When logging in with the default account, you will be prompted to change your password. The *FortiAnalyzer Setup Wizard* is displayed. **5.** Complete or skip the steps included in the FortiAnalyzer Setup Wizard. See FortiAnalyzer Setup wizard on page 15 for more information.

<!-- page 15 -->

**Register to FortiCare**

You must complete the registration to FortiCare within 7 days to maintain full access to all services. The seven-day setup period starts when the FortiAnalyzer is first powered up and counts down while the device is powered up. The setup period reflects the cumulative device uptime and ends after seven days or when the FortiAnalyzer is registered to FortiCare, whichever occurs first. Once the registration time has elapsed, some services including GUI access are restricted until registration is complete.

**6.** If ADOMs are enabled, the *Select an ADOM* pane is displayed. Click an ADOM to select it. The FortiAnalyzer home page is displayed. **7.** Select an item in the tree menu to go to that page. For example, click *Device Manager* to go to the *Device* *Manager* page. See also GUI overview on page 36.

If the network interfaces have been configured differently during installation, the URL and/or permitted administrative access protocols (such as HTTPS) may no longer be in their default state.

For information on enabling administrative access protocols and configuring IP addresses, see Configuring network interfaces on page 519.

If the URL is correct and you still cannot access the GUI, you may also need to configure static routes. For details, see Static routes on page 522.

After logging in for the first time, you should create an administrator account for yourself and assign the *Super_* *User* profile to it. Then you should log into the FortiAnalyzer unit by using the new administrator account. See Managing administrator accounts on page 615 for information.

## FortiAnalyzer Setup wizard

When you log in to FortiAnalyzer, the FortiAnalyzer Setup Wizard is displayed to help you set up FortiAnalyzer by performing the following actions:

- Network Configuration

- Registering with FortiCare

- Specifying the device hostname

- Upgrading firmware (when applicable)

You can choose whether to complete actions in the setup wizard immediately or skip steps and complete them later.

<!-- page 16 -->

**Registering with FortiCare**

You must complete the registration to FortiCare within 7 days to maintain full access to all services. The seven-day setup period starts when the FortiAnalyzer is first powered up and counts down while the device is powered up. The setup period reflects the cumulative device uptime and ends after seven days or when the FortiAnalyzer is registered to FortiCare, whichever occurs first. Once the registration time has elapsed, some services including GUI access are restricted until registration is complete.

When each action is complete, a green checkmark displays beside them in the wizard. When all actions have been completed, the wizard will no longer be displayed when you log in.

This topic describes how to use the *FortiAnalyzer Setup* wizard.

**To use the FortiAnalyzer Setup Wizard:**

**1.** Log in to FortiAnalyzer. The *FortiAnalyzer Setup Wizard* is displayed. **2.** Verify the network configuration. FortiAnalyzer will automatically verify the network connection to determine if the device can access the internet and FortiCare server. The current network connectivity is displayed in the graphic at the top of the page.

**3.** (Optional) You can click *Configure* to update your network settings, including a port's mode, IP address, default gateway, and DNS settings.

<!-- page 17 -->

**4.** Click *Next* to continue or skip this step. **5.** Register the FortiAnalyzer with FortiCare. You can register with FortiCare using one of the following methods:

- **Register with FortiCloud account** (Default): Enter your FortiCloud account details and your registration information, and click *Register*. This method requires that your device can access the FortiCare server.

- **Import the Entitlement File**: Enable the *Import the Entitlement File* toggle, and add your FortiAnalyzer entitlement file. This method can be used when registering a FortiAnalyzer that is operating in an air-gapped environment (no access to the FortiCare server).

<!-- page 18 -->

**6.** Click *Next* to continue or to skip registration.

- You must complete the registration to FortiCare within 7 days to maintain full access to all services. The seven-day setup period starts when the FortiAnalyzer is first powered up and counts down while the device is powered up. The setup period reflects the cumulative device uptime and ends after seven days or when the FortiAnalyzer is registered to FortiCare, whichever occurs first. Once the registration time has elapsed, some services including GUI access are restricted until registration is complete.

- When you skip the registration step, you will see a notice displaying the remaining time before the registration deadline.

<!-- page 19 -->

**7.** Specify the FortiAnalyzer hostname.

**8.** Click *Next* to continue. **9.** Upgrade your device firmware. FortiAnalyzer will automatically check to determine if there is new firmware available for your device.

- When a new firmware version is available for your device on FortiGuard, the *Upgrade Firmware* option in the wizard indicates that a new version is available, and you can optionally choose to upgrade to the new firmware version.

<!-- page 20 -->

- If you are already on the latest available version, a message indicates that your firmware version is up to date.

**10.** Click *Finish* to complete the setup wizard. If any setup steps were skipped, the FortiAnalyzer Setup Wizard will be displayed again each time you log into the FortiAnalyzer until setup is completed.

## Activating VM licenses

If you are logging in to a FortiAnalyzer VM for the first time by using the GUI, you are required to activate a purchased license or activate a trial license for the VM. Before activating your license on FortiAnalyzer, you must register it on FortiCloud. See Registering Assets.

**To activate a license for FortiAnalyzer VM:**

**1.** On the management computer, start a supported web browser and browse to `https://<ip address>` for the FortiAnalyzer VM. The login dialog displays.

<!-- page 21 -->

**2.** Take one of the following actions:

| **Action** | **Description** |
|---|---|
| **Free Trial** | If a valid license is not associated with your FortiCloud account, you can start a free trial license. **1.** In the *Account ID/Email* field, enter the account ID or email for your FortiCloud account. **2.** In the *Password* field, enter the password for your FortiCloud account. **3.** Select *Free Trial*, and then click *Login with FortiCloud*. FortiAnalyzer connects to FortiCloud to get the trial license. The system will restart to apply the trial license. **4.** Read and accept the license agreement. For more information, see the *FortiAnalyzer VM Trial License Guide*. |
| **Activate License** | If you have a license certificate, you can activate the license using the registration code. **1.** In the *Account ID/Email* field, enter the account ID or email for your FortiCloud account. **2.** In the *Password* field, enter the password for your FortiCloud account. **3.** Select *Activate License*, and then click *Login with FortiCloud*. FortiAnalyzer connects to FortiCloud, and the license agreement is displayed. **4.** In the *Registration Code* field, enter the registration code included in your license certificate. **5.** In the *IP Address* field, enter the static IP address used for the FortiAnalyzer VM. **6.** Read and accept the license agreement. |
| **Action** | **Description** |
|  | For more information, see the FortiCloud Services Asset Management Admin Guide in the Fortinet Document Library. |
| **Register with** **FortiCloud** | If you do not have a FortiCloud account, you can create one. **1.** Click *Register with FortiCloud*. **2.** Follow steps to create a new FortiCloud account. For more information, see the FortiCloud Account User Guide in the Fortinet Document Library. **3.** Once created, you can proceed to activate a license or a free trial for the FortiAnalyzer VM. |
| **Upload License** | If you have the license file (.lic), you can upload the license. **1.** Click *Upload License*. **2.** Click *Browse* to upload the license file, or drag it onto the field. **3.** Click *Upload*. After the license file is uploaded, the system will restart to verify it. This may take a few moments. **Download your license** To download the license file, log in to FortiCloud, and go to *Asset* *Management* > *Products > Product List*, click the product serial number, and download the license from the *Product Information* widget. For more information, see the FortiCloud Services Asset Management Admin Guide in the Fortinet Document Library. If you are using this method to license the device in an air-gap environment, see Licensing FortiAnalyzer in an air-gap environment on page 607 |

> **Download your license** To download the license file, log in to FortiCloud, and go to *Asset* *Management* > *Products > Product List*, click the product serial number, and download the license from the *Product Information* widget. For more information, see the FortiCloud Services Asset Management Admin Guide in the Fortinet Document Library.

<!-- page 22 -->
