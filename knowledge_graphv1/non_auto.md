# United States Patent

# Patent No.: US 8,234,119 B2

# Date of Patent: Jul. 31, 2012

# Inventors:

Vishal Dhawan, Centreville, VA (US); Timothy M. Price, Rockville, MD (US)

# Notice:

Subject to any disclaimer; the term of this patent is extended or adjusted under 35 U.S.C. 154(b) by 0 days.

# Application No.: 13/355,840

# Filed: Jan. 23, 2012

# Prior Publication Data

US 2012/0123785 A1 May 17, 2012

# Related U.S. Application Data

Continuation of application No. 12/943,510, filed on Nov. 10, 2010, which is a continuation of application No. 11/514,116, filed on Sep. 1, 2006, now abandoned.

Provisional application No. 60/712,808, filed on Sep. 1, 2005.

# Int. Cl.

G01L 9/00 (2006.01)

G01L 19/00 (2006.01)

# U.S. Cl.

704/270

# Field of Classification Search

704/270, 704/270.1

# References Cited

|U.S. PATENT DOCUMENTS| | |
|---|---|---|
|5,073,923 A|12/1991|Offers et al.|
|5,323,444 A|6/1994|Ertz et al.|
|6,334,103 B1|12/2001|Surace et al.|
|6,408,272 B1|6/2002|White et al.|
|6,636,831 B1|10/2003|Profit, Jr. et al.|
|6,738,743 B2|5/2004|Sharma et al.|
|6,757,781 B2|6/2004|Williams et al.|
|6,829,334 B1|12/2004|Zirngibl et al.|
|6,882,974 B2|4/2005|James et al.|

# ABSTRACT

A distributed voice applications system includes a voice applications rendering agent and at least one voice applications agent that is configured to provide voice applications to an individual user. A management system may control and direct the voice applications rendering agent to create voice applications that are personalized for individual users based on user characteristics, information about the environment in which the voice applications will be performed, prior user interactions and other information. The voice applications agent and components of customized voice applications may be resident on a local user device which includes a voice browser and speech recognition capabilities. The local device, voice applications rendering agent and management system may be interconnected via a communications network.

# Claims

22 Claims, 21 Drawing Sheets
---
# U.S. PATENT DOCUMENTS

|2006/0122840 A1|6/2006|Anderson et al.|
|---|---|---|
|2006/0293897 A1|12/2006|White et al.|
|2003/0007609 A1|1/2003|Yuen et al.|
|2003/0068999 A1|4/2003|Casali et al.|
|2003/0144005 A1|7/2003|Videtich|
|2003/0233238 A1|12/2003|Creamer et al.|
|2004/0006471 A1|1/2004|Chiu|
|2004/0006476 A1|1/2004|Chiu|
|2004/0010412 A1|1/2004|Chiu|
|2004/0068364 A1|4/2004|Zhao et al.|
|2004/0151285 A1|8/2004|Sychta|
|2004/0163073 A1|8/2004|Krzyzanowski et al.|
|2004/0230689 A1|11/2004|Loveland|
|2005/0091057 A1|4/2005|Phillips et al.|
|2005/0135338 A1|6/2005|Chiu et al.|
|2005/0141679 A1|6/2005|Zirngibl et al.|
|2005/0163136 A1|7/2005|Chiu et al.|
|2005/0234720 A1|10/2005|Paillet et al.|
|2005/0283367 A1|12/2005|Ativanichayaphong et al.|
|2006/0047511 A1|3/2006|Hussain|
|2006/0069701 A1|3/2006|O'Rourke, III|

# FOREIGN PATENT DOCUMENTS

|WF 96/20448|7/1996|
|---|---|
|WO 01/45086|6/2001|

# OTHER PUBLICATIONS

U.S. Appl. No. 12/717,888, filed Mar. 4, 2010.

U.S. Appl. No. 12/717,875, filed Mar. 4, 2010.

U.S. Appl. No. 12/717,858, filed Mar. 4, 2010.

U.S. Appl. No. 12/717,854, filed Mar. 4, 2010.

U.S. Appl. No. 12/717,839, filed Mar. 4, 2010.

U.S. Appl. No. 12/717,897, filed Mar. 4, 2010.

U.S. Appl. No. 12/717,881, filed Mar. 4, 2010.

U.S. Appl. No. 12/717,826, filed Mar. 4, 2010.

U.S. Appl. No. 12/717,865, filed Mar. 4, 2010.

Supplementary European Search Report issued in EP Appl. 06802900.8 on Apr. 13, 2010.
---
# U.S. Patent

# US 8,234,119 B2

Jul. 31, 2012

Sheet 1 of 21

|1010|USER|TELEPHONE|
|---|---|---|
|1010|USER|TELEPHONE|
|1010|USER|TELEPHONE|
|1040|1010|USER|
|1010|USER|TELEPHONE|
|1060|060|CENTRAL|
|WOCE|VOICE|TELEPHONE|
|USSR|TELEPHONE|SERVICES|
|1010|TELEPHONE|SERVICES|
|SERVICES|PLATFORM| |
|TELEPHONE|USER|SERVICES|
|100|1010|USER|
|USER|TELEPHONE| |

# FIGURE 1

# PRIOR ART
---
# U.S. Patent

# U.S. Patent 8,234,119 B2

Jul. 31, 2012

Sheet 2 of 21
---
# U.S. Patent

# U.S. Patent 8,234,119 B2

# Jul. 31, 2012

|DEVICE|DEVICE|NETWORK|
|---|---|
|2005|VASS|2150|
|2007|SPEAKER|2120|
|2009|MICROPHONE|2170|
|Content Distribution Service|DVAMS|DVAMS|

# FIGURE 2B
---
# U.S. Patent

# U.S: Patent

Jul. 31, 2012

Sheet 4 of 21

US 8,234,119 B2

| | |VA|VA| |
|---|---|---|---|---|
| |-|18000| | |
|18110|18110| | | |
|4.|18120|-|18130| |
| |18120|18130| | |
| |Dialog|WASS|Dialog|Dialog|
|VASS Interface|Engine|Controller| | |
|-|18140|18150| | |
|18140|WA| | | |
|Configuration|(OPTIONAL)| | | |
|VA Configuration|(OPTIONAL)| | | |
| |Template|Materials| | |
|Materials|-|18160|18170| |
|18160|Execution|(OPTIONAL)| | |
|Execution|Requirements| | | |
|Requirements|Manifest| | | |

# FIGURE 3
---
# U.S. Patent


# Jul. 31, 2012

# Sheet 5 of 21

# US 8,234,119 B2

|9000|9000|VASS|
|---|---|---|
|9110|--|OA&M|
|Cache|9500|OA&m|
|Service|Service| |
|921|9220| |
|9210|O|Data Access|
|VA|Data Access|Service|
|Generator|Generator| |
|9310|w v|Content|
|Content|Distribution|VA|
|Distribution|Manager| |
|Manager|9|320|
|9320|y| |
|9410|Web|VA|
|Services|K- - - - -|VA|
|Web Services|Manager| |

# FIGURE 4
---
# U.S. Patent 8,234,119 B2

# Jul. 31, 2012

# Sheet 6 of 21

|10110|VA Generator receives notification|
|---|---|
|10120|VA Generator collects configuration materials|
|10130|VA Generator determines VAs to render|
|10140|VA Generator obtains the unrendered VA|
|10150|VA Generator tailors the unrendered VA with User preferences|
|10160|VA Generator personalizes the VA with recognition materials|
|10170|VA Generator personalizes the VA with dialog personalization materials|
|10180|VA Generator personalizes the VA with environment personalization materials|
|10190|VA Generator publishes the personalized VA|
|10200|More VAs in queue?|
| |Yes|
| |No|
| |Process Terminates|

# FIGURE 5
---
# U.S. Patent

# US 8,234,119 B2

# Jul. 31, 2012

# Sheet 7 of 21

|DVAES|3400|Enablement Layer|VAA(s)| | | |
|---|---|---|---|---|---|---|
| |3420|Enablement Layer|VAA(s)| | | |
| |3410a, 3410b,| | | | | |
| |3410a, 3410b,| | | | | |
|LS|ASR|Its|oA&M| | | |
|LS|ASR|TTS|OA&m| | | |
|VB|VB|VB|WAA| | | |
| |Configuration Materials| | | | | |
| |VAA Configuration Materials| | | | | |
|Cache|Lipex|Managel| | | | |
| |3210|Q|3220|3230|Q|3240|
|3300|Audioxa|3220|3230|3240| | |
|OS|Signaling|Cache|Layer| | | |
| |Network|OS|Configuration|Materials| | |
|3200|3110|4.|4.| | | |
|3120|3130|3140| | | | |
| |3130|3140| | | | |
|(OPTIONAL): XXXs|DSP/AUDIO|(OPTIONAL)| | | | |
| |(OPTIONAL)|NETWORK|DSPIAUDIO|(OPTIONAL)| | |
|ELEpsió&88%|HARDWARE/|AUDIO IO| | | | |
|TELEPHON|INTERFACE|HARDWAREI|AUDIO I/0| | | |
|CARD| |DRIVERS|HARDWARE| | | |
| |3114|3116| | | | |
|3112|3113|116|3118| | | |
| |3118|3119| | | | |
|IO|I/O| | | | | |
|PROCESSOR| |NON| | | | |
|PROCESSOR|WOATE|VOLATILE|VOLATILE| | | |
| |MEMORY|VOLATILE|MEMORY|MEMORY| | |
| |Hardware Layer| | | | | |
| |3100| | | | | |
| |FIGURE 6| | | | | |
| |3000| | | | | |
---
# U.S. Patent

# US 8,234,119 B2

# Jul. 31, 2012

# Sheet 8 of 21

|4110|Device initiates|Device initiates|Connection to DVAMS|connection to DVAMS|
|---|---|---|---|---|
|4120|Device provides|Device provides|information to|information to|
|4130|DVAMS|DVAMS provides|DVAES| |
|4140|DVAES credential|to Device|Device stores|Device stores|
|4150|DVAES credential|Device downloads and|stores any required|enablement information|

# FIGURE 7
---
# U.S. Patent

# U.S. Patent 8,234,119 B2

# Jul. 31, 2012

|5110|Device startup|5120|No|5122|
|---|---|---|---|---|
| |Device registered?| |Device collects information|5124|
| |Yes|Device registers itself|5124| |
|5130|--|--|5126| |
| |Device updates configuration|Device receives device|membership credential|5140|
| |Device provides user materials|5150| | |
|5150|Device associates user(s) and|reports association to DVAMS|5160| |
|5160|Device updates configuration|materials and reboots/restarts|5170| |
|5170|Device registers any required|WAAS|With DVAMS|5180|
|5180|Device receives WAA|membership credential|5190| |
|5190|Device updates configuration|materials and reboots/restarts| | |

# FIGURE 8
---
# U.S. Patent 8,234,119 B2

Jul. 31, 2012

|6000|6000|6000|6000|
|---|
|6130|6140|6150|6160|
|LOCAL SERVICES|ASR SERVICES|TTS SERVICE|OA&M SERVICES|
|6120a|-|6120.|6120c|
|Voice|Voice|Voice|6200|
|Browser instance|Instance|Instance|Cache|
|6120b| |6220|CACHE|
| |CACHE MGR.| | |
|6110|g|Cache| |
|Line Manager|Cache interface|CACHE|6210|
|6230| | | |

FIGURE 9
---
# U.S. Patent

# U.S. Patent 8,234,119 B2

# Jul. 31, 2012

# Sheet 11 of 21

|WAA Starts|VAA Starts|8120| | |
|---|---|---|---|---|
|Yes|Yes| | | |
| |Process|VAA|Registered|Terminates|
|NO|No|8130|8130| |
|VAA Contacts OVAMS|VAA contacts DVAMS|8140|8140| |
|WAA provides information|VAA provides information|to DVAMS|to DVAMS| |
|DVAMS provides|Registration Materials|to VAA|8160| |
|VAA Stores|Registration Materials|VAA downloads any|8170| |
| |required VAs specified|by Registration Materials| | |

# FIGURE 10
---
# U.S. Patent

# US 8,234,119 B2

# Jul. 31, 2012

U.S. Patent
Jul. 31, 2012
Sheet 12 of 21
US 8,234,119 B2
|7110|User initiates communication with Device|
|---|---|
|7120|Device determines type of Call|
|7130|Device handles Session based on type|
|7140|Device associates call Session with a VAA|
|7150|VAA initiates communication, sets channel|
|7160|VAA associates VB and VA with Channel|
|7170|VB fetches materials for the VA|
|7180|VA performed for User|

# FIGURE 11
---
# U.S. Patent

# U.S. Patent 8,234,119 B2

# Jul. 31, 2012

# Sheet 13 of 21

| |Presentation Services|Messaging Services|
|---|---|---|
|Service 11110|11310|11320|
|Administration| |VAA|
|Portal|Device|VAA|
|Network 11120|Messaging|Messaging|
|Operations| | |
|Portal|11330|11340|
|Subscriber|11130|VASS|
|External Messaging| | |
|DVAMS Services|11210|11220|
|Device Services|VAA Services| |
|Device Registration|11212|11214|
|Provisioning & Monitoring|Activation|Monitoring|
|Upgrades|Deactivation| |
|Configuration|11216|11226|
|VA Services|11230|VASS Services|
|VA Cache|11234|11242|
|Deployment & Activation|Monitoring|Configuration|
|Configuration|11236|11238|
|FIGURE 12|11000|DVAMS|
---
# U.S. Patent

# US 8,234,119 B2

# Jul. 31, 2012

# Sheet 14 of 21

User clicks on "New Customer Registration"

Link takes User to registration page

User provides registration information

DVAMS creates User ID

|Device Registered|Process|
|---|---|
|No|Terminates|
|Yes| |

DVAMS produces configuration materials (OPTIONAL)

DVAMS produces additional configuration materials

DVAMS sends configuration materials to directory

DVAMS sends configuration materials to device

# FIGURE 13
---
# U.S. Patent

# U.S. Patent 8,234,119 B2

# Jul. 31, 2012

# Sheet 15 of 21

|WAA|Connects to DVAMS|
|---|---|
|VAA|connects to DVAMS|
|Registration Server|Registration Server|
|DVAMS|identifies WAA|
|DVAMS|identifies VAA|
|DVAMS|binds VAA|
|DVAMS|binds VAA to the User|
|DVAMS|adds User to registration database|

