---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "System"
title: "Replacement message groups"
pages: [4380, 4383]
---

# Replacement message groups

<!-- page 4380 -->

Replacement message groups allow users to customize replacement messages for individual policies and profiles. They are available both globally and in individual VDOMs. Global entries are read-only when viewed from within a VDOM, to prevent accidental modification of Global configurations in a VDOM.

There are two types of replacement message groups:

| **Type** | **Usage** | **Customizable categories** |
|---|---|---|
| utm | Used with UTM settings in firewall policies. | • admin • alertmail • custom-message • fortiguard-wf • ftp • http • icap • mail • nac-quar • spam • sslvpn • traffic-quota • utm • webproxy |
| auth | Used with authentication pages in firewall policies. | • auth • webproxy |

The messages added to a group do not need to be customized. The message body content, header type, and format will use the default values if not customized.

**To make replacement message groups visible in the GUI:**

```
config system global
    set gui-replacement-message-groups enable
end
```

## Example

In the following example, two replacement message groups are created. The UTM message group includes custom mail-related messages and is assigned to an email filter profile. The authentication message group has a custom authentication success message that is applied to a proxy-based firewall policy that has an assigned email filter profile.

<!-- page 4381 -->

**To create replacement message groups in the GUI:**

**1.** Create the *Security* replacement message group: **a.** Go to *System > Replacement Message Groups*. **b.** Click *Create New*. **c.** For *Name*, enter *newutm*. Global-scope group names must begin with the *g-* prefix. **d.** In the *Comments* field, enter *UTM message group*. **e.** For *Group Type*, select *Security*. **f.** Click *OK*.

**2.** Customize the replacement messages in the *newutm* group: **a.** Go to *System > Replacement Message Groups*. **b.** Edit the *newutm* group. **c.** Select the *Partial Email Block Message*.

**d.** Edit the message and click *Save*. **e.** Select the *ASE Block Message*. **f.** Edit the message and click *Save*. **3.** Create the *Authentication* replacement message group: **a.** Go to *System > Replacement Message Groups*. **b.** Click *Create New*. **c.** For *Name*, enter *newauth*. **d.** In the *Comments* field, enter *Authentication message group*. **e.** For *Group Type*, select *Authentication*.

<!-- page 4382 -->

**f.** Click *OK*. **4.** Apply the *newutm* replacement message group to an email filter profile in the CLI:

```
config emailfilter profile
    edit "newmsgs"
        set replacemsg-group "newutm"
    next
end
```

**5.** Apply the *newauth* replacement message group and the email filter profile to a firewall policy in the CLI:

```
config firewall policy
    edit 1
        ...
        set replacemsg-override-group "newauth"
        set emailfilter-profile "newmsgs"
        ...
    next
end
```

**To create replacement message groups in the CLI:**

**1.** Create the replacement message groups:

```
config system replacemsg-group
    edit "newutm"
        set comment "UTM message group"
        set group-type utm
        config mail
            edit "partial"
                set buffer "Fragmented emails are blocked, sorry."
            next
        end
        config spam
            edit "smtp-spam-ase"
                set buffer "This message has been blocked because ASE reports it as spam.
You\'re welcome."
            next
        end
    next
    edit "newauth"
        set comment 'Authentication message group'
        set group-type auth
        config auth
            edit "auth-success-msg"
                set buffer "Welcome to the firewall. Your authentication has been accepted,
please reconnect."
            next
        end
    next
end
```

<!-- page 4383 -->
**2.** Apply the message group to the email filter:

```
config emailfilter profile
    edit "newmsgs"
        set replacemsg-group "newutm"
    next
end
```

**3.** Apply the email filter and message group to the policy:

```
config firewall policy
    edit 1
        ...
        set replacemsg-override-group "newauth"
        set emailfilter-profile "newmsgs"
        ...
    next
end
```
