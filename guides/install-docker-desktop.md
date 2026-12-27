# Install Docker Desktop

> How to pick the right installer, choose good settings and check that it works, on Windows, macOS or Linux.

Docker runs an app in a **container**: its own tidy box, with everything the app needs inside. Docker Desktop is the app that sets this up on your computer and gives you a window to manage it.

Checked against Docker's own documentation on December 27, 2026 (Docker Desktop 4.103). Docker changes its screens now and then, so if something looks different, follow the official page linked in each section.

**Jump to:** [Windows](#windows) · [macOS](#macos) · [Linux](#linux) · [Settings](#settings-worth-changing) · [Docker account](#set-up-a-docker-account-optional) · [Check that it works](#check-that-it-works)

## Before you start

- **Cost:** Docker Desktop is free for personal use, education, non-commercial open source projects, and businesses with fewer than 250 employees *and* less than $10 million in yearly revenue. Larger businesses and government bodies need a paid plan. [Docker's terms](https://www.docker.com/legal/docker-subscription-service-agreement/) have the details.
- **Memory:** you need at least 8 GB on Windows, or 4 GB on macOS and Linux.
- **Raspberry Pi, or any Linux computer with an Arm chip:** Docker Desktop doesn't run on these. Install [Docker Engine](https://docs.docker.com/engine/install/) instead. It has no window, but the `docker` commands are the same.

### Which download do I need?

Start at [docker.com/get-started](https://www.docker.com/get-started/) and open the **Download Docker Desktop** menu.

| Your computer | How to check | Choose |
|---|---|---|
| Mac with an Apple chip | Apple menu > **About This Mac** shows **Chip: Apple M1** or later | **Mac – Apple Silicon** |
| Mac with an Intel chip | **About This Mac** shows **Processor: Intel** | **Mac – Intel Chip** |
| Most Windows PCs (Intel or AMD chip) | **Settings** > **System** > **About** > **System type** says **x64-based processor** | **Windows – AMD64** |
| Windows on Arm (Snapdragon and similar) | **System type** says **ARM-based processor** | **Windows – ARM64** (early access) |
| Linux | Run `uname -m`. It should say `x86_64` | **Linux** |

**AMD64 is for Intel chips too.** The name comes from the company that designed it, but nearly every Intel and AMD PC uses it.

## Windows

Official page: [Install Docker Desktop on Windows](https://docs.docker.com/desktop/setup/install/windows-install/)

**You'll need:** Windows 11 version 23H2 or later, or Windows 10 version 22H2, with virtualization turned on. To check, open **Task Manager** > **Performance** > **CPU** and look for **Virtualization: Enabled**. If it's off, you turn it on in your PC's BIOS or UEFI, the settings screen you can open while it starts up.

### Choice 1: who is it for?

| | Per-user installation | All-users installation |
|---|---|---|
| **Best for** | Most people. **Pick this if you're not sure** | A PC where you need Hyper-V or Windows containers |
| **Administrator rights** | Not needed to install or update | Needed to install and update |
| **Engines you can pick** | WSL 2 or Docker VMM | WSL 2, Hyper-V or Docker VMM |
| **Windows containers** | Not available | Available |

To change your mind later, you uninstall Docker Desktop and install it again.

### Choice 2: which engine?

Most containers are built for Linux, so Docker runs a small Linux system in the background. This choice is about what runs it.

| Engine | Pick it when | Good to know |
|---|---|---|
| **WSL 2** | You're not sure. It's the default | Works on Windows Home. Turning WSL on for the first time needs an administrator, once |
| **Docker VMM** | You want lower memory use when idle, or want Docker kept apart from other Linux systems on your PC | Works on Windows Home, but not on ARM64 PCs. Needs a Windows feature called Windows Hypervisor Platform |
| **Hyper-V** | Your workplace or another tool calls for it | All-users only, and not available on Windows Home |

**If you pick Docker VMM:**

- The all-users installer turns on the Windows feature it needs. The per-user installer can't, so first open PowerShell as an administrator, run this, and restart Windows:

  ```powershell
  Enable-WindowsOptionalFeature -Online -FeatureName HypervisorPlatform -All
  ```

- Docker asks before a container can use a folder on your PC. Say yes for your project folder, or add it under **File sharing** in Docker's settings.

You can switch engines later, but your containers and their data don't move with you.

### Choice 3: allow Windows containers? (all-users only)

**Choose No unless you know you need them.** Windows containers run Windows-only server software. Our projects use Linux containers, which work either way.

Choosing Yes also has a security cost: Windows containers run directly on your PC instead of inside the small Linux system, and members of the `docker-users` group could use them to gain administrator rights. They also need Windows Pro or Enterprise, and don't work on ARM64 PCs.

### Install it

1. **Using WSL 2?** Open PowerShell as an administrator and run `wsl --install`. If you already have WSL, run `wsl --update` instead. Restart if Windows asks.
2. Open **Docker Desktop Installer.exe** from your downloads.
3. Pick **per-user** or **all-users**, then your engine. For all-users, answer the Windows containers question too.
4. Follow the installer to the end and choose **Close**. Restart if it asks.
5. Open **Docker Desktop** from the Start menu, read the agreement, and choose **Accept**.
6. Go to [Settings worth changing](#settings-worth-changing).

**All-users with Hyper-V or Windows containers:** if you installed with a different administrator account, add your everyday account to the `docker-users` group. In a terminal opened as an administrator, run `net localgroup docker-users YOUR-USERNAME /add`, then sign out of Windows and back in. Only add people you trust, because the group gives them administrator-level power.

## macOS

Official page: [Install Docker Desktop on Mac](https://docs.docker.com/desktop/setup/install/mac-install/)

**You'll need:** the current version of macOS or one of the two before it.

1. Open **Docker.dmg** from your downloads.
2. Drag the Docker icon onto the **Applications** folder.
3. Open **Docker** from Applications. If macOS asks whether you want to open an app from the internet, check that it says Docker, then choose **Open**.
4. Read the agreement and choose **Accept**. Docker starts with sensible defaults and doesn't ask for your password.
5. Go to [Settings worth changing](#settings-worth-changing).

**Mac settings you might meet:**

- **Virtual Machine Manager** (Settings > General): leave it alone to start with. On Apple Silicon you can try **Docker VMM**, which gives memory back when idle. It runs containers made only for Intel chips slowly.
- **Rosetta** (Settings > General, Apple Silicon only): turn on **Use Rosetta for x86_64/amd64 emulation** if a container made for Intel chips runs slowly. It works with the Apple Virtualization framework, not with Docker VMM.
- **Advanced:** the defaults are fine for our projects. If another tool says it can't find Docker, turn on **Allow the default Docker socket to be used**. This one asks for your password.

## Linux

Official page: [Install Docker Desktop on Linux](https://docs.docker.com/desktop/setup/install/linux/)

**Do you need Docker Desktop?** On Linux you can also install [Docker Engine](https://docs.docker.com/engine/install/) by itself. It's lighter and a good fit for a computer without a screen. Pick Docker Desktop if you'd like a window to click around in.

**You'll need:** an `x86_64` computer with virtualization (KVM) turned on, a desktop such as GNOME or KDE, and one of these:

| System | Versions | Set up Docker's package source | Download |
|---|---|---|---|
| Ubuntu | 24.04 or 26.04 LTS | [Ubuntu, step 1 only](https://docs.docker.com/engine/install/ubuntu/#install-using-the-repository) | [DEB package](https://desktop.docker.com/linux/main/amd64/docker-desktop-amd64.deb) |
| Debian | 12 | [Debian, step 1 only](https://docs.docker.com/engine/install/debian/#install-using-the-repository) | [DEB package](https://desktop.docker.com/linux/main/amd64/docker-desktop-amd64.deb) |
| Fedora | 43 or later | [Fedora, "Set up the repository" only](https://docs.docker.com/engine/install/fedora/#set-up-the-repository) | [RPM package](https://desktop.docker.com/linux/main/amd64/docker-desktop-x86_64.rpm) |

On Red Hat Enterprise Linux, follow [Docker's RHEL page](https://docs.docker.com/desktop/setup/install/linux/rhel/), which has extra steps.

1. **Check virtualization.** Run `ls -al /dev/kvm`. If the file is there, give yourself access, then sign out and back in:

   ```bash
   sudo usermod -aG kvm $USER
   ```

   If it isn't there, turn on virtualization in your computer's BIOS or UEFI.

2. **Set up Docker's package source** with the link in the table. Stop after that step.
3. **Download the package** from the table, and open a terminal in your downloads folder.
4. **Install it.**

   On Ubuntu or Debian:

   ```bash
   sudo apt-get update
   sudo apt-get install ./docker-desktop-amd64.deb
   ```

   A note at the end that says "Download is performed unsandboxed as root" is safe to ignore.

   On Fedora:

   ```bash
   sudo dnf install ./docker-desktop-x86_64.rpm
   ```

5. **Start it.** Open Docker Desktop from your apps, or run `systemctl --user start docker-desktop`. Read the agreement and choose **Accept**.
6. Go to [Settings worth changing](#settings-worth-changing).

**Linux things to know:**

- **Missing tray icon on GNOME?** Install the [AppIndicator extension](https://extensions.gnome.org/extension/615/appindicator-support/).
- **Already using Docker Engine?** Docker Desktop keeps its own separate containers. Both can want the same port, so stop Docker Engine while you use Docker Desktop: `sudo systemctl stop docker docker.socket containerd`.
- **Updates are by hand.** Docker Desktop tells you when there's a new version. Download the new package and run the install command again.

## Settings worth changing

Open **Settings** from the left side of the Docker Desktop window. These are the same on Windows, macOS and Linux unless we say otherwise.

| Setting | Where | What we suggest |
|---|---|---|
| **Start Docker Desktop when you sign in to your computer** | General | **On** if you're running something all the time, like the [Gadget Status Page](../projects/gadget-status-page/README.md). It's off by default |
| **Send usage statistics** | General | Your choice. It's on by default |
| **Memory limit** | VM resources | Leave it. Docker may use up to half your memory. Lower it if your computer feels slow. With WSL 2, Windows manages this instead and you won't see it here |
| **Resource saver** | VM resources | Leave it on. It only rests when no containers are running |
| **Expose daemon on tcp://localhost:2375 without TLS** (Hyper-V only) | General | **Leave it off.** It can let other people run code on your PC |

**Running something all day?** Docker stops when your computer sleeps, so change your power settings to keep it awake while it's plugged in. Docker Desktop also waits until you sign in after a restart.

## Set up a Docker account (optional)

You don't need an account for our projects. A free one lets you download more often (200 downloads every six hours instead of 100) and keep your own images on Docker Hub, Docker's online library.

1. Go to the [Docker sign-up page](https://app.docker.com/signup/) and choose **Personal**. You can use an email address, Google or GitHub.
2. Pick a username, called your **Docker ID**. It's permanent, so choose one you're happy for others to see.
3. If you signed up by email, enter the six-digit code Docker sends you.
4. In Docker Desktop, choose **Sign in** at the top right and finish in your browser.

**On Linux, do this before you sign in.** Docker keeps your sign-in in a password store called `pass`, which needs a key first:

1. Install `pass` if you don't have it: `sudo apt-get install pass` or `sudo dnf install pass`.
2. Run `gpg --generate-key`, then enter your name, your email address and a password for the key.
3. Copy the long ID it shows under `pub`, and run `pass init YOUR-KEY-ID`.

## Check that it works

Open a new terminal (PowerShell on Windows) and run these one at a time:

```bash
docker --version
docker compose version
docker run --rm hello-world
```

The last one downloads a tiny test container. If you see **Hello from Docker!**, you're ready. 🦦

**If it doesn't work:**

- **"Cannot connect to the Docker daemon":** Docker Desktop isn't running yet. Open it and wait for it to finish starting.
- **"docker" isn't found:** close the terminal and open a new one.
- **Anything about virtualization or WSL:** Docker's [troubleshooting page](https://docs.docker.com/desktop/troubleshoot-and-support/troubleshoot/topics/) covers the common ones.
- **Still stuck?** Ask in `#ask-for-help` on [Discord](https://discord.gg/nRgB8ARJ66). Remove usernames and addresses from screenshots first.

**Next:** try the [Gadget Status Page](../projects/gadget-status-page/README.md).

---

Written by OtterLab with an AI assistant (Claude), from [Docker's documentation](https://docs.docker.com/desktop/). Docker and Docker Desktop are trademarks of Docker, Inc., and OtterLab isn't affiliated with them. License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