# FIGURE 14
---
# U.S. Patent

# U.S. Patent 8,234,119 B2

# Jul. 31, 2012

# Sheet 16 of 21

|12110|DVAMS receives request and| | | | |
|---|---|---|---|---|---|
|12120|Device information| | | | |
|12125|Optional materials provided?|Yes|Optional materials valid?|No|Process Terminates|
|12130|OVAMS stores Device information in Device Registry| | | | |
|12150|DVAMS creates Device Credential| | | | |
|12160|DVAMS makes credential available to Device| | | | |
|12170|All components present?|No|Instructs Device about components it needs.| | |
|12174|Yes|Device acquires components.| | | |
|Process Ends| | | | | |

# FIGURE 15
---
# U.S. Patent

# U.S. Patent 8,234,119 B2

# Jul. 31, 2012

# Sheet 17 of 21

|13110|DVAMS receives request and|VAA information|
|---|---|---|
|13120|DVAMS determines where|VAA can be registered|
|13130|DVAMS stores VAA|information in VAA Registry|
|13150|DVAMS creates VAA|Credential|
|13160|DVAMS makes credential|available to Device|
|13170|DVAMS reviews VAA|configuration:|
|13180|All components present?|Instructs VAA about components it needs.|
|Yes|Process Ends| |
|No| | |

# FIGURE 16
---
# U.S. Patent

Jul: 31, 2012

Sheet 18 of 21

# US 8,234,119 B2

|15110|DEVICE|
|---|---|
|15130|VASS|
|15120|DEVICE|
|15140|VASS|

# FIGURE 17a
---
# U.S. Patent

# Jul: 31, 2012

# Sheet 19 of 21

# US 8,234,119 B2

|15110|DEVICE| |
|---|---|---|
|15120|VDSEK|DE|
|15130|VASS| |
|15140|VASS| |

# FIGURE 17b
---
# U.S. Patent

# U.S. Patent 8,234,119 B2

Jul. 31, 2012

Sheet 20 of 21

|DVAMS decides update or deployment is required.|14110|
|---|---|
|DVAMS generates update materials|14120|
|DVAMS sends update materials to CDS|(OPTIONAL) 14140|
|DVAMS moves cached content to holding storage|14150|
|DVAMS notifies CDS of new content|14160|
|CDS fetches new content|14170|
|DVAMS requests cache manager on WAA (or device) to refresh local cache|14180|

FIGURE 18
---
# U.S. Patent

# U.S. Patent 8,234,119 B2

Jul. 31, 2012

|F210a|F210b|F210c|
|---|---|---|
|F21Oa|F210b|F21Oc|
|VB Session|VB Session|VB Session|
| |F100| |
| |F1OO| |
|LINE|LINE|MANAGER|
|MANAGER|VS| |
|F11Qa|F11Ob|F11Oc|
|w|F310a|F31Ob|
|F310a|F31Ob|F31Oc|
| |w| |
|AS|AS|AS|
|AS| | |

# FIGURE 19
---
# US 8,234,119 B2

# VOICE APPLICATION NETWORK

This application is a continuation of application Ser. No. 12/943,510, filed Nov. 10, 2010, which itself is a continuation of application Ser. No. 11/514,116 filed Sep. 1, 2006, now abandoned which claims the benefit of the filing date of U.S. Provisional Patent Application No. 60/712,808, which was filed Sep. 1, 2005, the entire disclosure of which are hereby incorporated by reference.

# BACKGROUND

# 1. Field

The invention relates to systems and methods that utilize speech recognition techniques to interact with a user to allow the user to obtain information and to perform various functions.

# 2. Background

There are various existing computer and telephony systems that provide Voice services to users. These voice services can be speech recognition and touchtone enabled. Examples of such services include Voice mail, Voice activated dialing, customer care services, and the provision of access to Internet content via telephone.

As mentioned earlier, the central Voice services platform must be capable of handling a large number of simultaneous telephone calls, especially during peak hours. Providing and maintaining the hardware capability to maintain multiple simultaneous separate Voice telephone calls is quite expensive. For instance, the average cost of providing a single IVR telecom port presently ranges from $1,500 to $3,000 per telephone line of service.

Merely paying for the connect time on a large number of telephone lines can be rather expensive. A public telephony based IVR system service provider often must commit to a minimum volume of minutes with a telephony carrier vendor, leading to a fixed minimum telecom related expense. This creates a situation where the service provider needs to quickly ramp up the volume of business in order to recover the telecom expense per user, and thus increase the profit margin per user.

Also, as discussed, the central Voice services platform is complicated and expensive to begin with. These traditional IVR system deployments are also highly vulnerable to the failure of one or more components. It requires extensive redundant hardware and software systems in order to overcome this vulnerability in order to provide reliable service.

The ability to provide voice services has been quite limited by the nature of the systems that provide such services. In known systems that provide Voice services using relatively complex speech recognition processing, the Voice applications are performed on high end computing devices located at a central location. Voice Application processing requires a high end centralized computer system because these systems are provisioned to support many simultaneous users.

To get economies of scale, it is imperative for these systems to share telecom and computing resources across users. Such high end computing systems share, across multiple users, many phone lines, many IVR servers that connect to the phone lines, multiple speech recognition servers, one or more text-to-speech servers, and a farm of application servers to process application logic during the course of a user interaction.

Often, other equipment like switches and media gateways are also present in the centralized computer system. Management, integration and provisioning of these systems to support usage has been very complicated and expensive.

Examples of such high end speech recognition systems are described in U.S. Pat. Nos. 6,229,880 and 6,741,677 to Reformat et al.; U.S. Pat. No. 6,891,932 and Patent Publication No. 2005/0053201 to Bhargava et al.; U.S. Pat. No. 6,477,240.
---
# US 8,234,119 B2

Mail service system may have different provisioning requirements than an outbound notification system. In this regard, the service provider using a high end centralized computer system would have to manage a very high level of complexity if it had to simultaneously provide contrasting voice services. The types of voice services drive the traffic pattern of calls, driving the number of phone lines needed, and the need for speech recognition servers and associated application processing servers. These issues lead to many specialized voice services providers.

Further, cost structures and provisioning algorithms that provision the capabilities of such a centralized voice services platform make it virtually impossible to ensure that a caller can always access the system. If the system were configured with such a large number of telephone line ports that all potential callers would always be connected to access contrasting types of voice services, with different and overlapping peak utilization hours, the cost of maintaining all the hardware and software elements would be prohibitive. Some prior art voice services platforms were used to send audio messages to users via their telephones. The voice services platform would have a pre-recorded audio message that needed to be played to multiple users. The platform would call each of the users, and once connected to a user, would play the audio message. However, when it was necessary to contact large numbers of users, it could take a considerable amount of time to place all the calls.

Prior art centralized voice services platforms also tend to be "operator-centric." In other words, multiple different service providers provide call-in voice services platforms, but each service provider usually maintains their own separate platform. Even when several service providers are all using a common set of hardware and software, each company usually maintains its own separate call-in telephone number. If the user has called into a first company's voice services platform, he would be unable to access the voice services of a second company's platform. In order to access the second company’s voice services platform, the user must terminate his call to the first company, and then place a new call to the second company’s platform. Thus, obtaining access to multiple different IVR systems offered by different companies is not convenient.

To address the problem of switching to a different voice services platform, some IVR systems attempted to develop the ability to switch a caller off to a different voice services platform, or to a live operator, without forcing the user to hang up and place a new call. However, because a user is connected to the first voice services platform via a dedicated telephone line connection, passing the caller off to a live operator or to a third party's voice services platform can be difficult and expensive. In some instances, it may be possible for the central computer of the first voice services platform to communicate with the PSTN to instruct the PSTN to re-connect the existing call to a third party number. But often the local PSTN carrying the call lacks the ability to make such a switch. Even where it is possible, it is difficult to develop communications switching code that will work with all PSTN equipment.

More often, the central computer system is forced to make a call to the live operator or third party voice services platform using another dedicated phone line, and then bridge the original caller to the newly placed call to the operator/third party. The end result is that the caller is now using two dedicated phone ports of the first voice services platform, and the user is no longer even making use of the first voice services platform. The operator of the first voice services platform must pay for the connect time on two dedicated lines, and the two dedicated lines cannot be used by the system to service other users.

In addition to the above-described drawbacks of the current architecture, the shared nature of the servers in a centralized voice services platform makes it necessary for the voice services platform to track charges.
---
# US 8,234,119 B2

FIG. 18 is a diagram illustrating a method embodying the invention for updating information in a system embodying the invention; and FIG. 19 is a diagram used to illustrate how voice browsers, voice sessions and audio and signaling sessions are interrelated.

For all the above reasons, billing for services delivered to users of central voice services platforms is cumbersome, expensive, and difficult to tailor to actual services usage. Prior art voice services platforms also had security issues. In many instances, it was difficult to verify the identity of a caller. If the voice services platform was configured to give the user confidential information, or the ability to transfer or spend money, security becomes an important consideration.

Typically, when a call is received at the voice services platform, the only information the voice services platform has about the call is a caller ID number. Unfortunately, the caller ID number can be falsified. Thus, even that small amount of information could not be used as a reliable means of identifying the caller. For these reasons, callers attempting to access sensitive information or services were usually asked to provide identifying data that could be compared to a database of security information. While this helps, it still does not guarantee that the caller is the intended user, since the identifying data could be provided by anybody.

The above references are incorporated by reference herein where appropriate for appropriate teachings of additional or alternative details, features and/or technical background.

# BRIEF DESCRIPTION OF THE DRAWINGS

The embodiments will be described in detail with reference to the following drawings, in which like reference numerals refer to like elements, and wherein:

- FIG. 1 is a diagram of a typical prior art system for providing speech enabled Voice applications to a user;
- FIG. 2A is a diagram of a system embodying the invention;
- FIG. 2B is a diagram of another system embodying the invention;
- FIG. 3 is a diagram illustrating elements of a Voice Application embodying the invention;
- FIG. 4 is a diagram illustrating elements of a Voice Application Services System embodying the invention;
- FIG. 5 is a diagram illustrating a method embodying the invention for rendering voice applications;
- FIG. 6 is a diagram that illustrates elements of a DVAES-enabled device embodying the invention;
- FIG. 7 is a diagram of a method embodying the invention for providing credentials to a DVAES-enabled device;
- FIG. 8 is a diagram of a method embodying the invention for registering a DVAES-enabled device;
- FIG. 9 is a diagram illustrating elements of a Voice Application Agent embodying the invention;
- FIG. 10 is a diagram illustrating a method embodying the invention for registering a Voice Application Agent;
- FIG. 11 is a diagram of a method embodying the invention for conducting a Voice Application with a user;
- FIG. 12 is a diagram of elements of a Distributed Voice Application Management System embodying the invention;
- FIG. 13 is a diagram of a method embodying the invention for registering a new user;
- FIG. 14 is a diagram of a method embodying the invention for associating a user with a particular DVAES-enabled device;
- FIG. 15 is a diagram of a method embodying the invention for registering a DVAES-enabled device, and providing the device with credentials;
- FIG. 16 is a diagram illustrating a method embodying the invention for registering a Voice Application Agent;
- FIGS. 17A and 17B are diagrams used to illustrate how a Virtual Distributed Application Environment is defined.
---
# US 8,234,119 B2

display via spoken commands, and the user would then read the e-mail messages on the display.

voice applications that have been distributed over the network, some of which may have speech recognition functions.

In some instances, a VA could act like one of the interactive voice response systems that are accessible to users on prior art centralized voice services platforms. A VA could act in exactly the same way as a prior art IVR system to allow a user to obtain information or accomplish various functions using a speech enabled interface. However, because of the advantages of the new DVAES architecture, a system embodying the invention can perform voice applications that would have been impossible to perform on prior art centralized voice services platforms. Other VAs could perform a wide variety of other tasks. In most instances, the user would be able to accomplish functions or obtain information by simply speaking voice commands.

With the above general description of a Voice Application (VA) as background, we will now provide an overview of systems and methods embodying the invention. The following overview will make reference to FIG. 2A, which depicts a high-level diagram of how a system embodying the invention would be organized.

As shown in FIG. 2A, preferred embodiments of the invention would make use of an optional telephone network 230 and a data network 220. The telephone network 230 could be a traditional PSTN, a VoIP system, a peer-to-peer telephone network, a cellular telephone network, or any other network that allows a user to place and receive telephone calls. The data network 220 could be the Internet, or possibly a private or internal local area network or intranet.

In some instances, users would only be physically coupled to a data network, such as the Internet. In this case, the user's on-site equipment could enable them to place VoIP telephone calls via the data network. Such VoIP telephone calls might make use of the PSTN, or the entire call might be handled over the data network. Regardless, in preferred embodiments, the user would be capable of simultaneously maintaining a telephone connection and sending and receiving data.

Systems embodying the invention, as shown in FIGS. 2A and 2B, will be referred to as having a Distributed Voice Application Execution System Architecture (hereinafter, a “DVAESA”). Thus, the term DVAESA refers to a system and method of providing voice application services, in a distributed fashion, over a network, to a customer device. Such a system is closely managed by a centralized system to, among other things, ensure optimum performance, availability and usability.

In the embodiment shown in FIG. 2A, a first user's audio interface 200 comprises a microphone and speaker. A second user audio interface 201 comprises a telephone. The telephone 201 is also connected to the same user local device 210 as the first user audio interface. A third user's audio interface 202 could also comprise a telephone. This telephone could be a regular wired telephone, a wireless telephone, or even a cellular telephone. The DVAES-enabled devices may support multiple audio interface devices, and the multiple devices could all be of the same type, or multiple different types of user audio interfaces could all be connected to the same local device.

When a DVAESA as shown in FIG. 2A is configured, VAs would be rendered by the VA rendering agent 240, the output of the rendering process would be rendered VAs. These rendered VAs may be stored on the Network Storage Device 242, or be distributed or delivered to a DVAES-enabled Device. “Rendering" refers to a process in which a generic VA is delivered or provided to the user through the user's audio interface.
---
# US 8,234,119 B2

is personalized for a particular user and/or one or more particular DVAES-Devices to generate Rendered VAs. The end result of a user request could take many other forms, such as the local device causing a certain action to be taken. For instance, the user might speak a request that causes the user's home air conditioning system to be turned on. The list of possible actions that could be enabled by the local device is virtually endless. But the point is that the local device is able to provide a speech-enabled interface to the user, via the audio interface, to allow the user to accomplish a task.

