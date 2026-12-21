---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Setting up FortiAnalyzer"
title: "Connecting to the GUI"
pages: [13, 22]
---

# Connecting to the GUI

<!-- page 13 -->

The FortiAnalyzer unit can be configured and managed using the GUI or the CLI. This section will step you through connecting to the unit via the GUI.

If you are connecting to the GUI for a FortiAnalyzer virtual machine (VM) for the first time, you are required to activate a license. See Activating VM licenses on page 20.

**To connect to the GUI:**

**1.** Connect the FortiAnalyzer unit to a management computer using an Ethernet cable. **2.** Configure the management computer to be on the same subnet as the internal interface of the FortiAnalyzer unit:

- IP address: `192.168.1.X`

- Netmask: `255.255.255.0` **3.** On the management computer, start a supported web browser and browse to `https://192.168.1.99`. The login dialog box is displayed. **4.** Type admin in the *Name* field, leave the *Password* field blank, and click *Login*. The *FortiAnalyzer Setup* wizard is displayed. **5.** Click *Begin* to start the setup process. See FortiAnalyzer Setup wizard on page 14. The *Later* option is available for certain steps in the wizard, allowing you to postone steps. The *Register* *with FortiCare* step cannot be skipped and must be completed before you can access the FortiAnalyzer appliance or VM. **6.** If ADOMs are enabled, the *Select an ADOM* pane is displayed. Click an ADOM to select it.

<!-- page 14 -->

The FortiAnalyzer home page is displayed. **7.** Click a tile to go to that pane. For example, click the *Device Manager* tile to go to the *Device Manager* pane. See also GUI overview on page 34.

If the network interfaces have been configured differently during installation, the URL and/or permitted administrative access protocols (such as HTTPS) may no longer be in their default state.

For information on enabling administrative access protocols and configuring IP addresses, see Configuring network interfaces on page 502.

If the URL is correct and you still cannot access the GUI, you may also need to configure static routes. For details, see Static routes on page 504.

After logging in for the first time, you should create an administrator account for yourself and assign the *Super_* *User* profile to it. Then you should log into the FortiAnalyzer unit by using the new administrator account. See Managing administrator accounts on page 582 for information.

## FortiAnalyzer Setup wizard

When you log in to FortiAnalyzer, the FortiAnalyzer Setup wizard is displayed to help you set up FortiAnalyzer by performing the following actions:

- Registering with FortiCare and enabling FortiCare single sign-on

- Specifying the hostname

- Changing your password

- Upgrading firmware (when applicable)

You can choose whether to complete the wizard now or later.

The FortiAnalyzer Setup wizard requires that you complete the *Register with FortiCare* step before you can access the FortiAnalyzer appliance or VM.

When actions are complete, a green checkmark displays beside them in the wizard, and the wizard no longer displays after you log in to FortiAnalyzer.

<!-- page 15 -->

This topic describes how to use the *FortiAnalyzer Setup* wizard.

**To use the FortiAnalyzer setup wizard:**

**1.** Log in to FortiAnalyzer. The *FortiAnalyzer Setup* dialog box is displayed. **2.** Click *Begin* to start the setup process now. Alternately, click *Later* to postpone the setup tasks. Some tasks cannot be postponed. **3.** When prompted, register with FortiCare and enable FortiCare single sign-on. You must complete the *Register with FortiCare* step before you can access the FortiAnalyzer appliance or VM.

When using FortiAnalyzer in an air-gapped environment, you must manually import your *Entitlement File*. See Licensing in an air-gap environment on page 574.

<!-- page 16 -->

**4.** When prompted, specify the hostname.

<!-- page 17 -->

**5.** In the *Hostname* box, type a hostname. **6.** Click *Next*. **7.** When prompted, change your password.

<!-- page 18 -->

By default, the password must be at least 8 characters and must contain uppercase letter(s), lowercase letter(s), number(s), and special character(s). For more information about the password policy, see Password policy on page 617.

**a.** In the *Confirm Password* box, type the new password again. **b.** Click *Next*. **8.** When a new firmware version is available for your device on FortiGuard, the *Upgrade Firmware* option in the wizard indicates that a new version is available, and you can click *Next* to upgrade to the new firmware, or *Later* to upgrade later. **9.** Configuration of a backup strategy is recommended as part of the initial configuration of your FortiAnalyzer. When prompted, you can optionally configure your backup settings.

<!-- page 19 -->

**a.** *Automatic System Backup* is enabled by default. Configure the following to specify your backup settings, or disable automatic backups.

- In *Backup Configuration File to*, configure where the backup file will be sent.

- In *Backup Frequency*, select when the day(s) and time for the backup to be performed.

- In *Encryption*, set an encryption password. **10.** Complete the setup by clicking *Finish*.

<!-- page 20 -->

You are logged in to FortiAnalyzer.

## Activating VM licenses

If you are logging in to a FortiAnalyzer VM for the first time by using the GUI, you are required to activate a purchased license or activate a trial license for the VM. Before activating your license on FortiAnalyzer, you must register it on FortiCloud. See Registering Assets.

**To activate a license for FortiAnalyzer VM:**

**1.** On the management computer, start a supported web browser and browse to `https://<ip address>` for the FortiAnalyzer VM. The login dialog displays.

<!-- page 21 -->

**2.** Take one of the following actions:

| **Action** | **Description** |
|---|---|
| **Free Trial** | If a valid license is not associated with your FortiCloud account, you can start a free trial license. **1.** In the *Account ID/Email* field, enter the account ID or email for your FortiCloud account. **2.** In the *Password* field, enter the password for your FortiCloud account. **3.** Select *Free Trial*, and then click *Login with FortiCloud*. FortiAnalyzer connects to FortiCloud to get the trial license. The system will restart to apply the trial license. **4.** Read and accept the license agreement. For more information, see the *FortiAnalyzer VM Trial License Guide*. |
| **Activate License** | If you have a license certificate, you can activate the license using the registration code. **1.** In the *Account ID/Email* field, enter the account ID or email for your FortiCloud account. **2.** In the *Password* field, enter the password for your FortiCloud account. **3.** Select *Activate License*, and then click *Login with FortiCloud*. FortiAnalyzer connects to FortiCloud, and the license agreement is displayed. **4.** In the *Registration Code* field, enter the registration code included in your license certificate. **5.** In the *IP Address* field, enter the static IP address used for the FortiAnalyzer VM. **6.** Read and accept the license agreement. For more information, see the FortiCloud Services Asset Management Admin Guide in the Fortinet Document Library. |
| **Action** | **Description** |
| **Register with** **FortiCloud** | If you do not have a FortiCloud account, you can create one. **1.** Click *Register with FortiCloud*. **2.** Follow steps to create a new FortiCloud account. For more information, see the FortiCloud Account User Guide in the Fortinet Document Library. **3.** Once created, you can proceed to activate a license or a free trial for the FortiAnalyzer VM. |
| **Upload License** | If you have the license file (.lic), you can upload the license. **1.** Click *Upload License*. **2.** Click *Browse* to upload the license file, or drag it onto the field. **3.** Click *Upload*. After the license file is uploaded, the system will restart to verify it. This may take a few moments. To download the license file, go to the Fortinet Technical Support site (https://support.fortinet.com/), and use your FortiCloud credentials to log in. Go to *Asset* > *Manage/View Products*, then click the product serial number. For more information, see the FortiCloud Services Asset Management Admin Guide in the Fortinet Document Library. If you are using this method to license the device in an air-gap environment, see Licensing in an air-gap environment on page 574 |

<!-- page 22 -->
