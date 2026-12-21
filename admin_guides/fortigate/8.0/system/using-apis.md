---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "System"
title: "Using APIs"
pages: [4544, 4555]
---

# Using APIs

<!-- page 4544 -->

Administrators can use API calls to a FortiGate to:

- Retrieve, create, update, and delete configuration settings

- Retrieve system logs and statistics

- Perform basic administrative actions, such as a reboot or shut down through programming scripts.

## Token-based authentication

FortiGate supports only token-based authentication for API calls. Token-based authentication requires the administrator to generate a token, which is then included in each API request for authentication. A token is automatically generated when a new API administrator is created in FortiOS.

Once the API administrator is created and the token displays, there is no way for the FortiGate to provide this token again. Ensure you record the token, and store it in a safe location; otherwise, you will have to generate a new token.

### Creating the API administrator and generating the API token

When creating an API administrator, it is best practice to provide this account (and the associated token) with the minimum permissions required to complete the function. For example, if you only plan to use API calls to retrieve statistics or information from the FortiGate, the account should have read permissions.

The API administrator account used in this topic's examples has full permissions strictly to illustrate various call types and does not adhere to the preceding recommendation.

See REST API administrator on page 4174 for detailed steps to create a REST API administrator.

## Best Practices

### Using API tokens with a request header

The API token can be included in any REST API request in either the request header or URL parameter. For added security, it is strongly recommended to use API tokens in the request header or transition your applications to include the API token in the request header instead of the URL parameter.

To pass the API token in the request header, the user needs to explicitly add the following field to the request header:

```
Authorization: Bearer <YOUR-API-TOKEN>
```

If the API token must be added to the URL query parameter, then enable the following global setting:

<!-- page 4545 -->

```
config system global
    set rest-api-key-url-query enable
end
```

### Configuring security options when creating a REST API administrator

In addition to using API tokens in the request header, for added security when creating a new REST API administrator, one or more of the following fields should be configured, listed in order of configuration difficulty from easy to difficult:

- **Trusted Hosts** To ensure that only trusted hosts/subnets can access the FortiGate REST API, you should configure the *Trusted Hosts* field when creating a new REST API administrator. You need your *Source Address* to create the trusted host.

- **CORS Allow Origin** Cross Origin Resource Sharing (CORS) allows third-party web apps to make API requests to the FortiGate using the token. For this field, specify the `Access-Control-Allow-Origin` on API responses. If possible, avoid using ‘`*`’.

- **PKI Group** Configure a PKI group to enable peer authentication using certificate matching, which provides an extra layer of security. Both the client certificate and token must match to be granted access to the API. The PKI group is typically specified as the name of a peer group defined under `config user group` which has PKI members. See Configuring a PKI user on page 4105 for details.

### Configuring token expiry

It is possible and a good practice to configure an expiry time for an access token. To do this, after a REST API administrator is created, use the following `execute` command to regenerate the API token and specify an expiry time from 1 - 10080 minutes:

```
# execute api-user generate-key <API username> [expiry in minutes]
```

## Example: Making an API call to retrieve information from FortiGate

The newly created API token is used to query the FortiGate for all firewall addresses. Many applications can be used for this query; this example uses the curl and Postman clients to demonstrate the functionality.

To ensure maximum security when using API tokens, HTTPS is enforced. HTTP cannot be used.

Replace the placeholders below with values for your FortiGate:

<!-- page 4546 -->

- `<FortiGate_address>` is the IP address or hostname of your FortiGate as well as the HTTPS port number (default = 443 and does not need to be explicitly specified).

- `<API-TOKEN>` is the token you generated.

### General API call

One of the simplest API calls is `api/v2/cmdb/firewall/address`, which returns all information about all firewall addresses.

**To make a general API call using curl:**

```
curl --insecure \
-H "Accept: application/json" \
-H "Authorization: Bearer <API-TOKEN>" https://<FortiGate_address>/api/v2/cmdb/firewall/address
```

The backslash (\) allows for multiline commands in curl. You can choose to enter the backslashes or enter the commands into a single wrapping line.

**To make a general API call using Postman:**

**1.** Open the Postman client. **2.** Go to *Settings > General* and turn off *SSL certificate verification*. **3.** Click on *New* and select *HTTP* **4.** In the new request, click on the *Authorization* tab, select *Type* as *Bearer Token* and enter `<YOUR-API-TOKEN>` in the *Token* field. **5.** Enter a URL like the one below:

```
https://<YOUR-FORTIGATE-ADDRESS>/api/v2/cmdb/firewall/address
```

**6.** Click *Send*.

**Results of the general API call:**

curl and Postman display the output similar to the following (output shortened for brevity):

```
{
  "http_method": "GET",
  "size": 17,
  "limit_reached": false,
  "matched_count": 17,
  "next_idx": 16,
  "revision": "bd002ee1735120907182831e7528dc8b",
  "results": [
      {
          "name": "EMS_ALL_UNKNOWN_CLIENTS",
          "q_origin_key": "EMS_ALL_UNKNOWN_CLIENTS",
          "uuid":"********-****-****-****-************"
          "type": "dynamic",
          "route-tag": 0,
          "sub-type": "ems-tag",
          "clearpass-spt": "unknown",
          "macaddr": [],
          "country": "",
          "cache-ttl": 0,
          "sdn": "",
          "fsso-group": [],
          "interface": "",
          "obj-tag": "",
          "obj-type": "ip",
          "tag-detection-level": "",
          "tag-type": "",
          "dirty": "clean",
          "hw-vendor": "",
          "hw-model": "",
          "os": "",
          "sw-version": "",
          "comment": "",
          "associated-interface": "",
          "color": 0,
          "filter": "",
          "sdn-addr-type": "private",
          "node-ip-only": "disable",
          "obj-id": "",
          "list": [],
          "tagging": [],
          "allow-routing": "disable",
          "fabric-object": "disable"
      },
      {
          "name": "EMS_ALL_UNMANAGEABLE_CLIENTS",
          "q_origin_key": "EMS_ALL_UNMANAGEABLE_CLIENTS",
          "uuid":"********-****-****-****-************",
```

<!-- page 4547 -->
### Formatting an API call

Since a general API call for address objects returns a large amount of information, it may be beneficial to format the API call to display certain information using the `format` parameter. In this example, the `format` parameter is used to display the name and comment for each firewall address.

**To use the format parameter in an API call using curl:**

```
curl --insecure \
-H "Accept: application/json" \
-H "Authorization: Bearer <API-TOKEN>" https://<FortiGate_
address>/api/v2/cmdb/firewall/address?format="name|comment"
```

The backslash (\) allows for multiline commands in curl. You can choose to enter the backslashes or enter the commands into a single wrapping line.

<!-- page 4548 -->

**To use the format parameter in an API call using Postman:**

**1.** Open the Postman client. **2.** Go to *Settings > General* and turn off *SSL certificate verification*. **3.** Click on *New* and select *HTTP* **4.** In the new request, click on the *Authorization* tab, select *Type* as *Bearer Token* and enter `<YOUR-API-TOKEN>` in the *Token* field. **5.** Enter a URL like the one below:

```
https://<FortiGate_address>/api/v2/cmdb/firewall/address/? format=name|comment.
```

**6.** Click *Send*.

**Results of the formatted API call:**

curl and Postman display the output similar to the following (output shortened for brevity):

```
{
  "http_method": "GET",
  "size": 17,
  "limit_reached": false,
  "matched_count": 17,
  "next_idx": 16,
  "revision": "bd002ee1735120907182831e7528dc8b",
  "results": [
      {
          "name": "EMS_ALL_UNKNOWN_CLIENTS",
          "q_origin_key": "EMS_ALL_UNKNOWN_CLIENTS",
          "comment": ""
      },
      {
          "name": "EMS_ALL_UNMANAGEABLE_CLIENTS",
          "q_origin_key": "EMS_ALL_UNMANAGEABLE_CLIENTS",
          "comment": ""
      },
      {
          "name": "FABRIC_DEVICE",
          "q_origin_key": "FABRIC_DEVICE",
          "comment": "IPv4 addresses of Fabric Devices."
      },
```

### Filtering an API call

The filter parameter can be used to specify a field and a keyword to limit what results match and are returned by a call. In this example, the preceding call is used with a filter to return only names and comments for address objects with the word `Sales` in the name.

<!-- page 4549 -->

**To use the filter parameter in an API call using curl:**