As mentioned above, the VA rendering agent would personalize a generic VA during the rendering process. This could take into account personal traits of the individual user, information about the configuration of the local device(s), or a wide variety of other things, as will be explained in more detail below. The information used to personalize a VA during the rendering process could be provided to the VA rendering agent at the time it is instructed to render the VA, or the VA rendering agent could access the information from various data storage locations available via the data network.

The user's local devices would typically be inexpensive computing devices that are capable of running a voice browser and performing speech recognition capable rendered VAs. In many instances, the local device would be physically present at the user's location, such as a home or office. In other instances, however, the local device could be a virtual device that is capable of interacting with one or more user audio interfaces. As mentioned above, the local devices may also store rendered VAs, and then act to perform the rendered VAs to the user's audio interface.

The local device could be a customer premise device that is also used for some other function. For instance, the local device could be a cable modem or set-top box that is also used to connect a television to a cable network; however, the device would also be configured to perform VAs for the user via the user's audio interface.

In one simple embodiment of the invention, a local low-power device would be linked to a user's telephone. The local device would also be linked to the Internet via a medium to high speed connection, and possibly to the telephone network. The user could speak commands into the telephone, and those spoken commands would be processed by the local device to determine what the user is requesting. In some instances, the local device may be able to satisfy the user's request. In other instances, the local device might need to request information from a VA Rendering Agent to satisfy the user's request.

If that is the case, the local device would send a query over the data network to the VA Rendering Agent for some type of content. The requested content would be returned to the local device, and the local device would then provide the content to the user via the user's telephone. In other instances, the local device may be able to query other network-connected elements which are not a part of the DVAES Architecture, and those other elements would return the requested data to the local device so that the data could be delivered to the user via the audio interface.

Depending on the VA being performed, the functions that are performed in response to a user request may not involve playing audio information to the user via the user's audio interface. For instance, the local device could be performing a VA relating to accessing e-mail. In this instance, a user's spoken request could cause the local device to act in a manner that ultimately results in the user's e-mail messages being shown on a display screen. In this instance, although the user makes use of a speech-based interface to obtain information and/or perform a certain function, the ultimate result is not the playback of audio, but rather display of an e-mail message.
---
# US 8,234,119 B2

the need to create and maintain a high end speech service platform with multiple telephone line access equipment. Also, much of the interactions between the user and the system are handled directly by the local device on the customer premises. If the local device cannot immediately service a user request, and additional information is needed, the local device may make an Synchronous or asynchronous request over the Internet. Typically, the information will be quite rapidly returned and played to the user. Thus, even if there is a small delay, the user is nevertheless still connected to the Voice services system.

With the DVAESA model, the same number of server assets can handle data requests from a much larger number of users as compared to the prior art central Voice services platform. This is also another reason why a DVAESA is less expensive to deploy and maintain than a prior art central voice services platform.

One obvious advantage of a DVAESA over prior art voice service platforms is that a DVAESA embodying the invention can provide VAs to users without any involvement of a PSTN, VoIP Peer-Peer carrier. The instant the user picks up his telephone handset, he will be interacting with the DVAESA, not the telephone system. A large number of VAs could be accomplished without ever involving a telephone carrier as the Voice Application is delivered and provided on the local device. Because the user can directly access the DVAESA without making a telephone call, the operator of the DVAESA will not need to pay a telephone carrier in order to provide the service to users.

As noted above, if the user wishes to place a telephone call, this can be easily accomplished. But there is no need to use a telephone carrier as an intermediary between the user and the DVAESA. This has multiple positive benefits. Also, for a multitude of different reasons, a DVAESA will be less expensive to deploy and operate than the prior art central voice services platforms. To begin with, because the DVAESA can provide services to users without a telephone link, the DVAESA operator no longer need to purchase and maintain multiple telephone line ports into the system.

Also, the types of equipment used by the DVAESA are inherently less expensive to deploy and manage than the equipment used in a central voice services platform. A DVAESA embodying the invention uses relatively inexpensive network appliances that can be located anywhere, and that can be deliberately distributed over a wide area to enhance reliability of the system. In contrast, a central voice services platform requires expensive and specialized telecom equipment like telecom switches, VoIP Gateways, Media Gateways with DSP and Telephony Processing, IVR servers, and centralized ARS and TTS Engines.

The central voice services platforms also require more intensive management and provisioning than a DVAESA, and this management must be provided by highly skilled personnel as most of the equipment used is highly proprietary in nature. In contrast, the DVAESA is largely managed by an automated management system, as will be described in detail below.

A prior art central voice services platform is only able to simultaneously service a limited number of users. As noted above, in the prior art central voice services platforms, a dedicated voice link, via a telephone call, is maintained for each connected user. Once all lines are connected to users, no additional users are able to access the system. Hence the maximum number of simultaneous users that can be supported at any given time is equal to the lesser of the number of access lines or the number of associated telephony/IVR ports an operator maintains.

In contrast, a DVAESA embodying the invention has a very high limit on the number of users that can be simultaneously serviced. In a DVAESA embodying the invention, the moment a customer picks up his telephone he will be connected to the system. Thus, a DVAESA embodying the invention can deliver certain types of VAs with vastly improved performance.
---
US 8,234,119 B2

same audio message to large number of users, the central services can be easily controlled using the local device powered by Voice Applications that are distributed over the network.

Voice services application must place a telephone call to each user, using a dedicated phone line, and deliver the message.

Because the central voice services platform only has a limited number of outgoing lines, it can take a significant amount of time to place all those calls.

In another example, the user could configure a voice application to run constantly in the background, and then take a certain action upon the occurrence of a specified event. So, for instance, the user could set up a voice application to break into an existing telephone conversation to notify him if a particular stock's trading price crosses a threshold. In this scenario, the voice application would periodically check the stock price. If the threshold is crossed, the voice application could cause any existing telephone call that the user is on to be temporarily suspended, and the voice application would then play the notification. The voice application could then return the caller to his call. This sort of application would also be very complicated to provide under the prior art central Voice Services platform.

The graceful integration of advertising messages is another example of how a DVAESA embodying the invention can provide services that were impossible to provide with prior art central voice service platforms. As an example, if the user lifted the telephone and spoke a command that asked for options about ordering a pizza, the system could respond with a prompt that said, “to be connected to Pizza Shop A, say one; to be connected to Pizza Shop B, say two. By the way, Pizza Shop A is having a two for one special today.” Thus, the advertising message could be gracefully incorporated into the played response. Also, the advertising message would be highly context relevant, which would make it more interesting to advertisers. Thus, advertising revenue could be collected by the operator of the DVAESA system.

A DVAESA embodying the invention could also be used to rapidly collect data from a very large number of users in ways that would have been impossible with prior art central voice services platforms. In this example, assume that a television program is currently airing, and during the program, viewers are invited to vote on a particular issue. In prior art systems, the users would typically place a telephone call to a central voice services platform and make a voice vote. However, as noted earlier, prior art voice services platforms are only able to talk to a limited number of callers at the same time because the callers must be connected by dedicated phone lines.

In contrast, if a user is interacting with a VA on a DVAESA embodying the invention then he is not yet connected to anything via the telephone network. If the user wishes to be connected to a live operator, the DVAESA can simply setup an outgoing telephone call from the user's phone. In fact, it might even be possible to connect the user to the operator or third party voice service platform using the network. Thus, enacting this sort of transfer is far easier with a DVAESA as compared to the prior art central voice services platform.

A DVAESA embodying the invention also makes it possible to deliver many new voice applications and services that could never have been provided by the prior art central voice services platform. Several examples are provided below. In most cases, it is the underlying differences in the architecture of a DVAESA embodying the invention, as compared to the prior art voice services platforms, which make these new services possible.

In the past, the user would either need a telecom provider or a voice services provider to intercept incoming calls and provide voice services like an auto attendant, call screening, or voice messaging. Such call services were possible, but expensive (feature and toll charges) and complicated to operate as they needed the constant support of the service provider (due to technology complexities). Such services also usually required cumbersome touch tone sequences to enact and control the services. The DVAESA makes such services available to the user in a very cost effective manner, and the system could be configured such that as soon as viewers are invited to cast a vote, and for the duration of the voting period, anytime that a user of the DVAESA picks up his telephone to access the system, the system would first respond with the question, “would you like to vote on issue X?” This would be yet another way to derive promotional revenue from the DVAESA.
---
# US 8,234,119 B2

There are countless other ways to exploit the architecture of a DVAESA embodying the invention to accomplish tasks and to perform VAs that would have been impossible using the prior art central voice services platforms. The above examples are merely illustrative.

A DVAESA embodying the invention also allows for much greater personalization of the voice applications themselves. For all these reasons, it is much easier to bill the user for use of the services than was possible with prior art central voice services platforms. In addition, the architecture allows the users themselves to control many aspects of this personalization.

To begin with, as explained above, in a DVAESA a VA Rendering Agent is responsible for customizing voice applications, and then delivering the customized voice applications to the local devices at the customer sites. Thus, the basic architecture assumes that each user will receive and run personalized versions of voice applications. This difference alone makes it much, much easier to provide users with personalized voice applications than prior art central voice services platforms.

The VA Rendering Agent could personalize a voice application to take into account many different things. For instance, the VA Rendering Agent could access a database of user personal information to ensure that a VA takes into account things like the user's name, his sex, age, home city, language, and a variety of other personal information. The VA Rendering Agent could also access information about the capabilities of the local device at the customer's location that will be providing the VA, and possibly also the type of audio interface that the user has connected to the local device.

A DVAESA can also provide enhanced security measures compared to prior art central voice services platforms. For instance, because the DVAESA is interacting with the user via spoken commands, it would be possible to verify the identity of a user via a voice print comparison. In addition, and as will be explained in much greater detail below, the individual local devices can be identified with unique ID numbers, and credentials verifying the identity and permissions of users and devices can all be created and stored in various locations on the system.

By using these unique identification numbers and certification files, one can ensure that only authorized users can access sensitive information or perform sensitive functions. The foregoing explanation has been focused on the differences between a DVAESA embodying the invention and a prior art central voice services platform, and the inherent advantages that are offered by the DVAESA.

There are any number of other ways that VAs could be customized or personalized to take into account aspects of individual users. And these customizations are easily and automatically accomplished by configuring the VA Rendering Agents to automatically incorporate these personalizations when delivering VAs for users.

Because the DVAESA is configured so that each individual user may have his own versions of VAs, preferably stored on his local devices cache, this personalization is not difficult to accomplish. Such personalizations are complemented by the continuous analytics process that is being performed on DVAESA data. This data is collected during the ongoing functioning of the system and is provided by all DVAESA components.

After collection, the data is analyzed, and the results of the analysis are used to continuously tune and improve the functioning of the system on an individual user-by-user basis. To begin with, the cost of a PC or laptop computer is much greater than the projected cost of a local device embodying the invention. In many embodiments of the invention, the local device will not include a display screen, a keyboard, speakers, or any of the other typical peripheral devices associated with PCs.

In addition, a local device embodying the invention need not be capable of performing any functions other than the speech recognition enabled VAs.
---
reasons, a local device embodying the invention can be produced and delivered to a customer for a fraction of the cost of a PC or laptop computer, and associated speech recognition software. In addition, because the VAs are being rendered from a central rendering agent, the actual VAs can be more complex, and could be varied over time. For instance, if the system notes that a first user only needs a relatively simple VA to interface with the device, the VA rendering agent could load a simple VA on the user's device. But if a second user needs a more complex VA to effectively use the device, the system could ensure that a more complex VA with better and more detailed prompts is loaded onto the second user's device.

Furthermore, because of the network connection between the local device and the other elements of the system, such as the network data storage and other processing and data elements, the local device can provide a much more complex and sophisticated voice recognition interface than is possible with prior art consumer electronic devices. For instance, if the user's local device has difficulty interpreting a user response, the local device could enlist the aid of a more powerful speech recognition engine on a network server to help interpret the response. Because of the greater sophistication that is possible with a system embodying the invention, if the local device does not understand something, it can often ask another question of the user to clarify the situation. In addition, the local device can offer a greatly expanded vocabulary and speech processing by enlisting the assistance of network agents. For all these reasons, a consumer electronic device that is coupled into the DVAES architecture can provide a much more sophisticated voice application than prior art devices which were not connected to a network.

In addition to the advantages described above, the inventors have developed a comprehensive system which supports and in some measure controls the local device present in a user's home or office. The comprehensive system which stands behind the local device, and the multitude of advantages that it provides as compared to the above-described prior art systems, will be fully described below. However, it is important to note that the Applicants are not aware of any similar comprehensive system which is designed and configured to support a simple low-powered device that is located at a user's home or office, so that the low power device can interact with the user via a customized speech enabled interface, and wherein that local low-powered device provides some or all of the actual speech recognition functionality.

Having now provided a broad overview of how a system embodying the invention would operate, and the inherent advantages of a DVAESA system as compared to prior art systems, we will now turn to a slightly more specific description of the main elements of a DVAESA embodying the invention, with reference to FIG. 2B. In doing so, we will introduce some new definitions and terminology which will be used throughout the following detailed description. Once this more detailed overview is complete, we will then turn to a much more detailed description of preferred embodiments of each of the system elements, and descriptions of preferred methods of accomplishing various functions.

A DVAESA would be configured to deploy and utilize one or more Voice Application Agents (hereinafter “VAAs”) which themselves enable the delivery of a VA through a local device that would typically be located in a user's home or office. In some instances, a VAA may be wholly resident on a single local device. In other instances, the functions of a VAA may be split between multiple portions of the overall system. Likewise, a single local device may only be hosting one VAA. Alternatively, a single local device may host multiple VAAs. These variations, and the flexibility they provide, will be discussed in more detail below. The important concept is that a VAA is the agent that is responsible for delivering or performing a VA for the user.
---
The network 2130 shown in FIG. 2B could be the Internet, which include registering users, specific items of hardware and other DVAES components, directing the rendering, caching, distribution and updating of VAS components, organizing and optimizing the performance of system assets, and multiple other functions. The DVAMS may also include an interface that allows an individual user to customize how the system will interact with him, and what products and services the user wishes to use. The DVAMS would also provide an interface that allows system operators to manually control various aspects of the system. Details above the DVAMS are provided below.

