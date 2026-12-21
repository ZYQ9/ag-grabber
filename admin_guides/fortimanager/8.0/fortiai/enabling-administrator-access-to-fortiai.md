---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiAI"
title: "Enabling administrator access to FortiAI"
pages: [975, 981]
---

# Enabling administrator access to FortiAI

<!-- page 975 -->

FortiAI licenses allow up to 3 local administrators to access the FortiAI assistant on all platforms. FortiAI capabilities can only be enabled for local administrators.

<!-- page 976 -->

This topic provides information on enabling FortiAI for an administrator when FortiAI has been licensed for the FortiManager. You can further control or restrict access to FortiAI and control FortiAI capabilities by using role-based access controls. For more information, see Role-based access control for FortiAI on page 976.

**To enable administrator access to FortiAI:**

**1.** Ensure that you have a valid license for FortiAI. **2.** Go to *System Settings > Administrators* and create or edit a local administrator. **3.** Set the *FortiAI User* field to the *ON* position, and click *OK* to save the changes.

When attempting to enable FortiAI access on more than three administrators or on a non-local user, an error message is displayed.

**To configure administrator access to FortiAI in the CLI:**

**1.** In the FortiManager CLI, use the following commands to enable or disable this feature for an admin:

```
config system admin user
    edit <administrator>
        set fortiai {disable | enable}
```

## Role-based access control for FortiAI

FortiManager provides granular control over FortiAI access and functionality through role-based access control (RBAC) settings, ensuring compliance and security for different organizational needs.

<!-- page 977 -->

**Key RBAC options for FortiAI include:**

| **RBAC Feature** | **Description** |
|---|---|
| Enable or disable FortiAI | You can enable or disable FortiAI features globally using the following CLI commands: `config system global` `set ai-mode enable` `end` You can confirm when AI features are disabled using the following diagnose command. `diagnose system aiserver test` |
| Configure per-admin FortiAI access | FortiAI access is enabled or disabled individually for each administrator account, allowing for selective adoption within the organization. For more information, see Enabling administrator access to FortiAI on page 975. |
| Set admin profile permissions for granular control over FortiAI capabilities | When FortiAI access is granted to an administrator, the scope of actions that FortiAI is able to perform for that administrator is determined by the admin profile settings. This ensures that FortiAI operations align with the user's authorized capabilities. For more information on admin profile permissions, see Permissions on page 1290. |

The following example demonstrates how admin profiles with different access rights can be used to control the functionality available to administrators using FortiAI.

**Example: Restricting the ability to save scripts created using FortiAI**

**1.** Log in to FortiManager using the default "admin" user which is assigned to the *Super_User Admin Profile*, and open the FortiAI drawer. **2.** Ask the FortiAI assistant to "Create a script to create an admin user."

<!-- page 978 -->

**3.** Click the *Save Script* or *Save CLI Template* buttons in the FortiAI response.

The script can be saved to FortiManager by the administrator because the *Super_User* admin profile assigned to "admin" includes *Read-Write* permissions for *Script Access* and *Provisioning Templates*.

<!-- page 979 -->

**4.** Create a new administrator named "admin2" and assign them to an admin profile which restricts *Provisioning Templates* and *Script Access* to *Read-Only* permissions.

<!-- page 980 -->

**5.** Log in to FortiManager using the "admin2" account and open the FortiAI drawer. **6.** Ask the FortiAI assistant to "Create a script to create an admin user." **7.** Click the *Save Script* or *Save CLI Template* buttons in the FortiAI response.

The admin cannot save the code as a script or CLI template because "admin2" has *Read-Only* permissions for *Script Access* and *Provisioning Templates*, and script and provisioning template creation requires *Read-*

<!-- page 981 -->

*Write* privileges.
