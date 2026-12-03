# Dust: An Elysian Tail — Archipelago Setup Guide
This guide covers installing the DustAET Archipelago world and preparing a patched copy of the game. Keep your original game installation as a backup.
## What you need
- A current `dustaet.apworld` file and `Dust.Rando.zip` from the [DustAET releases](https://github.com/jacobmix/Archipelago/releases?q=dust&expanded=true).
- The latest [Archipelago release](https://github.com/ArchipelagoMW/Archipelago/releases/latest).
- A legitimate, installed copy of **Dust: An Elysian Tail**.
Download `Dust.Rando.zip` and extract it to a working folder. It contains the patching utility, the `dustpatch.xdelta` patch, and the `COPY` folder. Do not use the bundled `Setup.Archipelago.*.exe` installer; install Archipelago from its official releases instead.
## Install the APWorld
1. Install or update Archipelago using the official installer.
2. Double-click `dustaet.apworld` to install it. Use the same DustAET APWorld version that was used to generate your multiworld.
3. Restart the Archipelago Launcher after installing the APWorld.
For the general steps involved in creating or joining a multiworld, see the [Basic Multiworld Setup Guide](/tutorial/Archipelago/setup/en).
## Patch the game
1. Close Dust: An Elysian Tail.
2. Find the game's install folder. On Steam, open **Library**, right-click **Dust: An Elysian Tail**, choose **Properties**, open **Installed Files**, then select **Browse...**.
3. Make a separate copy of the entire game folder. Keep the original folder untouched.
4. From the extracted `Dust.Rando.zip`, run `xdeltaUI/xdeltaUI.exe` (the supplied instructions recommend running it as Administrator).
5. In xdeltaUI, select:
   - **Patch:** `dustpatch.xdelta`
   - **Source File:** the original `DustAET.exe` from the game folder
   - **Output File:** a new executable in your copied game folder, such as `DustAET-AP.exe`
6. In the copied game folder, use the patched executable in place of the copied original executable. Keep the original game folder and original executable unchanged.
7. Copy the **contents** of the extracted `COPY` folder into the copied, patched game folder, merging folders when prompted.
## Start a game
1. Launch the patched game from your copied game folder and start with a **new save file**.
2. Open the in-game settings and set **Randomizer Mode** to **Archipelago**.
3. Before continuing, enter your room's connection details in `data/archipelago_data.txt` inside the copied game folder.
4. Continue playing. The game will connect to the Archipelago room and send/receive checks and items as you play.
To play without a multiworld, select **Built-In** as the Randomizer Mode, choose the settings in-game, and select **Generate Seed** instead.