The devices 2110 and 2120 appearing in FIG. 2B would be the local, relatively low-powered devices that are typically located at a user's home or office. As shown in FIG. 2, in some instances, a local device 2110 could simply be connected to the user's existing telephone. In other instances, the local device could be coupled to a speaker 2007 and microphone 2009 so that the local device can play audio to the user, and receive spoken commands from the user. In still other embodiments, the local device may be a standalone telephone, or be included as part of a cellular telephone, a computing device with wireless access, a PDA that incorporates a cellular telephone, or some other type of mobile device that has access to a data network. Details about various local devices and their capabilities will be provided below.

A system embodying the invention also includes components that deliver voice applications, data and other forms of content to the local devices. These components could include one or more Voice Application Services Systems (hereinafter VASSs). In the system depicted in FIG. 2B, there are two VASSs 2140 and 2150. A system embodying the invention could have only a single VASS, or could have multiple VASSs.

One of the primary functions of the VASSs is to render VAs and to then provide VA components to VAAs. In preferred embodiments, the VASS would provide customized VAs components to VAAs, upon demand, so that the VAAs can perform the customized VAs components for the user. The VASSs could personalize generic VAs based on known individual user characteristics, characteristics of the environment in which the VA components will be performed, information about how a user has previously interacted with the system, and a wide variety of factors. The VASS would then distribute the personalized VAs components to the VAAs so that the VAAs can perform the VAs components for the users.

The distribution of the personalized VA components to the VAAs could also be accomplished in multiple different ways, as will be discussed below. A detailed description of the VASSs, their functions, and the multiple different ways that they can be configured into a system will be explained below.

A system embodying the invention may also include one or more Content Distribution Services (hereinafter a “CDSs”). This is an optional component that basically serves as a storage and content distribution facility. If a system embodying the invention includes one or more CDSs, the CDSs would typically provide network-based caching of content, such as VA components, configurations, DVAES components, and other shared or frequently used content. The CDSs would be deployed throughout the network to help reduce network traffic latency, which becomes particularly noticeable in any speech interaction system.

The DVAESA components could broadly be identified as a Distributed Voice Application Execution System (hereinafter, a “DVAES), and a Distributed Voice Application Management System (hereinafter, a “DVAMS”). A DVAES comprises at least a VASS, one or more VAAs, and the underlying hardware and software platforms. The system shown in FIG. 2B includes a DVAMS. The DVAMS handles a wide variety of management functions.
---
# US 8,234,119 B2

The VA dialog controller 18130 is the component that receives the instruction to render the VA from the VASS interface. A dialog is a unit of interaction with the user. In its simplest form, a dialog could be the ability to play an audio file such as a greeting prompt. In more complex forms, a dialog could be the sequence of instructions, along with a speech recognition context specification (such as a grammar or an n-best List). A dialog in the context of the VA is a dialog specification that defines what the dialog intends to perform, with no specific instructions about how the dialog will eventually be performed by a VAA. The dialog specification is Voice Browser or VAA agnostic.

The dialog controller is aware of all the dialogs, the flow, and the associated logic between dialogs in the VA based upon the VA configuration materials 18140. The dialog controller receives from the VASS partial or complete VA dialog rendering instructions. Based on such instructions, the dialog controller generates the specified dialogs with the help of the dialog engine 18120. The dialog controller also receives all the data from the VASS required by the dialog engine to produce a personalized distributable VA component. The process of data collection is performed by the VA generator.

The Dialog Engine 18120 of the VA is responsible for the creation of personalized and distributable VA components. The dialog engine receives an instruction from the dialog controller to render a specific dialog. Based on such an instruction, the dialog engine loads the dialog specification and begins to render the dialog. The rendering process binds a resource with a dialog. For instance, this could mean associating a prompt file with a dialog like a “welcome greeting.” This could also be associating a grammar with the dialog, such as a list of names for a voice dialing VA.

The association of the resource is done by the dialog controller based on rules and by accessing the VASS Data access interface. In some cases, the dialog engine may create the resource. Some of the resources that could be created by the dialog engine include synthesized speech with the support of a TTS engine, compiled grammars based on the support of an ASR engine, and concatenation of audio files. The dialog rendering process also includes transforming the dialog to the specified output format. As an example, the dialog engine, based on VA configuration materials, may render a distributable VA component in a specified format.

In one embodiment, this distributable VA component could be tendered in accordance with the Voice XML specification. Alternatively, the VA component may be rendered in accordance with the SALT specification. The dialog engine may use a template specification in the target standard as specified by the VA configuration materials, and complete the rendering once appropriate resources are generated and associated with the template. Upon completion of the rendering, the dialog engine generates an output that is in the form of a personalized distributable VA component. Such output is stored in the VASS storage, as instructed by the dialog controller.

Once the dialog is “rendered,” the dialog engine informs the dialog controller and waits for an instruction to produce the next dialog. As mentioned, VA components are generated as an output of the VASS rendering process. VA components could be one of multiple different types. For instance, a VA component could be a "resource component" or an “interaction component.” Resource components are typically the most atomic form of VA components. Examples of resource components include audio files, speech recognition grammars, and ECMAScript segments/files. Resource components may be generated by the VASS. For instance, the TTS engine could generate them.
---
US 8,234,119 B2

then provides those materials to the VA generator. Information collected by the Data Access Service could fall into multiple different categories.

The information collected by the Data Access Service could include user profile data, user configuration information, and user-defined application specific preferences. User configuration information includes such data as account number, zip code, VDAE association(s), and allocated VAs. Some examples of user-defined application preferences include attributes of an address book for voice application dialing, and handling characteristics for re-direction to voice mail.

The information collected by the Data Access Service would also include performance data that is application-specific, VAA specific, environment specific, and configuration specific. The performance data could also include monitoring results and logging results. Application data is information collected or analysis results associated with the use of a VA in order to self-configure and operate effectively. The application data could also comprise volatile application specific information, such as the current number of unread emails, the number of new voice mail messages, a reminder in a calendar application, or information about specific reservations (for a reservation management VA). Application data may be obtained from one or more DVAMSs, VAAs, or other systems.

Furthermore, the types of information in the DVAMS and in the DVAES-enabled device may be different, in that the DVAMS information may have had the above referenced analysis step performed on it, and the DVAES-enabled device data may comprise raw VA logs from a voice browser.

The Data Access Service also provides an interface to external data services to obtain external information. These services may include stock quotes, external email systems, information clipping services, and the like. In other exemplary embodiments, the Data Access Service may provide information from common information sources, such as news wires and RSS feeds.

For example, if a VA that is to be rendered is to provide a user a near-real time stock quote whenever they access the system, the VA generator recognizes the request for a stock quote while processing the VA, and personalizes the request using the user's specified stock symbol. The VA generator then requests a piece of content from the Data Access Service that represents the current stock price of the stock represented by the user's symbol. The Data Access Service obtains that information and provides a VA component to the VA generator that comprises the current stock price.

The VA generator adds the reference to the Data Access Service component to the personalized VA, and causes the VA to be published. The Data Access Service, meanwhile, publishes the VA component to VA storage and starts a process in which the Data Access Service regularly updates the VA component with the current stock price and republishes the component for use by the DVAES.

The Data Access Service is especially useful in that some required content is stored in differing locations and in different formats. For example, user preference materials may be stored in a local database, cache, or directory of the registry component of a DVAMS, while dialog personalization materials may be scattered between a plurality of DVAMS and DVAES-enabled devices. The Data Access Service has a data transform capability in which it can transform the format of information from one format to another; and may optionally call external services to assist with the transforming.

In the above example, the Data Access Service might call an external service provided by a DVAMS to analyze a user's raw logs obtained from a DVAES-enabled device in order to determine specific types of personalization available to one or more DVAES-enabled devices.
---
US 8,234,119 B2

Alternatively, the personalization materials may be stored in one or more devices, in the CDS, or in an Internet application. The data access service locates these materials and makes them available to the VA generator. The VA generator may then initiate the rendering of personalized VA components in one or more of three optional steps. The VA generator interacts with the dialog controller of the VA to perform each of the personalizations and to produce VA components. Personalization of VA components using these materials may be a multi-part process. In some embodiments, the VA generator performs both parts of the process as one operation. In other embodiments, the steps are performed in two distinct operations. Generally, the operations are one of collecting user activity information that relates to a user's prior interactions with a DVAES, and performing a first operational analysis upon this information to determine patterns of use, patterns of failure, and/or patterns of interaction. Then, a second operation is performed in which the VA is personalized based upon the results of the analysis. In this example embodiment, the process assumes that the analysis operation is already performed and the resulting personalization materials are made available to the VA generator.

When a VA generator is notified of a change in the DVAES and/or the DVAMS, the generator loads the VA from the VA storage and executes the generation process for the VA to generate personalized instances of the VA components for distribution. If disparate devices require different renderings, the VA generator produces as many rendered instances of the VA components as required. An example rendering process is shown in FIG. 5. In this process, a VASS is notified that something has changed, and that it is necessary to render a VA.

As shown therein, in step 10110, the VA generator receives a notification indicating that an aspect of data or content has changed. In step 10120, the VA generator collects relevant DVAMS, DVAES, and VA configuration materials, and user specific personalization materials from various sources by calling the data access service of the VASS to obtain the materials. In some cases, the materials are already available on the VASS (e.g. in a local database, or in a cache). In other cases, the data access service must contact the appropriate service, database, or registry to obtain them.

Once the materials are collected, in step 10130 the VA generator determines the changed materials, and by inspecting the changed materials, determines the scope of the changes. After determining the scope of the changes, the VA generator determines the VAs that must be rendered in order to provide rendered VA components to the DVAES in accordance with the configuration and personalization materials.

Next, in step 10140 the VA generator loads the un-rendered VA from VA storage that is relevant to the notification. For each rendering of a VA that is required based upon the above change determination, the VA generator may take into account user preference materials, historical recognition performance, previous dialog interactions, and various device and environmental factors (e.g., network quality, background noise) associated with the environment(s) in which the VA is expected to be performed.

Then, in step 10150 the VA generator tailors a VA by associating the user's preference materials with a VA. The user preference materials may be used to adjust aspects of specific VA components, such as dialogs, language, audio, synthesized speech, and a variety of other items. In this way, a user may select the “sound and feel” of the voice applications that they are presented with. The user preference materials are obtained by the VA generator using the VASS's data access service, which in turn obtains the materials from information published by a DVAMS to a database, directory, or registry.
---
# US 8,234,119 B2

be stored in a CDS, may be obtained directly from a cache, or may be obtained from one or more DVAES systems. In other embodiments, the dialog personalization materials are stored in a DVAES-enabled device and are obtained directly from the device by the VASS's data access service. Further, the VA generator may also optionally generate personalized VA components with environmental personalization materials in step 10180. This results in VA components that have been additionally personalized to account for factors related to the anticipated performance environment.

Aspects of the DVAES-enabled device(s) and VAA(s) to which the personalized VA components will be distributed are considered in this step. Environment personalization materials use information collected about the environment that the personalized VA components will likely be performed in. These materials include VAA and DVAES-enabled device configuration information and other materials regarding network latency. These materials are used to adjust requirements for services that may not be available in specific devices and to determine which portions of a VA’s components are already available without additional publishing of the components.

In step 10190, the VA generator then publishes the personalized VA components to VA storage or forwards it to the VAA. The completely personalized VA components are now considered “rendered” and they are published to VA storage or delivered directly to the VAA. Publishing to VA storage involves making a local copy of the rendered VA components in VA storage and informing the DVAMS and the Content Distribution Manager that an updated VA component is now available.

In some instances, it may be necessary to send rendered VA components to multiple different VAAs. This could occur when a user has multiple different local devices, and the user wants to be able to access his VAs from each of the multiple local devices. In this situation, the DVAMS would ensure that the rendered VA components are sent to all the user’s VAAs on all the user's local devices.

In step 10200, the VA Generator determines if there are more VAs requiring rendering. If so, the process returns to step 10140, in which the next set of VA and personalization materials are selected for rendering. If not, the process terminates.

# The Operations, Administration, and Monitoring service

The Operations, Administration, and Monitoring service 9500 of the VASS is responsible for ensuring that the VASS components are working efficiently. The OA&M Service is also the DVAES component that interfaces with the DVAMS. The VASS’s OA&M service provides services similar to the OA&M service of a VAA.

Upon start up, the OA&M Service loads configuration materials and establishes a connection with the DVAMS. The OA&M service could operate in an active mode and/or in a passive mode. In active mode, the OA&M service starts all the other services in the VASS based on the order specified in the configuration data. In passive mode, all the VASS Services self-start based on a startup routine in the OS. Once the services have started, they register with the OA&M.

One or more VAAs could be deployed on a single DVAES-enabled device. Also, in some instances, the functions of a single VAA might be shared between two or more such devices. The establishment and configuration of the VAAs on the DVAES-enabled equipment would be controlled primarily by the DVAMS, as explained in detail below.

In some embodiments of the invention, the DVAES-enabled device could be a dedicated network appliance, similar to a cable set-top box or a cable modem. In other instances, the DVAES-enabled device could act as both the host for one or more VAAs, and perform other functions.
---
# US 8,234,119 B2

DVAES-enabled device could be a part of common network and telecommunications devices such as VoIP telephony optional telephony interfaces 3110; at least one network interface 3120; and optional DSP/audio hardware/drivers 3130.

Most existing customer premise equipment and consumer devices that could be DVAES-capable lack the DVAES components, configurations, and membership credentials that would allow them to participate in one or more DVAESs.

A DVAES-enabled device requires sufficient RAM to effectively run the DVAES components assigned to the device. The amount of RAM required is implementation dependent. Additional RAM can improve the effectiveness of a DVAES-enabled device and optionally may be included.

In many instances, it would probably not be feasible to retrofit existing devices so that they are DVAES-enabled, although this is certainly possible. However, it should be no problem to add the DVAES-enabling elements to many different types of commonly sold and distributed customer premise equipment and/or consumer electronics.

Thus, the Inventors envision that in the future, many existing types of commonly sold and distributed customer premise equipment and/or consumer electronics could be sold, pre-configured, with all the elements necessary for the device to be integrated into a DVAES. This would provide an easy way for customers to activate a DVAES service using equipment that is already present in their home.

It is appreciated by those skilled in the art that DVAES-enabled devices may be virtualized. Furthermore, the DVAES architecture components may integrate with and support components of extant legacy systems to facilitate migration from centralized voice service platforms to a distributed architecture.

