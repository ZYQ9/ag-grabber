---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Setting up FortiManager"
title: "Connecting to the GUI"
pages: [16, 24]
---

# Connecting to the GUI

<!-- page 16 -->

The FortiManager unit can be configured and managed using the GUI or the CLI. This section describes how to connect to FortiManager using the GUI.

If you are connecting to the GUI for a FortiManager virtual machine (VM) for the first time, you are required to activate a license. See Activating VM licenses on page 22.

**To connect to the GUI:**

**1.** Connect the FortiManager unit to a management computer using an Ethernet cable. **2.** Configure the management computer to be on the same subnet as the internal interface of the FortiManager unit:

- IP address: `192.168.1.X`

- Netmask: `255.255.255.0` **3.** On the management computer, start a supported web browser and browse to `https://192.168.1.99`. The login dialog box is displayed. **4.** Log in with your username and password. The default username is admin and the default password is blank. When logging in with the default account, you will be prompted to change your password. The *FortiManager Setup Wizard* is displayed.

<!-- page 17 -->

**5.** Complete or skip the steps included in the FortiManager Setup Wizard. See FortiManager Setup wizard on page 17 for more information.

**Register to FortiCare**

You must complete the registration to FortiCare within 7 days to maintain full access to all services. The seven-day setup period starts when the FortiManager is first powered up and counts down while the device is powered up. The setup period reflects the cumulative device uptime and ends after seven days or when the FortiManager is registered to FortiCare, whichever occurs first. Once the registration time has elapsed, some services including GUI access are restricted until registration is complete.

**6.** If ADOMs are enabled, the *Select an ADOM* pane is displayed. Click an ADOM to select it. The FortiManager home page is displayed. **7.** Select an item in the tree menu to go to that page. For example, click *Device Manager* to go to the *Device* *Manager* page. See also GUI overview on page 38.

If the network interfaces have been configured differently during installation, the URL and/or permitted administrative access protocols (such as HTTPS) may no longer be in their default state.

For information on enabling administrative access protocols and configuring IP addresses, see Configuring network interfaces on page 1167.

If the URL is correct and you still cannot access the GUI, you may also need to configure static routes. For details, see Static routes on page 1170.

When the system is busy during a database upgrade or rebuild, you will receive a message in the GUI log-in pane. The message will include the estimated completion time.

After logging in for the first time, you should create an administrator account for yourself and assign the *Super_* *User* profile to it. Then you should log into the FortiManager unit by using the new administrator account. See Managing administrator accounts on page 1254 for information.

## FortiManager Setup wizard

When you log in to FortiManager, the FortiManager Setup Wizard is displayed to help you set up FortiManager by performing the following actions:

- Network Configuration

- Registering with FortiCare

- Specifying the device hostname

- Upgrading firmware (when applicable)

<!-- page 18 -->

You can choose whether to complete actions in the setup wizard immediately or skip steps and complete them later.

**Registering with FortiCare**

You must complete the registration to FortiCare within 7 days to maintain full access to all services. The seven-day setup period starts when the FortiManager is first powered up and counts down while the device is powered up. The setup period reflects the cumulative device uptime and ends after seven days or when the FortiManager is registered to FortiCare, whichever occurs first. Once the registration time has elapsed, some services including GUI access are restricted until registration is complete.

When each action is complete, a green checkmark displays beside them in the wizard. When all actions have been completed, the wizard will no longer be displayed when you log in.

This topic describes how to use the *FortiManager Setup* wizard.

**To use the FortiManager Setup Wizard:**

**1.** Log in to FortiManager. The *FortiManager Setup Wizard* is displayed. **2.** Verify the network configuration. FortiManager will automatically verify the network connection to determine if the device can access the internet and FortiCare server. The current network connectivity is displayed in the graphic at the top of the page.

**3.** (Optional) You can click *Configure* to update your network settings, including a port's mode, IP address, default gateway, and DNS settings.

<!-- page 19 -->

**4.** Click *Next* to continue or skip this step. **5.** Register the FortiManager with FortiCare. You can register with FortiCare using one of the following methods:

- **Register with FortiCloud account** (Default): Enter your FortiCloud account details and your registration information, and click *Register*. This method requires that your device can access the FortiCare server.

