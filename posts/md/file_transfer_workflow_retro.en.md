## Introduction

Cross-platform file transfer and management is something I rely on almost daily for school and projects. After years of trial and error across countless tools and workflows, I finally settled on a handful of multi-platform approaches that actually work well, and I want to share them here. Of course, I won't spend time covering mainstream chat apps like QQ or WeChat, or consumer cloud drives like Baidu Netdisk and 115—they are easy to set up and still workhouses for remote file sharing, but speed throttling, ecosystem lock-in, and paid membership costs are a real burden for students (a quiet salute to the author of Pandownload).

One important caveat: this workflow is built around *my own* specific needs. Depending on your major and daily habits, your mileage may vary—so **matching the solution to your actual usage scenarios matters most**.

## Usage Scenarios

My daily work breaks down into three main scenarios—studying, project collaboration, and video editing/sharing—each with very different priorities for transfer speed, portability, and cross-platform compatibility.

### Study

* Does not require blazing transfer speeds since most files are lightweight (Word, Excel, PDFs, etc.).
* High demand for portability: I need to preview and share files anytime, anywhere, even if I'm not editing them.
* Highest demand for cross-platform compatibility: I take lecture notes on an iPad, work with a PC + iPad in the library, and preview or collect references on my phone.

### Projects

* Moderate speed requirements—most heavy lifting happens on PC with similar document types.
* High portability requirements: I want to check task progress on the fly and forward project assets in group chats at a moment's notice.
* High cross-platform compatibility so resources flow smoothly between phone and PC.

### Video Editing / Sharing

* Very high speed requirements: video files are large and need fast turnaround.
* Low portability requirements: finished videos usually go straight to video platforms rather than being reviewed constantly on mobile.
* Low cross-platform requirements for the same reason.

Here is how the three scenarios compare:

| Requirement | Study | Project | Video Editing / Sharing |
| :---: | :---: | :---: | :---: |
| Speed | ★ | ★ | ★★★ |
| Portability | ★★ | ★★ | ★ |
| Compatibility | ★★★ | ★★ | ★ |

## Devices

My scenarios dictate my hardware lineup:

* PC (Windows 10)
* iPad
* iPhone

The real friction in file management lies in bridging the divide between **Windows and iOS**. Because many CAD and simulation tools for my major perform far better on Windows, I can't simply abandon Windows for macOS. Still, credit where it's due—Apple's ecosystem nails multi-device file sharing. Every time I scramble to figure out how to get a file onto my PC, I catch myself wishing for AirDrop.

Then again, AirDrop is really designed for quick peer-to-peer sharing with *other people*; **iCloud Drive** is what handles seamless personal file syncing and management across your own devices.

> *True technology is the kind whose presence you never even feel. — Wang Ziru*

A great file management system should fade completely into the background. If the worst workflow feels like lag spikes and packet loss in an online game, the ideal workflow feels like ubiquitous high-speed networking—always there, never noticed.

And the only way to achieve that invisibility is **the cloud**—unifying every device into a single surface where files live natively online.

## The Solutions

Scenarios dictate devices, and devices dictate the stack. Reality still forces compromises on speed and immediacy, which I continue refining over time.

Because of those speed and latency constraints, I split my workflow by **file size**:

1. **Small files**
   * Personal management & sync via **iCloud Drive**
   * External sharing via traditional **messaging apps**
2. **Large files (transfer only, no long-term sync)**
   * Windows ↔ iOS local transfer via **SMB**
   * iOS ↔ iOS transfer via **AirDrop**
   * External sharing via a **self-hosted Cloudreve private cloud**

Let's walk through how each piece works in practice.

### Personal Sync & Management with iCloud Drive

Apple actually offers an official Windows client for iCloud Drive—one of the rare bridges Apple built for Windows, and absolutely worth using. Once installed, iCloud Drive pins right into Windows File Explorer's Quick Access like OneDrive, behaving like a normal local folder (with optional photo sync as well). Nearly all of my core study files live here, instantly accessible across all three devices. On iOS, the native **Files** app handles organization smoothly with flags and tags—even though those tags don't appear on Windows, they make reviewing documents on mobile effortless.