FIG. 6 shows elements of a typical piece of DVAES-enabled equipment that would be located at a user's home or office. Alternatively, as noted above, the DVAES-enabled equipment could be part of a mobile computing device which connects to a wireless network.

The DVAES-enabled equipment includes a hardware layer 3100, an operating system (OS) layer 3200, an Audio and Signaling Layer 3300, and a DVAES-enablement layer 3400. The DVAES-enablement layer includes DVAES-enabling components, including at least one instance of a VAA 3410, 3410b, and VAA configuration materials 3420.

A DVAES-enabled hardware layer 3100 preferably provides computer hardware and firmware for the operation of DVAES architecture components. The hardware and firmware of the DVAES-enabled hardware layer 3100 is used to provide an operable computing platform upon which to host the DVAES-enablement layer 3400.

The device could also include optional telephony interfaces, such as FXO and FSO interfaces for connecting with telephony devices and central office hardware. These interfaces may be used to connect the DVAES-enabled device to a PSTN, VoIP, or an internal PBX system.

An optional DSP may be included to manage audio capture/playback, digitization, and speech conversion. An example DSP is a Freescale StarCore, from Freescale Semiconductor of Austin, Tex.

The device might also include other optional hardware, such as interfaces for a display screen, a keyboard, a mouse, a touch screen, other pointing device and the like (all not shown) as appropriate for specific implementations of a DVAES-enabled device.
---
# US 8,234,119 B2

from the functionality of the DVAES-enablement layer 3400. The audio and signaling layer 3300 of a DVAES-enabled device provides DVAES component interfaces to hardware audio and signaling services and network audio and signaling services (collectively audio and signaling services). Hardware audio and signaling services includes FSX interfaces connected to a telephone and audio I/O device (speaker/microphone or USB headset) interfaces. Network Audio & Signaling Services includes support for Voice Over network signaling and transport protocols and standards such as SIP, H323, MGCP, RTP, PSTN and WiFi or Bluetooth based audio I/O device interfaces.

The Operating System layer of a DVAES-enabled device comprises an optional cache 3210, network components 3220, operating system components 3230, configuration materials 3240 and an audio and signaling layer 3300. An optional web interface (not shown) for configuring device configuration materials may also be included.

The DVAES-enabled device's operating system could be based on an embedded version of the Linux or VxWorks operating systems, although embodiments that support embedded versions of Microsoft Windows (and Windows for Devices), Symbian, QNX, PalmOS, BlackBerry OS and other embedded operating systems are also envisioned. The DVAES-enabled device's operating system additionally comprises the drivers, modules or loadable operating system components required to identify, interface to, and operate each type of hardware present in a DVAES-enabled device.

In Linux-based operating systems, these drivers are sometimes called modules or device drivers. Modules for FXS and FXO interface cards, as well as audio I/O devices are envisioned as part of the device operating system layer.

The network components of a DVAES-enabled device include protocol stacks, network management components (e.g. SNMP management components), routing software, protocol and network address translation components, and firewall components. These components include any required configuration files or other software required to make them operate. The networking components preferably operate using the TCP/IP protocol, although other protocols are envisioned.

In some embodiments, the DVAES-enabled device's networking layer may include networking components for managing VoIP calls, including, for example, such components as a SIP stack or H.323 services. Components required to interface to external PSTN and PBX systems are supported as part of this layer. Collectively, all such components are considered part of the network layer of a DVAES-enabled device.

The network management components may include remote management and monitoring agents configured to manage and report upon the status of DVAES-enabled device operations to one or more DVAMSs. The network management components may include SNMP-based trap mechanisms, SNMP agents, TR-069 agents, or other remote management and monitoring components of types well known to those skilled in the art of network-based device management and monitoring.

A DVAES-enabled device preferably provides an audio and signaling layer 3300 to abstract the functionality of network voice and data mechanisms from the OS layer 3200 and from the DVAES-enablement layer 3400. The audio and signaling layer 3300 provides audio I/O device abstraction for DVAES components. In one exemplary embodiment, the audio and signaling layer 3300 abstracts a local audio device such as a microphone and speaker into an input/output device associated to a VAA, without regard to the type or location of the physical audio I/O device.

In other embodiments, the audio and signaling layer 3300 provides support for network voice components of the DVAES-enabled device, such as support for VoIP. The configuration materials may be stored in any combination of flat files, XML files, registry databases, or other databases as dictated by the operating system, network, and audio and signaling layers of the device.
---
# US 8,234,119 B2

Layer components being configured. In some embodiments, the configuration materials may be stored in a cache. In a first embodiment, the device configuration materials are not originally stored in non-volatile memory of the DVAES-enabled device itself. Rather, these materials are loaded into each DVAES-enabled device when it boots and requests its network address and other information from the network. Traditional mechanisms for providing device configuration materials include the well-known BOOTP, DHCP, and the TFTP protocols. Alternatively, some or all of the device configuration materials may be stored within a network-based cache mechanism such as a content distribution service, and may be obtained by the device using protocols appropriate to accessing the content distribution service. Some of these protocols include HTTP and FTP.

In other embodiments, at least some of the device configuration materials are stored on each DVAES-enabled device, either within the DVAES-enabled device's cache, or in a separate configuration area used to persistently store these materials. Device configuration materials may define the locations and addresses of well-known services that are available to the DVAES-enabled device, such as a DVAMS with which a device is to register, or the location and addresses of specific network services usable by the device such as known CDS servers, external ASR or TTS servers, and the like.

In addition to definitions for external DVAES services, device configuration materials also define the DVAES-enabled services such as the number and configuration of VAAs operating on a DVAES-enabled device, locally cached copies of DVAES-specific device registration materials, and configuration materials that associate specific hardware services and devices with each local VAA instance.

In some more specific embodiments, device configuration materials describe specific addresses for each DVAMS the device must report operational details to (for example, using SNMP). In some embodiments, the device configuration materials may provide, or may reference, specific device identification materials that may be used to uniquely identify the specific DVAES-enabled device. These materials may include unique MAC addresses for use by the network interfaces, a unique device ID assigned to the device, a public-private key pair, or other materials. In some embodiments, the configuration materials may include authorization and authentication materials that permit access to external services. These authorization and authentication materials may be unique to the DVAES-enabled device, or may be shared across a plurality of devices.

In some particular embodiments, a DVAES-enabled device may store within its configuration materials a list of its capabilities, including such items as the amount of memory, processor resources, telephony line interfaces, components loaded and configured for use, etc. This information may be automatically generated on demand, may be static, or may be a combination of static and dynamically generated information. The capabilities information provides the DVAES-enablement layer and DVAES management systems (such as DVAMS) information about the capabilities of each specific device.

In still other embodiments, the device configuration materials define specific limits and capabilities of a DVAES-enabled device, and may include limits upon the capabilities of the device. These device configuration materials may define artificial limits in the capabilities of a device, either for enabling resource sharing between components or to provide software limitations to capabilities that may be removed when the device is activated. For example, specific capabilities of a DVAES-enabled device may only be enabled based on the level of service that a user purchases.
---
# US 8,234,119 B2

In step 4120, the DVAES-enabled device then provides information about the device to the DVAMS, including its unique ID, any DVAMS or DVAES-credentials already in the device, and possibly a capabilities list. Unique IDs may take the form of MAC, digital certificate, public key, or any other method for uniquely identifying the individual device, and are of well-known construction to those skilled in the art.

A DVAES-enabled device is registered with at least one DVAMS when it is first integrated as part of a DVAES. Registration is preferably automatic and performed at the hardware and firmware level. In one example embodiment, the registration process is started when a DVAES-enabled device performs a broadcast to locate a DVAMS, receives a response that includes information about the DVAMS's address; and then proceeds with the registration as described below. In some embodiments, the broadcast/response is part of a DHCP or BOOTP request/response cycle that occurs when the DVAES-enabled device is connected to a network. In alternative embodiments, the broadcast/response mechanism is performed after the DVAES-enabled device is present on the network (e.g., has a network address). Alternatively, if a DVAES-enabled device is already present on a network (e.g., has a network address), a DVAES-enabled device may start the registration process by contacting a well-known service such as a directory or registration service from which the location of an appropriate DVAMS service may be determined.

In step 4130, the device receives a membership credential from the DVAMS. The membership credential may be directly downloaded to the device, or it may be made available in a directory, database, or content delivery service, from where it is subsequently distributed to the device. Each membership credential associates a specific device, by means of its unique ID, with a specific DVAMS.

In step 4140, the device stores the membership credential within the device. Preferably, the DVAES membership credential is stored with the device configuration materials, but alternatively may be stored with specific VAA configuration materials or may be stored in other places within the device. In some embodiments, the membership credential is further stored in a content delivery service.

Finally, in step 4150, the device downloads (or has distributed to it) and stores any required DVAES-enablement layer components and configurations from the DVAMS. In some embodiments, the device receives the actual required components and configurations from a DVAMS. In other embodiments, the device receives a list of components that are required by the device, and the device is responsible for obtaining these materials via alternate means, such as accessing the materials from a VASS or a CDS.

The DVAES enablement layer materials may include various implementations of one or more VAAS, VAA configuration materials, device configuration materials, user configuration materials, device components, and any other required components of the DVAES architecture. Each implementation of downloaded materials may be embodied as different instances or versions that may have similar or differing features and capabilities.

FIG. 7 illustrates an exemplary set of process steps taken by a device in order to register itself with DVAMS. In step 4110, a device initiates a connection to a DVAMS. The connection can be made using information that is pre-configured on the device and that specifies the DVAMS to access. Alternatively, the connection can be made by referencing a service that specifies the DVAMS to access. In other embodiments, the device may download information that specifies the DVAMS to access, or use downloaded information that specifies a particular service provider, and the service provider may then specify that the device register with a particular DVAMS.
---
# US 8,234,119 B2

DVAES components are, in most embodiments, inherently downloadable into a DVAES device. DVAES components may be directly downloaded, or if stored in a non-volatile cache, automatically updated by refreshing their cache-based storage. The downloadable nature of the components is embodied in their packaging method. For example, in some embodiments, the DVAES components may be written in Java and are deployed in Jar or Ear files. In other deployment environments, DVAES components may be written in C++ or C# and are deployed as part of .NET assemblies using MSI install packages. In other embodiments, the applications may be developed in C or assembly language, and require third party installers.

The above registration process is exemplary in nature. Many other variations would be possible to register a piece of DVEAS-enabled equipment with a DVAMS.

# FIG. 8

illustrates another process embodying the invention by which a DVAES-capable device is registered, has all required components downloaded into it and is made ready for use by one or more users. In step 5110, the device starts up. In step 5120, the device checks its state to determine if it is already registered with a DVAMS. If the device is unregistered, in step 5122 the device collects information from the user (account number, etc) and starts the combined registration process. In step 5124, the device registers itself in accordance with a "device registration process," such as the one just described in connection with FIG. 7. In step 5126, the device would receive a membership credential.

If the device determined, in step 5120, that it was already registered, the method would have proceeded directly to step 5130. If the result of the check in step 5120 indicated that the device was unregistered, then after the registration process is complete, the method will eventually reach step 5130. In step 5130, the device performs any required downloads and updates its configuration materials. The device also re-starts any required services, or optionally reboots.

In step 5140, the device provides user-provided account materials, and then in step 5150, the device associates itself with one or more users of the system and reports that association to a DVAMS. In step 5160, the device performs any required downloads and updates its configuration materials. Also in step 5160, the device would re-start any required services, or optionally reboots, depending on whether updated materials requiring such an action were downloaded.

In step 5170, the device registers any required VAAs with a DVAMS. In step 5180, the device receives VAA membership credentials. Finally, in step 5190, the device performs any required downloads and updates its configuration materials, and the device re-starts any required services, or optionally reboots.

The above discussed methods explain how a DVAES device would initially register itself with a DVAMS, and then acquire any necessary configuration materials and/or credentials. For various reasons, a DVAES device may need to replace or update its configuration materials after the initial configuration process. For instance, a DVAMS may identify that one or more components on a device are missing, or are out of date and need to be replaced. An example of components to be downloaded or updated would include a VAA, configuration materials related to a VAA, device drivers, program executables, device configurations, and the like. Generally, replacement of these components in the device may not require a complete reset of the device and can be effected by downloading the components, and performing a restart of the affected service or services. In some cases, rebooting the affected service or services may be necessary.
---
# US 8,234,119 B2

In one instance, a single user may end up with multiple Default Voice applications, e.g. Voice applications that are loaded on his local device. In this instance, a first VAA could be configured to perform VA components related to the user's personal use, and a second VAA could be configured to perform VA components related to the user's professional use.

In another similar situation, the user may have registered for voice services with two separate service providers. For instance, assume that a first DVAES is operated by a first operator such as Comcast, and a second DVAES is operated by a second operator such as Verizon. Further assume that the user has registered to obtain voice services from both Comcast and Verizon. Here again, Comcast could be providing the user with services related to his personal life, and Verizon could be providing services related to the user's professional life.

In any event, two separate VAAs may be loaded onto the user's local device, one of which is registered with and controlled by the Comcast DVAES, and the other of which is registered with and controlled by Verizon. There would be no inherent conflict in loading both VAAs onto the same customer device. And the DVAMS for the respective service providers would each control, update and maintain their respective VAAs loaded onto the user's device.

In still other embodiments, a single piece of local equipment may be providing support for a plurality of users. In this instance, each of the users could make use of a different VAA. Here again, the VAAs could be provided by, updated and maintained by the same DVAES, or by different DVAESs operated by different operators.

There are a plurality of reasons for deploying individual devices that utilize disparate VAAs, including, for example, different authorization and personalization domains, separation of content and users, and disparate DVAES. Different operator, authorization, and personalization domains occur when a DVAES operator or operators of external systems with which VAs interface require separation of authorization and authentication materials. In some cases, these materials are mutually exclusive or would require additional logic to determine which set to use from a plurality of options.

In other instances, a VAA could operate in a virtualized manner, and not be bound to specific hardware until they are executed. One example of this type of virtualization is deployment of a VAA using software such as VMWare (commercially available from EMC, of Hopkinton, Mass.), Xen (public domain), or virtual server (commercially available from Microsoft of Redmond, Wash.). This means that a VAA may be loaded onto a particular DVEAS-enabled device only after a user identifies that he wishes to use that device to access a voice application.

