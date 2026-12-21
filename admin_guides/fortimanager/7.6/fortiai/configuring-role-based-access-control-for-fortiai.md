---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "FortiAI"
title: "Configuring role-based access control for FortiAI"
pages: [909, 913]
---

# Configuring role-based access control for FortiAI

<!-- page 909 -->

FortiManager provides granular control over FortiAI access and functionality through role-based access control (RBAC) settings, ensuring compliance and security for different organizational needs.

**Key RBAC options for FortiAI include:**

| **RBAC Feature** | **Description** |
|---|---|
| Enable or disable FortiAI | You can enable or disable FortiAI features globally using the following CLI commands: `config system global` `set ai-mode enable` `end` You can confirm when AI features are disabled using the following diagnose command. `diagnose system aiserver test` |
| Configure per-admin FortiAI access | FortiAI access is enabled or disabled individually for each administrator account, allowing for selective adoption within the organization. For more information, see Enabling administrator access to FortiAI on page 867. |
| Set admin profile permissions for granular control over FortiAI capabilities | When FortiAI access is granted to an administrator, the scope of actions that FortiAI is able to perform for that administrator is determined by the admin profile settings. This ensures that FortiAI operations align with the user's authorized capabilities. For more information on admin profile permissions, see Permissions on page 1155. |

The following example demonstrates how admin profiles with different access rights can be used to control the functionality available to administrators using FortiAI.

**Example: Restricting the ability to save scripts created using FortiAI**

**1.** Log in to FortiManager using the default "admin" user which is assigned to the *Super_User Admin Profile*, and open the FortiAI drawer. **2.** Ask the FortiAI assistant to "Create a script to create an admin user." **3.** Click the *Save Script* or *Save CLI Template* buttons in the FortiAI response.

<!-- page 910 -->

The script can be saved to FortiManager by the administrator because the *Super_User* admin profile assigned to "admin" includes *Read-Write* permissions for *Script Access* and *Provisioning Templates*.

<!-- page 911 -->

**4.** Create a new administrator named "admin2" and assign them to an admin profile which restricts *Provisioning Templates* and *Script Access* to *Read-Only* permissions.

**5.** Log in to FortiManager using the "admin2" account and open the FortiAI drawer. **6.** Ask the FortiAI assistant to "Create a script to create an admin user." **7.** Click the *Save Script* or *Save CLI Template* buttons in the FortiAI response.

<!-- page 912 -->

The admin cannot save the code as a script or CLI template because "admin2" has *Read-Only* permissions for *Script Access* and *Provisioning Templates*, and script and provisioning template creation requires *Read-* *Write* privileges.

<!-- page 913 -->