- **Import the Entitlement File**: Enable the *Import the Entitlement File* toggle, and add your FortiManager entitlement file. This method can be used when registering a FortiManager that is operating in an air-gapped environment (no access to the FortiCare server). For more information, see Licensing FortiManager in an air-gap environment on page 1068 and Requesting account entitlement files on page 1071.

<!-- page 20 -->

**6.** Click *Next* to continue or to skip registration.

- You must complete the registration to FortiCare within 7 days to maintain full access to all services. The seven-day setup period starts when the FortiManager is first powered up and counts down while the device is powered up. The setup period reflects the cumulative device uptime and ends after seven days or when the FortiManager is registered to FortiCare, whichever occurs first. Once the registration time has elapsed, some services including GUI access are restricted until registration is complete.

- When you skip the registration step, you will see a notice displaying the remaining time before the registration deadline.

<!-- page 21 -->

**7.** Specify the FortiManager hostname.

**8.** Click *Next* to continue. **9.** Upgrade your device firmware. FortiManager will automatically check to determine if there is new firmware available for your device.

- When a new firmware version is available for your device on FortiGuard, the *Upgrade Firmware* option in the wizard indicates that a new version is available, and you can optionally choose to upgrade to the new firmware version.

<!-- page 22 -->

- If you are already on the latest available version, a message indicates that your firmware version is up to date.

**10.** Click *Finish* to complete the setup wizard. If any setup steps were skipped, the FortiManager Setup Wizard will be displayed again each time you log into the FortiManager until setup is completed.

## Activating VM licenses

If you are logging in to a FortiManager VM for the first time by using the GUI, you are required to activate a purchased license or activate a trial license for the VM. Before activating your license on FortiManager, you must register it on FortiCloud. See Registering Assets.

**To activate a license for FortiManager VM:**

**1.** On the management computer, start a supported web browser and browse to `https://<ip address>` for the FortiManager VM. The login dialog displays.

<!-- page 23 -->

**2.** Take one of the following actions:

| **Action** | **Description** |
|---|---|
| **Free Trial** | If a valid license is not associated with your FortiCloud account, you can start a free trial license. **1.** In the *Account ID/Email* field, enter the account ID or email for your FortiCloud account. **2.** In the *Password* field, enter the password for your FortiCloud account. **3.** Select *Free Trial*, and then click *Login with FortiCloud*. FortiManager connects to FortiCloud to get the trial license. The system will restart to apply the trial license. **4.** Read and accept the license agreement. For more information, see the *FortiManager VM Trial License Guide*. |
| **Activate License** | If you have a license certificate, you can activate the license using the registration code. **1.** In the *Account ID/Email* field, enter the account ID or email for your FortiCloud account. **2.** In the *Password* field, enter the password for your FortiCloud account. **3.** Select *Activate License*, and then click *Login with FortiCloud*. FortiManager connects to FortiCloud, and the license agreement is displayed. **4.** In the *Registration Code* field, enter the registration code included in your license certificate. **5.** In the *IP Address* field, enter the static IP address used for the FortiManager VM. **6.** Read and accept the license agreement. |
| **Action** | **Description** |
|  | For more information, see the FortiCloud Services Asset Management Admin Guide in the Fortinet Document Library. |
| **Register with** **FortiCloud** | If you do not have a FortiCloud account, you can create one. **1.** Click *Register with FortiCloud*. **2.** Follow steps to create a new FortiCloud account. For more information, see the FortiCloud Account User Guide in the Fortinet Document Library. **3.** Once created, you can proceed to activate a license or a free trial for the FortiManager VM. |
| **Upload License** | If you have the license file (.lic), you can upload the license. **1.** Click *Upload License*. **2.** Click *Browse* to upload the license file, or drag it onto the field. **3.** Click *Upload*. After the license file is uploaded, the system will restart to verify it. This may take a few moments. **Download your license** To download the license file, log in to FortiCloud, and go to *Asset* *Management* > *Products > Product List*, click the product serial number, and download the license from the *Product Information* widget. For more information, see the FortiCloud Services Asset Management Admin Guide in the Fortinet Document Library. If you are using this method to license the device in an air-gap environment, see Licensing FortiManager in an air-gap environment on page 1068 |

> **Download your license** To download the license file, log in to FortiCloud, and go to *Asset* *Management* > *Products > Product List*, click the product serial number, and download the license from the *Product Information* widget. For more information, see the FortiCloud Services Asset Management Admin Guide in the Fortinet Document Library.

<!-- page 24 -->