Each VAA is configurable using VAA-specific configuration materials. These materials may be stored within a DVAES-enabled device, or may be loaded from cache, a CDS, or from a DVAMS or VASS on an as-needed basis.

In one aspect, the VAA configuration materials comprise definitions of the services and components that the VAA requires to operate as configured. These services and component definitions may name services local to the device (such as an ASR or TTS service), or may name remote services (such as remote ASR or TTS services, a DVAMS, TASS, or CDS service).

The configuration materials may also specify the number of instances of each service to start for the voice browser pool (e.g. a number and types of Voice browser sessions required), and may further specify the voice applications that each Voice browser instance may perform.
---
# US 8,234,119 B2

# Operation, Administration, and Monitoring (OA&M)

Service (6160). The VAA data (e.g. ANI) to and from the Audio and Signaling Session. The cache 6200 may be broken down into an optional cache interface 6210, an optional Cache 6230, and an optional cache manager service 6220.

The Line Manager, based on rules or system events, may switch a voice session connection with an Audio and Signaling Session from a first voice browser to a second voice browser. This has the effect of switching the user from one VA to another. Alternatively, the Line Manager may accept instructions from a voice browser to pause a voice session and switch the Voice session to an alternate Voice browser.

A basic channel provides a uni-directional or bi-directional interface to an Audio and Signaling Session that supports, for instance, a microphone & speaker audio source. This implementation typically relies on the drivers of the DVAES enabled device. A telephony channel is a more advanced implementation of a channel as it provides an interface to Audio and Signaling Sessions that support phone type connections (e.g., an analog telephone, a cordless telephone, WiFi, VoIP, Skype, etc.).

A telephony channel propagates audio and signaling events uni-directionally or bi-directionally between a Voice Browser to an Audio and Signaling Session. The Line Manager can support multiple Voice Sessions based on the number of audio and signaling sessions supported by the DVAES enabled device.

The line manager component 6110 manages instances of Voice Browsers. The line manager may create voice browser instances when a VAA is started. One or more voice browsers are managed in a pool by the line manager. The specifics of the number and type of voice browsers that are activated are based on VAA configuration data.

When an audio and signaling session is initiated, a request is made by the audio and signaling layer 3300 to the VAA’s line manager 6110 for a voice session. The line manager establishes a voice session by accepting the request and associates the Voice session with one or more VAA components based on VAA configuration data or rules. In some embodiments, this assignment activates a voice browser.

In some cases, the line manager instantiates new Voice Browser instances if a sufficient number of Voice Browser instances are not available. The line manager 6110 also manages the starting, stopping, and suspension/resumption of specific instances of voice browser sessions based on VAA requirements, system, voice browser, audio and signaling session instructions, and/or the configuration materials.

Upon activation of a voice browser, the line manager 6110 provides the newly activated voice browser data provided by an Audio and Signaling Session. In the case of a session connected to a public telephony system, the data provided may include any call information provided by the public telephony system such as call time, caller ID, and caller name.

An Audio and Signaling Session connected to a Voice session could be as basic as an analog phone connected to an FXS or FXO interface on a DVAES enabled device, or as advanced as a VoIP or Skype-like connection. The Audio and Signaling Session could also be a PBX that treats the VAA as an extension to the PBX.

A telephony channel in the line manager may be activated instantly when the user picks up a telephone handset connected to an FXS interface of a DVAES enabled device, or it could be activated when a PBX sends a request to a DVAES-enabled device to accept a SIP call.

Effectively, in doing so, the line manager enables the VAA to perform a Voice Application on the off-hook event of a connected telephone device, and/or when a DVAES enabled device receives a phone call.

During the Voice session, a telephony channel accepts and propagates standard telecom instructions and call/network events.
---
# US 8,234,119 B2

example, a first voice application interpreter (VAI) may not support any telephony features, hence the only voice application that the interpreter could perform is one that has no telephony instructions. Alternatively, a second, more complex voice application interpreter would support the complete VoiceXML 2.0 standard, which includes telephony standards.

In embodiments that include a plurality of caches (e.g. a VAA and a device cache), the VAA cache may make a request to the device's cache, which makes a request over the network to the source. The configuration of cache behaviors is defined by caching rules. Unlike traditional proxy-based cache systems, the cache with a cache manager component extends local as-needed caching algorithms to content distribution service components, and further provides predictive and push-based cache updates to the proxy server.

