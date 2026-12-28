Home Media Server

A Home Assistant add-on based on ReadyMedia (MiniDLNA) that allows you to share photos and videos stored on your Home Assistant system with DLNA-compatible devices, including Smart TVs.

Installation

1. Open Home Assistant.
2. Go to **Settings → Add-ons → Add-on Store**.
3. Open the menu in the top-right corner and select **Repositories**.
4. Add this repository:

   `https://github.com/akand07/home-media-server`

5. Find **Home Media Server** in the Add-on Store.
6. Install the add-on and configure your media folders.

Features

- DLNA media server using ReadyMedia (MiniDLNA).
- Photo and video sharing.
- Configurable media folders.
- Automatic media library updates.
- Read-only access to shared media.
- Customizable DLNA server name.

Configuration

Configure the media folders and server options directly from the Home Assistant add-on configuration page.

Security

The server uses read-only access to media folders. DLNA discovery and streaming are intended for local network use. Do not expose the DLNA service to the Internet.
