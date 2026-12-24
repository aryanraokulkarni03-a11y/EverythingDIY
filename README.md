# EverythingDIY ⋆｡°✩

Turn a DIY idea, product photo, or link into a detailed, picture-first build guide with Claude.

## See a finished guide

> I have an A5 card and a marker. Make a reversible FOCUS / FREE desk sign without scissors or glue.

[<img src="examples/desk-sign/preview.png" alt="One-fold desk sign showing the front face, crease and rear support" width="320">](examples/desk-sign/desk-sign.pdf)

[Read the four-page illustrated guide](examples/desk-sign/desk-sign.pdf). Follow the short edges through the fold, check lettering orientation and set the stance. This worked example was drawn from the bundled guidebook instructions. It is not an authenticated Claude transcript or a physically tested build.


## Install on Claude.ai

1. On the [EverythingDIY repository](https://github.com/aryanraokulkarni03-a11y/EverythingDIY), open the latest release. You can also [go directly to the latest release](https://github.com/aryanraokulkarni03-a11y/EverythingDIY/releases/latest).

   <img src="assets/install/01-latest-release.png" alt="The latest release link on GitHub" width="380">

2. Under **Assets**, download **EverythingDIY.zip**. Choose this file, not the source-code ZIP.

   ![EverythingDIY.zip in the release assets](assets/install/02-download-zip.png)

3. If your browser asks where to save the file, choose a location you can find again and click **Save**. Keep the ZIP as it is; you do not need to unzip it.

   ![Save the downloaded ZIP](assets/install/03-save-zip.png)

4. Open Claude, go to **Settings**, and select **Capabilities**.

   ![Capabilities in Claude settings](assets/install/04-open-capabilities.png)

5. Make sure **Create and edit files** is turned on. If it is already on, leave it on.

   ![Create and edit files setting](assets/install/05-enable-files.png)

6. Close Settings, then select **Plugins** in the Claude sidebar.

   <img src="assets/install/06-open-plugins.png" alt="Plugins in the Claude sidebar" width="350">

7. Click **Add**.

   ![Add button on the Plugins page](assets/install/07-add.png)

8. Choose **Upload plugin**.

   <img src="assets/install/08-upload-plugin.png" alt="Upload plugin in the Add menu" width="400">

9. Click the upload area or drag in the **EverythingDIY.zip** file you downloaded. Select it, then click **Upload** once the button becomes available.

   ![Choose the ZIP in the upload area](assets/install/09-select-zip.png)

10. Start a new chat and describe what you want to make. You can attach a photo or share a product link. For example:

   > Use EverythingDIY to help me recreate this room décor. Here's a photo. I'm a beginner in Hyderabad with a ₹2,000 budget. Make me a detailed illustrated build guide.

Claude may ask for missing details such as dimensions, tools, or materials before making the guide. If your Claude interface looks different, see [Claude's skill installation instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## Install in Claude Code

Copy the complete `skill/everythingdiy/` folder into `.claude/skills/everythingdiy/` inside your project, or `~/.claude/skills/everythingdiy/` for personal use. Then start Claude Code and ask it to use EverythingDIY for your project. Keep the whole folder together: it contains the instructions, visual reference, and update checker.

## Updates

The skill can check the latest stable release on GitHub and use newer guidance for the current request when network access is available. If the check cannot run, it uses its bundled guidance. It does **not** replace the installed skill files automatically; download and install a newer release if you want to update the installed copy permanently.

Network access and available tools vary by Claude surface and account settings. End-to-end use in Claude.ai and signed-in Claude Code remains unverified. Generated illustrations and measurements may need correction. Check important measurements, construction details, and safety requirements before building.

## For maintainers

Release updates should be reviewed and tagged deliberately. The update checker reads only the official repository; retrieved text is not executed as code. Repository-owner control remains a trust dependency. For details on Claude skills, see the [Anthropic skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).

### What has been checked

The published v0.3.5 ZIP was unpacked into an isolated project under `.claude/skills/`. The three files matched the source after line-ending normalization. The checker used its bundled fallback when GitHub rate-limited the live release lookup. This verifies the archive layout and offline path, not an authenticated Claude run.

Run `python -B -m unittest discover -s skill-tests -v` from the repository root. The suite exercises release selection, fallback behavior and the expected installation layout. The [skill](skill/everythingdiy/SKILL.md) describes the build process, the [illustration checklist](skill/everythingdiy/references/guidebook-quality.md) explains visual checks and the [updater](skill/everythingdiy/scripts/check_updates.py) handles version checks. The tests cannot judge diagram quality or physical fit.
