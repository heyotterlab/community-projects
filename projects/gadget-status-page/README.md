# Gadget Status Page

> A page on your home network that shows which of your gadgets are up, for anyone starting a HomeLab.

| | |
|---|---|
| **Category** | HomeLab |
| **Status** | Working |
| **Difficulty** | Starter |
| **AI-assisted** | Yes |
| **Author** | [OtterLab](https://github.com/heyotterlab) |
| **License** | MIT |

![A status page listing a router, printer and file storage in green, and a living room TV in red](screenshots/overview.png)

*A test run with stand-in gadgets. We switched the "TV" off to see it turn red.*

## What it does

It checks your router, printer, NAS (a small always-on computer that stores your files) or anything else with an address on your network, and shows green or red for each. No more guessing whether it's the printer or the Wi-Fi. 🖨️

## Built with

- **Hardware:** a computer that stays on. An old laptop, a mini PC or a Raspberry Pi all work. (A Raspberry Pi uses [Docker Engine](https://docs.docker.com/engine/install/) instead of Docker Desktop.)
- **Software:** [Uptime Kuma](https://github.com/louislam/uptime-kuma), a free open source monitoring app, running in [Docker](https://docs.docker.com/get-started/get-docker/), a tool that runs an app in its own tidy box
- **AI assistant:** Claude, for the write-up and the test run

## How to try it

**You'll need:** a computer that stays on, with Docker installed (our [Docker Desktop guide](../../guides/install-docker-desktop.md) walks you through it on Windows, macOS and Linux), and the addresses of two or three gadgets. Your router's app or settings page usually lists them. They look like `192.168.1.20`.

**Start it:**

1. Make a folder called `gadget-status-page` and save [`compose.yaml`](compose.yaml) in it.
2. Open a terminal in that folder and run:

   ```bash
   docker compose up -d
   ```

3. Wait about a minute, then open `http://localhost:3001` on the same computer.
4. When it asks which database to use, choose **SQLite**. It keeps everything in one file.
5. Create your login. Use a new password, not one you use somewhere else.

**Add your gadgets:**

1. Choose **Add New Monitor** and set **Monitor Type** to **Ping**. A ping is a tiny "are you there?" message.
2. Give it a name, put the gadget's address in **Hostname**, and choose **Save**.
3. Do the same for each gadget. Your router is a good first one.

**Make the page:**

1. Choose **Status Pages**, then **New Status Page**. Give it a name and a slug (the last part of its address, like `home`), then choose **Next**.
2. Under **Add a monitor**, pick each gadget, then choose **Save**.
3. Open `http://localhost:3001/status/home`. From another device on your network, use the computer's address instead of `localhost`.

**To stop it,** run `docker compose down` in the same folder. Your settings stay in the `data` folder.

## Good to know

- **Keep it running.** Turn on **Start Docker Desktop when you sign in to your computer** in Docker's settings, and stop the computer from going to sleep.
- **Keep it on your home network.** Don't open it to the internet. Anyone who can reach the status page can read it without logging in.
- **Red doesn't always mean broken.** Some gadgets sleep, and some ignore pings, including many Windows computers.
- **Addresses can change.** If a gadget turns red for no reason, check whether your router gave it a new one. Many routers can reserve an address for a gadget.

## What we learned

- **The first question is about a database.** Uptime Kuma asks before you've even made a login. SQLite is the one to pick for a home setup, because there's nothing else to install.
- **The status page has no login.** That's handy for everyone at home, and it's why we keep it off the internet.

## What we'd love help with

What's the first gadget you'd watch?

## Links and credits

- [Uptime Kuma](https://github.com/louislam/uptime-kuma) by Louis Lam, MIT license. Our `compose.yaml` is based on theirs.

## Safe to share check

Your status page can show device names and addresses. Use made-up names before you share a screenshot.

- [x] No passwords, API keys, tokens, `.env` contents or private keys (including screenshots)
- [x] No home public IP, personal data or private addresses
- [x] We wrote this or have the right to share it, and we've credited others
- [x] OtterLab may show this project in the repo, Discord, website and social posts