```
curl --insecure \
-H "Accept: application/json" \
-H "Authorization: Bearer <API-TOKEN>" https://<FortiGate_
address>/api/v2/cmdb/firewall/address?format="name|comment&filter=name=@SSLVPN"
```

The backslash (\) allows for multiline commands in curl. You can choose to enter the backslashes or enter the commands into a single wrapping line.

**To use the filter parameter in an API call using Postman:**

**1.** Open the Postman client. **2.** Go to *Settings > General* and turn off *SSL certificate verification*. **3.** Click on *New* and select *HTTP* **4.** In the new request, click on the *Authorization* tab, select *Type* as *Bearer Token* and enter `<YOUR-API-TOKEN>` in the *Token* field. **5.** Enter a URL like the one below:

```
https://<FortiGate_address>/api/v2/cmdb/firewall/address/?
format=name|comment&filter=name=@SSLVPN.
```

**6.** Click *Send*.

**Results of the formatted API call:**

curl and Postman display the output similar to the following (output shortened for brevity):

```
{
  "http_method": "GET",
  "size": 17,
  "limit_reached": false,
  "matched_count": 1,
  "next_idx": 5,
  "revision": "bd002ee1735120907182831e7528dc8b",
  "results": [
      {
          "name": "SSLVPN_TUNNEL_ADDR1",
          "q_origin_key": "SSLVPN_TUNNEL_ADDR1",
          "comment": ""
      }
  ],
  "vdom": "root",
  "path": "firewall",
  "name": "address",
  "status": "success",
  "http_status": 200,
  "serial": "****************",
  "version": "******",
  "build": ****}
```

<!-- page 4550 -->
For a complete list of API calls, see the Fortinet KYC Network (FKYC). A subscription is required to access the FKYC.

## Example: Managing firmware for FortiGate extended devices

Firmware upgrades for extended FortiGate devices (FortiSwitch, FortiAP, FortiExtender) can now be controlled using several new REST APIs on the FortiGate from a RESTful API Client, such as FortiManager.

```
[POST] /api/v2/monitor/firmware/extension-device/upload-image
[POST] /api/v2/monitor/firmware/extension-device/download-image
[GET] /api/v2/monitor/firmware/extension-device/image-list
[DELETE] /api/v2/monitor/firmware/extension-device/image
[POST] /api/v2/monitor/firmware/extension-device/trigger-update
[GET] /api/v2/monitor/firmware/extension-device/update-status
```

### Example

Upload a firmware image for an extended device using FortiManager or a RESTful API client, and the FortiGate will store the image locally and return an image_id. The FortiManager or RESTful API client can then retrieve the status of the stored firmware image, download or delete the image, and trigger an update for the extended device.

<!-- page 4551 -->

**To use the API to manage firmware for extended devices:**

**1.** Upload an extended device image to get an image_id:

| **Required parameters** | **Description** |
|---|---|
| type | Extension device type: `fortiap`, `fortiswitch`, or `fortiextender`. |
| upload_file | The image .out file to be uploaded In this example, the FortiAP image file will be sent to FortiGate by the Client in the following `Content-Type`: `Content-Type: multipart/form-data; boundary=---------------------` `-----139324056057982302494471` `Content-Length: 47943224` |

Returns an object with the following fields:

| **Field** | **Description** |
|---|---|
| major | Parsed major version of the firmware file. |
| minor | Parsed minor version of the firmware file. |
| patch | Parsed patch version of the firmware file. |
| build | Parsed build number of the firmware file. |
| type | Type of extension-device. |
| platform | Platform that the firmware file is for. |
| image_id | The firmware file identifier. |

**Example**

```
POST /api/v2/monitor/firmware/extension-device/upload-image
```

Form-data

```
{
"type": "fortiap",
"upload_file": "FAP_831F-v7-build1032-FORTINET.out"
}
```

Returns 200 OK with the specific `image_id`.

```
{
    "http_method": "POST",
    "results": {
        "image_id": "EXTDEV_IMG_lhYx96",
        "major": 7,
        "minor": 6,
        "patch": 3,
        "build": 1032,
        "platform": "FP831F",
        "type": "fortiap"
    },
    "path": "firmware",
    "name": "extension-device",
    "action": "upload-image",
...
}
```

<!-- page 4552 -->
**2.** Download the image by specifying the image_id:

| **Required parameters** | **Description** |
|---|---|
| type | Extension device type: `fortiap`, `fortiswitch`, or `fortiextender`. |
| image_id | Image ID to download. |

Returns the same thing as `/api/v2/monitor/firmware/extension-device/upload-image`.

**Example**

```
POST /api/v2/monitor/firmware/extension-device/download-image
```

Payload

```
{
"type": "fortiap",
"image_id": "EXTDEV_IMG_lhYx96"
}
```

Returns 200 OK with the downloaded image. **3.** Get a list of uploaded extension-device firmware files: Returns an array of objects with fields that correspond to the returned object of the upload-image endpoint.

**Example**

```
GET /api/v2/monitor/firmware/extension-device/image-list
```

Returns 200 OK with `image_ids` of uploaded images

```
{
    "http_method": "GET",
    "results": [
        {
            "image_id": "EXTDEV_IMG_lhYx96",
            "type": "fortiap",
           ...
        }
    ],
    "path": "firmware",
    "name": "extension-device",
    "action": "image-list",
...
}
```

<!-- page 4553 -->
**4.** Delete an uploaded firmware file using its image ID:

| **Required parameters** | **Description** |
|---|---|
| image_id | Image ID of the firmware file to be deleted. It can be multiple IDs, such as `?image_id=image_id1&image_id=image_` `id2&image_id=image_id3`. |

**Example**

```
DELETE /api/v2/monitor/firmware/extension-device/image?image-id=EXTDEV_IMG_lhYx96
```

Returns 200 OK

```
{
    "http_method": "DELETE",
    "status": "success",
    "http_status": 200,
   ...
}
```

**5.** Trigger update for the uploaded extension-device with image_id, serial, and type:

| **Required parameters** | **Description** |
|---|---|
| image_id | The image ID to use for upgrading. |
| serial | Serial number of the extension device to be upgraded. It can be multiple values, either by specifying query parameters, `?serial=serial1&serial=serial2&serial=serial3`, or by creating a POST body, `{ serial: ['serial1', 'serial2', 'serial'] }`. |
| type | Type of extension-device. |

Returns an object where the key is the serial number, and the value is any of the following:

| **Value** | **Description** |
|---|---|
| device not found | Extension device not found. |
| success | Successfully added an entry to the `system.device-upgrade` table. Upgrade should be on the way. |
| failed | Encountered an issue adding a new entry to the `system.device-upgrade` table. Will not be upgraded. |
| device already upgrading | An entry already exists in the `system.device-upgrade` table that is not in the End state (upgrade pending). |
| platform mismatch | If the firmware referenced by the specified image ID does not match the platform of the extension device. |
| **Value** | **Description** |
| wrong device type | If triggering the update for the wrong device type. |

<!-- page 4554 -->

**Example**

```
POST /api/v2/monitor/firmware/extension-device/trigger-update
```

Payload

```
{
"image_id": "EXTDEV_IMG_lhYx96",
"serial": "FP831FTF23006968",
"type": "fortiap"
}
```

Returns 200 OK

```
{
    "http_method": "POST",
    "results": {
        "FP831FTF23006968": "success"
    },
    "vdom": "vdom1",
    "path": "firmware",
    "name": "extension-device",
    "action": "trigger-update",
    "status": "success",
    "serial": "FG4H1FT922902448",
...
}
```

**6.** Get update status, returns the status of the upgrades:

| **Optional parameter** | **Description** |
|---|---|
| serial | Serial number of the extension device whose status will be returned. It can be multiple values, such as `?serial=serial1&serial=serial2` If not defined, it will return the status of all extension-device upgrades. |

A list of devices and other information is returned.

| **Returned parameters** | **Description** |
|---|---|
| serial | Serial number of the extension device. |
| image_id | The image ID that was used in the upgrade. |
| status | The status of the upgrade; similar to the status defined in the `system.device-upgrade`. |

<!-- page 4555 -->

**Example**

```
GET /api/v2/monitor/firmware/extension-device/update-status
```

Returns 200 OK

```
{
    "http_method": "GET",
    "results": [
        {
            "image_id": "EXTDEV_IMG_lhYx96",
            "serial": "FP831FTF23006968",
            "status": "success"
        }
,
    "path": "firmware",
    "name": "extension-device",
    "action": "update-status",
    "status": "success",
    ...
}
```