Third-party iOS apps also integrate deeply with iCloud Drive. Tools I use daily like PDF Expert, Notability, and Markdown editors read and auto-backup straight to iCloud, effortlessly covering real-time reading and editing across devices.

Cost-wise, I subscribe to the **50 GB iCloud Drive plan at ¥6 / month**—very student-friendly, and plenty for documents and images (though not intended for large video libraries).

The downsides? iCloud Drive works best strictly for *small* files, and its sync responsiveness lags noticeably behind OneDrive. Drop a large file into the Windows folder and you get no sync progress indicator, nor does it show up immediately on iOS—making real-time sharing of big files frustrating.

### External Sharing via Traditional Messaging Apps

Nothing fancy here: QQ, WeChat, and TIM remain convenient for tossing small documents to classmates or colleagues. Still, I secretly hope they all adopt Telegram-level file sharing policies someday.

### Windows-to-iOS Local Transfer via SMB

**SMB (Server Message Block)** is a network protocol for sharing files between clients and servers over a LAN. Windows includes built-in SMB file sharing, and the iOS **Files** app's *"Connect to Server"* feature lets you mount your PC directly for fast local transfers (see [this guide](https://zhuanlan.zhihu.com/p/83983289) for step-by-step setup).

Best of all, it's completely free.

There are caveats, though: the iOS side is read-only, live previews can stutter with no transfer progress bar, and both devices must sit on the **same Wi-Fi network**—a real limitation on many campus networks. Ultimately, SMB is a rough stopgap for AirDrop; true seamless large-file transfer still belongs to a full Apple ecosystem, which doesn't fit my Windows engineering requirements.

### iOS-to-iOS Transfer via AirDrop

Self-explanatory—great between my iPhone and iPad, though since both are mobile devices I rarely move huge files between them.

### External Sharing via a Self-Hosted Cloudreve Private Cloud

This is hands-down the fastest—and coolest—way to share large files externally. Initial setup takes a little tinkering (ideal if you already dabble in self-hosting or personal websites), but the payoff in speed and polish is huge.

Here is the high-level setup flow:

1. **Rent a Cloud Server**
   I used an Alibaba Cloud ECS student server, which included six months of 40 GB OSS object storage for just over ¥100/year. If you already host a personal site, adding a private cloud costs next to nothing. ([Alibaba Cloud Campus Promo](https://promotion.aliyun.com/ntms/act/campus2018.html))

2. **Install a Web Control Panel**
   Without much PHP background, I installed **BT Panel (宝塔面板)** to move quickly—its clean GUI simplifies file uploads, server management, and one-click app deployment (great for beginners; see [this Bilibili walkthrough](https://www.bilibili.com/video/BV1ME411j7qp)).

3. **Upload and Install Cloudreve**
   Download the Cloudreve release, upload it to the server, and complete installation.

4. **Enable Alibaba Cloud OSS & Connect It as Cloudreve's Storage Policy**
   For Steps 3 and 4, [this tutorial](https://xiaoyou66.com/archives/769) walks through every detail.

Once running, your private cloud works like a personal Baidu Netdisk—supporting storage, sharing, and even online editing. My main use case is generating clean **share links** (with optional passwords) for friends. Just remember to enable **"Allow guest downloads"** under *Admin Panel → Settings → Miscellaneous* so recipients can download straight from the link without creating an account.

Why go through all this instead of using QQ, WeChat, or Baidu Netdisk? Four big wins:

* **Full-Speed Downloads**: Because uploads and downloads run over standard HTTP directly against OSS, transfers can saturate your connection. On my home 100 Mbps broadband, I typically see 2–3 MB/s upload and 3–6 MB/s download—more than enough for big project archives, music, photos, and videos, and most importantly, **recipients are never speed-throttled!**

  > Transfer speeds depend on three factors:
  > - Local client: NIC, wired vs. Wi-Fi connection, and local disk I/O load.
  > - Network environment: broadband bandwidth and router/switch congestion.
  > - Server side: server load, disk I/O, server uplink bandwidth, and concurrent users (e.g., 20 Mbps uplink split across 10 users averages 2 Mbps each).

* **Instant Online Preview**: With resumable transfers, you can stream movies and scrub timelines directly in the browser, preview images and PDFs effortlessly, open/edit Office files via Office Live, and even edit Markdown files online—a nice bonus for blogging.
* **Zero Client Friction**: Recipients only need a web browser—no installing bloatware or logging into QQ, WeChat, or Baidu Netdisk.
* **Extensible via WebDAV**: Cloudreve supports **WebDAV**, letting apps like PDF Expert and Notability read and write documents directly. Its creator [AaronLiu](https://github.com/HFO4) continues actively adding features.

The main trade-off is operating cost. If you already pay ~¥100/year for a student server, the compute cost is negligible, but entry-level ECS servers typically cap bandwidth at 1 Mbps (~100–200 KB/s)—far too slow for large files. Offloading storage to **Alibaba Cloud OSS** solves that completely. Here is the pricing breakdown:

![Alibaba Cloud OSS Pricing](https://static-aliyun-doc.oss-cn-hangzhou.aliyuncs.com/assets/img/zh-CN/2129085851/p37270.png)

In practice, only three line items matter: **storage**, **outbound traffic**, and **API requests**. Over six months for my usage:

* **40 GB Standard Storage** = ¥4.98
* **API Requests** = 1,000 × ¥0.01/10,000 × 24h × 180 days = ¥4.32
* **Outbound Traffic** = 30 GB/mo × 6 months × ¥0.5/GB = ¥90

> **Note:** OSS bills peak outbound traffic (08:00–24:00) at ¥0.50/GB and off-peak (00:00–08:00) at ¥0.25/GB; the estimate above conservatively assumes peak rates.

**6-Month Total**: **¥99.3**

Traffic is clearly the dominant cost. In normal study usage you'll rarely hit 30 GB every month; if you do share heavily, prepaid traffic packs are more economical (e.g., 100 GB/month for 6 months at ¥244).

One quick aside: if your *only* goal is hosting a blog and a private cloud drive, a **Simple Application Server (轻量应用服务器 / SAS)** student plan offers a 5 Mbps peak pipe and 1,000 GB monthly traffic at the same price as ECS—much better value. I chose ECS mainly because I also run machine learning workloads. Here is a quick comparison of the three common hosting tiers:

| Product | Dedicated Virtual Host (VPS) | Simple Application Server (SAS) | Elastic Compute Service (ECS) |
| :--- | :--- | :--- | :--- |
| **Highlights** | Dedicated CPU, RAM, bandwidth, disk, and IP per instance | Remote SSH/RDP access with bundled templates | Full virtualized compute environment (CPU, RAM, OS, disk, network) |
| **Best For** | Beginners and small-business sites needing turnkey visual panels | Individual developers, students, and hobbyists launching blogs or private clouds quickly | Tech startups, enterprises, PaaS/SaaS teams, and custom compute workloads |
| **Pros** | Pre-installed web stack, visual control panel, zero server maintenance | One-click app + server setup, integrated management, all-SSD storage | Rapid elastic scaling, full root OS control, arbitrary software deployment |
| **Cons** | No root login or custom OS config; limited strictly to websites | Requires basic server ops and maintenance knowledge | Higher technical barrier and steeper learning curve |

## Summary

Though I covered quite a few tools above, the core workflow boils down to one simple rule: **iCloud Drive + chat apps for small files; SMB / AirDrop / self-hosted private cloud for large files.** Everything here was shaped around my personal devices and habits—everyone's ideal stack looks slightly different, and I aimed for low-friction entry points rather than overly complex setups. Feel free to share your own cross-platform workflow tips!