The size of the cache, cache update frequency, caching rules, caching schemes to use, lookup locations for a CDS, and content sources at a DVAMS and/or a VASS are specified as part of the appropriate layers (e.g. devices, or VAA's) configuration information. A Voice application interpreter may additionally support scripting languages such as ECMAScript or a similar mechanism that extends the voice application specification with scripted logic.

As described above, the configuration determines whether a single cache is provided for an entire DVAES-enabled device, whether a plurality of caches is provided at the VAA level, or whether a combination of the two distribution strategies are deployed. The cache manager component provides active management of the cache associated with each VAA. Each cache manager component is started when its respective VAA is started on a DVAES-enabled device.

The cache manager could use rule-based configuration information to determine the size of the cache, cache update frequency, and other parameters related to the management of the cache and the cached materials. In some embodiments, the cache manager may be shared between VAA instances on a specific device.

The cache manager is preferably configured to proactively review the contents of the cache and to refresh the cached materials on the basis of predicted use. For example, a cached item that is used regularly will be updated in the cache more frequently than an item that is not used regularly. This approach reduces the network latency apparent to a user when a voice browser is performing a VA component using cached components by limiting the number of times that the cache must be refreshed while VA components are performing in real-time.

The cache manager may also be configured to register a messaging interface to receive update requests from other components of a DVAES or DVAMS. Upon receipt of a message indicating a change in cached materials, the cache manager automatically initiates a refresh of its cache of these changed materials. In most cases, the refresh operation can occur in the background without the user noticing the operation.

Once a voice browser session is initiated, the voice application interpreter required to process the voice application is activated. The voice application interpreter would then typically load and validate the first VA component into memory and begin to perform the VA component by interpreting, running, or playing each of said VA’s components.

In some embodiments, the cache manager may publish a public interface outside the device for use by the DVAMS, a VASS, or other devices to provide directions to update specific materials stored in the cache. This interface can be a programmatic interface, a specific protocol, or a web-enabled interface using a protocol like SOAP over HTTP to service these requests.

Each voice browser provides a runtime environment for performing voice applications components. A voice browser comprises a voice application interpreter and the necessary messaging interfaces between the voice browser, shared VAA services, and components such as Line Manager, ASR, TTS, and OA&M Services.

There may be multiple types of voice browsers, each with their own different voice application interpreters. The type of a voice browser required is based upon its need to access services of the VAA and the DVAES enabled device, upon characteristics of the voice application interpreter, and upon instructions of the VA component being performed. The list of required VA components may be found in the manifest. This permits the VA’s performance to progress without delays that would otherwise occur.
---
might occur if VA components were obtained from a network resource. Pre-fetching VA components eliminates a user's perception of poor performance by providing near-real-time VA component loads during VA performances. Performance improvements are attained by limiting the amount of time that a user must wait for a VA component to be loaded (including collecting VA components from external servers), and in support of the VA components, the Voice Application Interpreter performs the component to enable interactions with the user. Additionally, the VA components also have the ability to instruct the Voice Browsers to load and transition to other VA components. A meaningful interaction is typically established by loading and transitioning to and from many VA components. The possible permutations and combinations of the VA component performance sequencing are generated by the VA in the VASS during the rendering process. Furthermore, a voice browser and voice application interpreter further enable the performance of a VA component by accepting input from a voice session, processing said input in accordance with instructions provided by a VA component, and by communicating instructions between a voice application interpreter and a Voice Browser based on aspects of the currently loaded VA components.

Additionally, a voice application interpreter may pass service requests to other VAA components and services. Alternatively, a voice application interpreter could also support its own network component, such as a HTTP component, to fetch VA components from cache or remote locations. Preferably, a voice application interpreter would have the ability to instruct the voice browser to play an audio source, such as an audio file which is a VA component, and receive processed user speech, DTMF input, or telephony signaling information. Optionally, an implementation of the voice application interpreter may support Multi Modal capabilities that can perform VA components that instruct the Voice Browser to process voice input and output text to a screen, or process textual input and output audio to a speaker. VA components provide instructions to the voice application interpreter, and the voice application interpreter may in turn instruct other VAA components and external services to do certain things based on the instructions it receives from the VA component.

The voice application interpreter may function in an instruction only mode or in a control mode. The controls include the capability for a user to issue commands like Back, Forward, Repeat, Home, Main Menu, etc., and for the Voice Browser to process such input without any performance instruction from the VA component. The voice navigation facility would be available to all applications. In this embodiment, the Voice Browser will pass instructions to the ASR service independent of the VA component performance. Optionally, the voice browser may provide comprehensive error and exception handling support to all VA components. By doing so, the VA components errors and exceptions are always handled in a standard manner without any special handling. A VA component may choose to override or suppress such capabilities either via instructions in the VA components or via configuration parameters.

Each voice browser may provide detailed logs of internal voice browser events to the OA&M Service. The voice browser log items may include details of one or more Voice browser sessions, including start time, end time, voice browser ID, line manager channel ID and type, Audio and Signaling session ID and type, VA Component instruction, Audio Played, ASR Service ID, ASR or DTMF Request, and ASR or DTMF response. Additionally, the voice browser may include detailed error messages. The logging level provided by the Voice Browser is configurable and may range from severe to warning.

Local Services Engine (LSE) 6130 is a VAA execution environment for pluggable utility components that provides a
---
# US 8,234,119 B2

Voice Browser and VA components additional application Manager to receive the audio data directly from the Line processing and logic Support for the performance of VAS. Manager. In this case, the Voice Browser would be functioning in instruction only mode, and would have no control of the audio stream. The ASR session could be active and persistent for the duration of the voice browser session, hence maintaining multiple recognition contexts for the entire duration of the voice browser session. Alternatively, the ASR Session could be transient and could be established and destroyed several times during the course of a Voice browser session. Also, in some embodiments an ASR session could be active and persistent for the duration of the voice session. In this case, the ASK Session could potentially be maintaining multiple recognition contexts to support more than one Voice browser.

In other cases, the logic of determining and controlling the order of the VA component performance may be provided by the LSE. For example, the decision to switch to DTMF VA components if background noise is hindering speech recognition may be initiated by the LSE. In still other cases, the Local Services Engine provides VASS-like features of rendering VAS for key Voice applications in order to eliminate any network latency or dependency for performing the Voice Applications.

The LSE provides a standard pluggable interface API that will allow LSE utility components to operate. The Voice Browser may also provide LSE messaging constructs to allow a VA to access the LSE utility components. The LSE may propagate requests and data received from a Voice Browser to the appropriate LSE utility components. The LSE utility component operates on that request. Such operations may be synchronous or asynchronous. An example of a synchronous request is an authentication request to an external system. Once the requests are processed by the LSE components, the appropriate output is returned to the VA being performed by the Voice Browser.

The ASR Service 6140 provides Speech Recognition features to a VAA. The ASR service abstracts the interface to commercial Speech Recognition engines and provides a standard interface to access the Speech Recognition engines. The Speech Recognition engines are typically locally deployed on a DVAES Enabled device and provide a standard API or protocol such as MRCP to provide Speech recognition features to the VAA. Alternatively, the ASR service may provide an interface to a network based ASR engine via standard or custom protocol. Commercial Speech Recognition Engines include IBM, Nuance, and Sensory.

The voice browser initiates a connection with the ASR Service when VA components issue a speech recognition request. Such a connection between the ASR service and the Voice Browser is called an ASR Session. An ASR Session has a unique ID. The ASR could provide an instruction and transport session, an instruction only session, or a transport only session. An instruction and transport ASR session provides a voice browser the ability to instruct the ASR engine to load a grammar (a VA component) by providing a reference to the grammar and to begin recognition upon receiving such instruction.

The ASR Service would then be waiting for the transport of the audio stream from the voice browser. Once the audio is received, and the ASR engine processes the audio, the ASR service provides the recognition results back to the Voice Browser. Alternatively, an ASR service could establish an instruction only session with the voice browser. In this case, the voice browser would instruct the ASR engine to load a grammar (a VA Component) by providing a reference to the grammar and the Voice Session ID with the Line Manager.
---
# US 8,234,119 B2

tion component would verify the utterance against a registered voice print and provide the verification results to the voice browser. The ASR service may access an external voice print database to complete the verification. Alternatively, the ASR service could also perform the speaker verification process by accessing a remote speaker verification service.

The TTS Service could also establish a transport only session with the Line Manager to send the audio directly to a TTS Session with the Line Manager. In this case, the Voice Browser would be functioning in instruction only mode and would have no control of the Audio Stream.

Each voice browser, through its Voice application interpreter, may support a plurality of grammars. This could include DTMF grammars, and ASR grammars. The voice browsers would preferably support some combination of GrXML, ABNF and NLSML (Natural Language Semantic Markup Language) to establish a recognition context for the recognizer to process spoken utterances.

The recognition engine would either be provided the grammar by the voice browser, or the recognition engine would be provided a URI/URL reference to the grammar, in which case the recognition engine would fetch the grammar from a network source. Once the grammar is available, the recognition engine would compile the grammar (if it is not pre-compiled), load the grammar, and establish a recognition context for the spoken utterance.

The recognition engine might also record the utterances and provide the recordings for use within the Voice application. The ASR Service 6140 would preferably provide detailed logs of internal ASR Service events to the OA&M Service. The ASR Service Log items could include details of all ASR sessions, including Start Time, End Time, Voice Session ID, Browser ID, Line Manager Channel ID and Type, Audio and Signaling session ID and Type, ASR or DTMF Recognized output, confidence score, n-best list, and Recorded Audio. Additionally, the ASR Service logs could include detailed error messages.

The Logging Level provided by the ASR Service may be configurable and may provide varying levels of logging in response to a configuration setting. The TTS Service would provide detailed logs of internal TTS Service Events to the OA&M Service. The TTS Service Log items could include details of all TTS sessions, including Start Time, End Time, Voice Session ID, Browser ID, Line Manager Channel ID and Type, Audio, Signaling session ID and Type, text, and a resulting synthesized audio file. Additionally, the TTS Service logs could include detailed error messages.

The TTS Service 6150 dynamically converts text-based content to close-to-natural sounding speech and provides such capability to the Voice Browser. The TTS service abstracts the interface to commercial TTS engines and provides the VAA a standard interface to access the ITS engines. The TTS engine typically is locally deployed on the DVAES enabled device and provides a standard API or Protocol to provide TTS features to the VAA via the TTS Service.

Alternatively, the TTS service could provide an interface to a network based TTS engines via standard or custom protocol. Commercial TTS Engines include, IBM, AT&T etc. The TTS Service would receive an instruction from a voice browser to convert Text to Audio. The voice browser would initiate a connection with the TTS Service when a VA component issues a TTS request. Such a connection between the TTS service and the voice browser is considered a TTS Session. A TTS session has a unique ID. A TTS session could be an instruction and transport session, an instruction only session, or a transport only session.

An instruction and transport TTS Session with a voice browser provides the voice browser the ability to instruct the TTS engine to convert text to synthesized audio, and to begin the conversion. Upon receiving such an instruction the TTS Service would convert the text to synthesized audio and transport the audio back to the voice browser. Alternatively, the TTS service could establish an instruction only session with the voice browser.
---
# US 8,234,119 B2

Assuming the VAA has not already been registered, in step 8130, the VAA contacts a DVAMS. The DVAMS used may be the same DVAMS with which the device itself registered, or a different DVAMS. The OA&M Service may receive and store log and error events received from the VAA components and services. The OA&M service may propagate such log and error information to the DVAMS and optionally to an additional Network management system. Additionally, the OA&M service may send a health heartbeat signal to the DVAMS.

The OA&M service may continue to function if the DVAES-device is temporarily disconnected from the network. The OA&M Service would cache normal real-time logs until a connection is available. If the cached log size is too large, extra logs are purged as necessary to free up space to record the logs.

VAA's may be clustered to provide redundancy, to distribute processing loads, and to optimize the use of specific resources. In some embodiments, VAA services may be provided by a plurality of DVAES-enabled devices, with the dispatch of specific voice sessions to any of a plurality of VAA instances operating on disparate DVAES-enabled devices. By utilizing the voice session transport mechanisms in this manner, VAA services may be provided by whichever DVAES-enabled device is able to best provide the requested services at a specific point in time.

In addition, VAA services may be provided on specific hardware platforms in which specialized hardware assistance is provided. For example, if a DVAES includes a high-end server that provides complex speech recognition, a VAA may be configured to attempt local speech recognition on the local hardware, but to send complex or unrecognizable speech to the high-end server for further analysis. Upon receipt of the results from the high-end speech recognition server, the VAA may continue processing of VA components locally.

A VAA registers itself with a DVAMS when it is first instantiated. The registration process associates one or more specific DVAES-enabled devices, and the capabilities of those DVAES-enabled devices, with a specific VAA. The registration also signifies that the VAA instance is available for use within one or more VDAEs, which will be explained in greater detail below.

In some embodiments, a VAA may be present on a DVAES-enabled device when the device registers. However, the VAA itself needs to register with the DVAMS to receive the appropriate membership credentials and to make it available so users may be allocated to it. In other embodiments, "new" VAAs are instantiated, either by pushing them from a central repository, or by instantiating a “new” VAA (or portions thereof) on a DVAES-enabled device by downloading VAA materials.

Each “new” VAA registers with a DVAMS upon instantiation, and provides information to the DVAMS regarding its capabilities, resources, and its association with specific DVAES-enabled device(s).

FIG. 10 illustrates an exemplary set of steps taken by a VAA in order to register itself. This process assumes the VAA is being instantiated on a DVAES-enabled device that has already registered with the DVAMS.

In step 8110, the selected VAA starts. Next, in step 8120, the selected VAA does a self-check to determine if it is registered. The self-check looks for materials provided by a DVAMS when the VAA is registered, and if found, uses these materials to determine if the VAA is registered. If the VAA is already registered, the process is complete. The VAA may optionally perform an integrity self-check to ensure that it is complete and has not been tampered with. If the integrity self-check fails, the VAA shuts down without further processing.
---
# US 8,234,119 B2

the session with a specific line manager, based upon attributes of the session such as the hardware device, ANI, or other attribute.

# 3. System configuration

which includes setting parameters and configuration files, executing recovery routines, and platform image rollback capabilities.

# 4. Allocation of resources

to individual users, DVAES-enabled devices, and services to effect a smoothly operating DVAES. This allocation of resources could help to establish one or more Virtual Distributed Application Environments (VDAEs), which are discussed in more detail below.

# 5. Collection and analytical processing

of system data produced during the operation of each DVAES. This data primarily includes system configuration settings and information collected during runtime from various DVAES services and components. For instance, the data could include monitoring results, tuning logs, and error notifications. As noted above, this data can be analyzed and used during the VA rendering process to help customize or personalize individual rendered VA components that are allocated to particular users.

One of the important functions performed by the DVAMS is the registration of users, DVAES-enabled devices, VAAs and VAs. The DVAMS may maintain one or more registration directories to track registration information, and associated credential information. The DVAMS registration directories can function to integrate and publish information about a user, a group of users, devices, VAAs, VAs and VASSs. The registration directory may be constructed using a commercial directory product such as openLDAP (open source). Alternatively, commercial directory services such as those provided by Novell (Provo UT) may be used. In other embodiments, a database such as those commercially available from Oracle or Microsoft may be used.

Finally, in step 7180, the voice browser performs the VA to enable interactions with the user.

# The Content Distribution Service

The Content Distribution Service (CDS) may be deployed in strategic locations of the network. The CDS is an optional component of a DVAES that may be helpful to overall system performance when the DVAES user base substantially increases. The CDS provides network-based caching of content such as VA components, audio files, grammars, etc. in the broadband service provider's network. This caching helps performance by reducing network traffic latency by moving static content closer to the network edge.

Content Distribution Service systems are well understood by those skilled in the art, and are provided commercially by companies such as Akamai Technologies, Boston, Mass.

# The Distributed Voice Application Management System

A Distributed Voice Application Management System (DVAMS) is responsible for operating, monitoring, and administering a DVAES. The DVAMS also provides device, user, and DVAES-component registration services, and provides administration support for configuring one or more Virtual Distributed Application Environments (VDAEs) that may be deployed using specific DVAES implementations.

The DVAMS hardware includes proxy servers, web servers, application servers, load balancers, and other commercially available systems that are integrated to accomplish the goals, functions and purposes of the DVAMS. Foundation software for a DVAMS includes standard server based computing technologies such as Dot-Net, PHP, and Java.

# Some of the functions performed by the DVAMS include:

1. Real time voice application management, which includes voice application installation, activation, deactivation, monitoring, and parameter configuration.
2. System monitoring, which includes monitoring hardware and third party software, monitoring for errors, warnings and notifications.
---
# US 8,234,119 B2

available to the users/groups of users. The users could be grouped based on regional locations, or communities, or based on their membership in a particular organization. An operator may enable a device associated with a user using the Service Administration Portal. Activation of the device will allow the user to access the different voice applications using the device.

In step 17140 the DVAMS would create a user ID, if necessary. As mentioned above, a user could be authenticated in various different ways, including through a voice print analysis. Thus, the input or generation of a user ID and password may not be necessary.

In step 17150 the DVAMS checks to see if a DVAES-enabled local device which is available to the user is already registered. If not, the process would terminate. Of course, the user could always return to the portal after a device available to the user has been registered. Also, as explained below in connection with FIG. 14, once the user is registered with the system, the user could access the DVAMS using an activated and registered DVAES-enabled device to associate himself with the device.

The Operator may additionally create one or more VDAEs using the Service Administration Portal, and assign users, applications and associated devices to particular VDAEs. The Service Administration Portal could also be used by an operator to generate reports and device monitoring and error notification information that would facilitate management of the applications and devices associated to a user.

The Network Operations Portal 11120 could be used by Network Operations Center (NOC) personnel to manage and monitor the underlying hardware and software elements of the DVAES. Network-centric monitoring applications are well understood by those skilled in the art. The Network Operations Portal could also be a web-based application.

If the result of the check in step 17150 indicates that a DVAES-enabled device available to the user has already been registered, then in step 17160 the DVAMS produces configuration materials, including binding materials for user/devices. In optional step 17170, the DVAMS may also produce other optional configuration materials. In step 17180 the DVAMS pushes the configuration materials to a directory. A notification may also be sent to an associated VASS of this change in the system configuration, which would cause the VASS to render personalized VAs to the device associated with the user.

In step 17190, the DVAMS would push configuration materials to the device itself, possibly via a CDS. An optional notification may be sent to the device or DVAES components to facilitate the pushing of the materials from the CDS to the device.

As noted above, if a user has been registered and activated, and the user needs to associate himself with a DVAES-enabled device, the association could be accomplished using a VA. This might be necessary the first time that a user subscribes to the DVAES, or the user might wish to associate himself with a second or additional device in the DVAES. For this to be possible, the user would need access to a DVAES-enabled device, and that DVAES-enabled device and a VAA on the device would need to be registered and connected to the DVAES. FIG. 14 illustrates such a process.

In step 16110 the VAA would connect to a registration service in a DVAMS. Next, in step 16120, the DVAMS would identify the VAA from configuration materials. In step 16130 the DVAMS would bind the VAA to the user. Then, in step 16140, the DVAMS adds or updates the user information in a registration database.

Note, the processes of registration of a DVAES-enabled device, a VAA, and optionally a user may all be combined in a single process.

Returning now to a description of the other elements of the DVAMS, the Messaging Services 11300 of a DVAMS could comprise, among other things, a Device Messaging component 11310, a VAA Messaging component 11320, a VASS Messaging component 11330, and an External Messaging component 11340.

The Device Messaging component could operate to send notification messages to DVAES-enabled devices. This could include messages regarding cache updates and refresh notifications. In addition, the Device Messaging component could function to receive messages from DVAES-enabled devices. Received messages could include device operation logs, and error messages.

Likewise, the VAA Messaging component 11320 could send messages to VAAs regarding cache update and refresh notifications, or regarding the need to receive new VAs. The VAA Messaging component could also function to receive and process messages from operating VAAs, including operation logs, and error messages.

In step 17110 the User clicks on the new customer registration link. In step 17120, the link takes the user to the new customer registration page. This page is hosted/controlled by a DVAMS. In step 17130 the user inputs personal information via the web interface. The personal information could include Name, Address, Phone Number, a Password, a list of Device ID(s) (as provided by the device documentation), service selections, and additional personalization information.
---
# US 8,234,119 B2

The VASS Messaging component could operate to send messages to VASSs regarding such things as the need to render new VA components for particular DVAES-enabled equipment, or the need to re-render VA components to a particular user's DVAES-enabled equipment to further modify or personalize the VA. The messages could also direct VASSs to transfer or copy various items of content into one or more CDSs. The VASS messaging component could also operate to receive messages from the VASSs, such as operations logs and error messages.

The External Messaging component 11340 could be used to send messages to various users, and/or to various third parties, such as service providers that are available to users via the DVAES. For instance, audio and/or e-mail messages could be sent to users to advertise the availability of VAs. The decision to generate these sorts of messages could be based on the user's patterns of use, or their personal characteristics. Likewise, the External Messaging component could generate and send messages to third parties, like service providers, to inform them of new DVAES capabilities, or the existence of new user-subscribers who might be interested in using their services.

The DVAMS Services component 11200 can be broadly divided into Device Services 11210, VAA Services 11220, VA Services 11230, and VASS Services 11240. The Device Services component 11210 could include, among other elements, a VAA Provisioning and Upgrades component 11212, a Monitoring component 11214, and a Configuration component 11216. These services provide support for device registration, deployment, and device tests, as well as monitoring and configuration services.

The Device Provisioning and Upgrades component 11212 could include deployment and boot testing for a DVAES-enabled device, its OS, firmware, networking, and audio and signaling layers. The Monitoring component could function to monitor device heartbeat signals, device logs, device errors, device CPUs, and device memory and cache allocations. The Configuration component 11216 could function to manage and control device settings, device start-up, and device shut down.

The Device Services component 11210 would typically provide a service interface to a device registry which enables the registration of DVAES-enabled devices within the DVAES architecture. Registration is a process by which information about a specific DVAES-enabled device is collected and stored in the device registry, and the device is issued a DVAES credential that indicates that the device has been registered.

Information collected about each device could include the device's unique ID and device configuration materials, including component versions present on the device, hardware capabilities, and the like. Examples of the type of materials collected are included in the list of device capabilities described elsewhere.

Once information about the device has been collected, it is stored within the device registry. The device registry can be a unique registry dedicated to the management of device information, or it may be a more general service such as a DVAMS registration directory.

After the device has been registered, a DVAES credential is constructed that indicates that a particular device has been registered with a DVAMS. The DVAMS credential may indicate the device's unique ID, that it was registered with a particular DVAMS, and also may indicate an expiration date after which the credential is no longer valid.
---
# US 8,234,119 B2

the device that the component list has changed, and require no longer valid. Other information may also be included in the credential, as desired. The DVAES credential is returned to the VAA as an indication that it has been successfully registered.

Returning now to the description of the elements of the Device Services component 11210, the Device Monitoring component 11214 could function to monitor device heartbeat signals, device and operating system error reporting, and resource utilization, including utilization of CPU and memory. The DVAMS device-monitoring component preferably comprises an instance of a heartbeat service, an SNMP trap sink for error reporting, and an SNMP-based resource monitoring component.

In step 13110, the DVAMS receives the request; the device's unique ID, the VAA's unique ID, and the device's capabilities/configuration materials. In step 13120 the DVAMS makes a determination about where the VAA can be registered. The decision may be made based on a number of factors, including aspects of the device the VAA is running in, details about the owner of the device, or other factors such as performance and the ability of a DVAES to support the particular device or device configuration.

In step 13130 the DVAMS stores the VAA's information in the DVAMS VAA registry. If the VAA was previously registered, the process replaces the contents in the VAA registry with the newly provided contents.

In step 13150 the DVAMS creates a VAA credential. In one embodiment, the VAA credential is a SAML assertion that binds the device's unique ID with the VAA’s unique ID and with the DVAMS that registered it. Note, the VAA's credential may bind the device to another DVAMS. In this instance, a first DVAMS would have registered the VAA, and a second DVAMS would be responsible for future monitoring and control of the VAA. A copy of the credential may be optionally stored in the VAA registry.

In step 13160 the DVAMS makes the VAA credential available to the VAA, either by downloading it to the device, or by publishing the credential to a CDS and informing the device of the location of the credential.

In step 13170, the DVAMS reviews the VAA configuration. Then, in step 13180 the DVAMS determines if the VAA has all required components. If all required components are present in the VAA, the process ends. However, if the result of the check in step 13180 indicates that all required components are not present in the VAA, the method proceeds to step 13185, wherein the DVAMS instructs the device as to the new components it requires. This instruction may be performed by downloading required components directly into the VAA, or by providing to the VAA a list of the required components, or by other means.

The service interface provides the capability to "register" a VAA. Registration is a process by which information about a specific VAA and its underlying device is collected and stored in the VAA registry, and the VAA is issued a DVAES credential that indicates that the VAA has been registered. Information collected about each VAA includes the VAA's unique ID, VAA and device configuration materials, including component versions present on the device, hardware capabilities, and the like. Examples of the type of materials collected are included in the list of device capabilities described elsewhere.

Once information about the VAA has been collected, it is stored within the VAA registry. The VAA registry can be a unique registry dedicated to the management of VAA information, or it may be a more general service such as a DVAMS registration directory.

After the VAA has been registered, a DVAES credential is constructed that indicates that a particular VAA has been registered with a DVAMS. The DVAMS credential indicates the device's unique ID, the VAA unique ID, and that the VAA was registered with a particular DVAMS. The credential may also indicate an expiration date, after which the credential is no longer valid.
---
For instance, based on the analysis of collected information, the DVAMS may generate a new ASR grammar to correct speech recognition failures for a particular user. The DVAMS would then associate the newly generated ASR grammar with a user's preferences so as to correct ASR deficiencies in all newly rendered VA components. The DVAMS might also cause previously rendered VAs to be re-rendered to incorporate the newly generated ASR grammar.

In other embodiments, the DVAMS may have a deployment service that is responsible for deploying VAAs to DVAES-enabled devices, and also possibly VAs to a VASS. The deployment of VAAs could be triggered when a user registers with the system, when a DVAES-enabled device registers, or by a deployment specification identifying a required VAA. Upon the occurrence of a triggering event, the DVAMS deployment service would begin deployment by distributing VAA components and VAA configuration materials to DVAES-enabled devices. The VAA components may initially be stored in a DVAMS storage area such as a registry.

The DVAMS may use the above-mentioned distribution service for deploying the VAA components and VAA configuration materials on DVAES-enabled devices. First, the DVAMS would create and provide a deployment specification to the distribution service. The deployment specification for a VAA may include information about the VDAE, the location of a CDS, a deployment model (pull/push), a list of VAA components that need to be deployed, and other DVAES specific deployment considerations (for instance, the component Packing and Unpacking modes supported by the DVAES OS).

The above examples are merely a few of the ways that the DVAMS can use collected information to improve the processing and performance of a DVAES.

Returning now to a description of the elements of the DVAMS, the VA Services component 11230 could include, among other elements, a VA Distribution and Activation component 11232, a VA Cache Content Manager 11234, a VA Monitoring component 11236, and a VA Configuration component 11238. The VA Distribution and Activation component could function to control rendering, activation, deactivation, and registration of VAs. The VA Cache Content Manager would function to organize content for caching. The caching could be based on various system events. The VA Monitoring component could function to monitor and log user usage for billing, VA heartbeat signals, and/or VA application logs. The VA Configuration component would function to control VA permissions, VA privileges, and default behavior. Some of these items would be controlled or configured based on individual user's characteristics, their usage patterns, and their stated preferences.

The VASS Services component 11240 could include, among other elements, a System Data Services component 11242, a VASS Monitoring component 11244, and a VASS Configuration component 11246. The System Data Services component could provide a VASS with access to DVAMS data (e.g., logs, user billing information, Class of Service, user characteristics, etc.). The VASS Monitoring component could operate to monitor VASS heartbeat signals, VASS errors, VASS logs, traffic, server load, CPU, and memory usages. The VASS Configuration component could operate to control various VASS parameters and data access locations.

In alternate embodiments, the DVAMS could be configured such that the VA deployment and activation component 11232, the VAA registration, activation and deactivation component 11222, and possibly the VASS configuration component 11246, are all organized under a consolidated DVAMS distribution service. The DVAMS distribution service would be responsible for moving the VA components and the VAA components to target locations.

A deployment specification would inform the distribution service to either move VA and/or VAA content to the CDS, or to move the content to a DVAES enabled device, or a combination of the above. The distribution service could process the move instruction by physically moving the components to the target destinations in a push model, or by instructing the targets to refresh themselves from a storage location.
---
# US 8,234,119 B2

well on large grammar recognitions. The analytics might determine that the device is used in an environment that has very poor background noise, or that the user is saying a phrase that is not supported by the grammar etc. Based on such results, the Analytics engine will take corrective steps to personalize the VA or the VAA to resolve such issues. These steps taken to resolve any detected problems could include a change in a component of the VAA, such as an acoustic model of an ASR engine, an alteration to a grammar or audio resource VA component, a change in the order of VA components that are performed, an addition of more error recovery and management features to VA components, or a variety of other steps.

The analytics engine could also operate to render highly personalized VA components in a more proactive manner to improve user performance. The analytics engine could decide that the user's skill level has changed based on observing the user's usage pattern. As a result, the analytics engine may determine that the user should use a more intuitive and streamlined user interface, instead of a verbose interface. The engine could also change size of the cache of the VAA based on how the rest of the resources on a device are utilizing the memory.

Also, the analytics process may initiate content distribution to the device proactively to eliminate latency. For instance, the analytics engine may determine that a user accesses certain types of content at approximately the same times each day. For instance, the user may access sports team scores or news headlines at approximately the same time each day. In that instance, the analytics engine will ensure that the desired content is proactively cached on the user device in advance of the time that the user would typically access the data, which should make the delivery of the information to the user more rapid.

Having now described the major elements of a DVAES embodying the invention, the discussion will now turn to how the various described elements can be organized and configured to efficiently provide services to users. The first concept to introduce is a Virtual Distributed Application Environment (VDAE). A VDAE is essentially a logical grouping of:

1. A set of users, or a plurality of groups of users; or
2. A set of DVEAS-enabled equipment; or
3. A set of DVAES-enabled equipment and/or VASSs and/or CDSs; or
4. A grouping of any combination of the above-mentioned elements.

The purpose of creating a VDAE is to provide a logical connection between VDAES users and elements to facilitate the management of the users and elements. The best way to illustrate the benefits of creating VDAEs is to provide some specific examples. In a first example, assume that multiple employees of a large corporation are provided with various defined services of a DVAMS as part of their job with the corporation. Assume that the DVAMS services are provided from Provider X. This would mean that each employee would have one or more VAAs associated with Provider X, and that those VAAs could be resident on devices located in their offices, in their homes, and possibly also on some mobile computing devices.

Each of these VAAs would have VAs that provide the employees with services related to their employment with the corporation. Also assume that some of those employees have separately obtained additional DVAMS services for their personal use, and that these personal use services are obtained from Provider Y. This would mean that the employees would also have additional VAAs associated with Provider Y that are also resident on devices located in their offices, in their homes, and possibly also on some mobile computing devices.
---
# US 8,234,119 B2

The allocation is performed by a DVAMS as described below. Each VA to be deployed is allocated in this manner: Once deployed, a VASS allocated to the VDAE “renders” the VA, producing a version of the VA components customized to operate within the constraints of each allocated VAA (and thus the devices that the VAAs are associated with). User associations within each VDAE may provide further information that is used to customize each VA with personalization information associated with a specific user or group of users.

A VDAE comprises associations between at least one DVAES-enabled device, at least one VASS, and at least one user. FIG. 15a shows one exemplary configuration, where a first VDAE comprises Device 15110 and VASS 15130 (user and VAs not shown). FIG. 15b shows an alternative exemplary configuration, where second VDAE comprises Device 15110, Device 15120, and VASS 15130.

As noted above, a VDAE is deployed by translating a VDAE specification into a deployment specification. The resulting deployment specification names the VAs to be deployed to specific devices for use of specific users. For example, if a VDAE associates a first user and a second user with a first device, and further associates a first VA with said first user; and second and third VAs with the second user, and determines a first VAA is present on the first device, and a second VAA is present on a second device, a deployment specification that requires: 1. The first VA should be rendered for first user considering the environment of the first VAA and the first device; 2. The second and third VAs to be rendered for second user should consider the environment of the second VAA and the second device; 3. The first VA components are distributed to the first VAA; and 4. The second and third VA components are distributed to the second VAA.

A DVAMS can use the VDAEs to help update or upgrade system components. For instance, let's assume that a VDAE logically associates all users of a particular VA. And let's assume that a Voice dialing grammar in that VA must be changed. In order to make this change, the VA must be re-rendered to all of the users who make use of the VA. These re-rendered VA components must then be propagated to all affected DVAES-enabled devices.

A VDAE may be used in several ways. In one usage, a VDAE may be used to represent a group of users of a specific device (e.g. a premise device). The VDAE represents the set of users, VAAs, and VAs that are assigned to a particular premise device. In another usage, a VDAE may represent the set of users, devices, and Voice applications that are managed by an operator. In another usage, a VDAE could represent a social group, a workgroup at an office, members of an affinity group, members of a loyalty program (like a frequent flyer program), or members of a group that have signed up for a specific voice service.

VDAEs may be nested. Thus, a first VDAE may encompass or include a plurality of subordinate VDAEs. For example, a first VDAE may represent a user's home. Multiple subordinate VDAEs might represent each family member in the home.
---
# US 8,234,119 B2

fication of a change in required components on a device, or formed upon the basis of aspects of the DVAES architecture when a device is determined to require adjustments in its configuration based upon performance, network topology changes, etc. In other instances, the DVAMS may have completed an analysis of allocation models, configuration specifications, device performance reports, device capability information, or other materials and concluded that a change in a device's configuration materials is necessary.

In step 14120, the DVAMS generates the updated configuration materials. Next, in a first embodiment, in step 14130, the DVAMS pushes the updated configuration materials to the CDS. In this first embodiment, the method would then proceed directly to step 14170, where the DVAMS would inform the cache manager on the VAA or device, via a communication protocol, to refresh the cache holding the configuration materials. The DVAMS may provide the destination for the refresh i.e. the CDS. Alternatively, the cache manager may know to go to the CDS based on update and refresh rules.

Thus, the communication protocol between the DVAMS and the VAA/device may be specific, or it may be a general request to a cache manager to obtain a non-cached version of the content.

In an alternate embodiment of the method, once the DVAMS has generated the new configuration materials, in step 14140, the updated materials are cached somewhere on the network. Then, in step 14150 the DVAMS informs the CDS via a communication protocol that there is new content that needs to be refreshed. Note this request can be a content request made to the CDS specifying delivery of a non-cached copy of the content, or it could be made via a CDS specific protocol/request.

In step 14160 the CDS fetches the content that needs to be refreshed. The content can come either from a cache on the DVAMS, from a VASS, or from other DVAES locations. The content that is typically stored on the CDS is common to groups of VAA. This embodiment would then proceed to step 14170, discussed above, where the cache manager of a VAA or device is instructed to update the cached configuration materials.

A DVAMS can also utilize clustering techniques to cluster VAAs, to thereby provide redundancy, distribute processing loads, and optimize the use of specific system resources. In a first embodiment, VAA services may be provided by a plurality of DVAES-enabled devices, with the dispatch of specific voice sessions to any of a plurality of VAA instances operating on disparate DVAES-enabled devices.

By utilizing the voice session transport mechanisms in this manner, VAA services may be provided by whichever DVAES-enabled device is able to best provide the requested services at a specific point in time. The DVAES-enabled device's dynamic configuration mechanism supports the provisioning of DVAES services using whichever device a user is currently accessing.

In one aspect of the DVAES, a user may be provisioned fully on a first DVAES-enabled device, and may be provided services of said first device using any of a plurality of DVAES-enabled devices that are appropriately associated using one or more clustering or cooperative processing techniques.

Thus, a user may have access to a telephone device connected to a FSX port on a first DVAES-enabled device, and be seamlessly connected over a network to their personalized Voice applications deployed on a second DVAES-enabled device when they pick up the handset of the telephone.

Similarly, a cluster of DVAES-enabled devices may have user identification/authentication materials deployed on each device within the cluster, and may route the user's requests to one or more DVAES-enabled devices in the cluster for fulfillment. Said selection of services, and routing of requests, may be performed by the embodiments.
---
# US 8,234,119 B2

Although the invention has been described with reference to a number of illustrative embodiments thereof, it should be understood that numerous other modifications and embodiments can be devised by those skilled in the art that will fall within the spirit and scope of the principles of this disclosure.

More particularly, reasonable variations and modifications are possible in the component parts and/or arrangements of the subject combination within the scope of the foregoing disclosure, the drawings and the appended claims without departing from the spirit of the invention. In addition to variations and modifications in the component parts and/or arrangements, alternative uses will also be apparent to those skilled in the art.

# What is claimed is:

1. A method of providing speech-enabled interfaces to a user, comprising:
2. 1. receiving, at a management system, a registration request from a first generic voice applications agent that is loaded on a local device, the local device including an audio interface or being coupled to an audio interface;
2. validating that the first generic voice applications agent is authorized to register with the management system;
3. registering the first generic voice applications agent based on the result of the validating step; and
4. providing customization information to the first generic voice applications agent after it has been registered, the customization information allowing the first generic voice applications agent to be customized for a particular user such that the first customized voice applications agent can perform voice applications for the user.

The method of claim 1, further comprising providing configuration information to the first customized voice applications agent after it has been registered.
3. The method of claim 2, wherein the configuration information relates to the user.
4. The method of claim 2, wherein the configuration information relates to capabilities of the local device.
5. The method of claim 4, wherein the configuration information relates to at least one of a processor type and a memory of the local device.
6. The method of claim 4, wherein the configuration information relates to a display of the local device.
7. The method of claim 2, wherein the configuration information relates to a type of data connection that the local device is capable of establishing with a data network.
8. The method of claim 2, wherein the configuration information relates to at least one of a quality and a speed of a data connection that the local device has established with a data network.
9. The method of claim 2, wherein the configuration information relates to features that are available for use by the first customized voice applications agent.
10. The method of claim 8, wherein the configuration information relates to the speech recognition services that are made available to the voice applications agent.