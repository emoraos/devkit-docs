# Build and share a demo

Start with the [Blank Demo template](https://github.com/emoraos/devkit-example-blank). Its waveform page lets you test installation, launch and exit without hardware.

## Try an offline package

Get a platform-specific `*-offline.zip` from the [Blank Demo release](https://github.com/emoraos/devkit-example-blank/releases/tag/v0.1.1). Choose a filename ending in `windows-x86_64-offline.zip` on Windows or `linux-x86_64-offline.zip` on Ubuntu.

In EmoraOS Dev Kit Manager, choose Examples → Add → Local release ZIP. Select the ZIP, confirm its source and open the demo. Move the frequency slider and check the waveform. Use the demo’s exit button to stop its process.

## Adapt the template

1. Create your own repository from the template. Set a distinct ID, name and version in `app.json`. Keep the ID stable across updates.
2. Edit the page or Python code and include new files in the package manifest. Run `python launch.py` to try the app. Commit the changes so the packager can read them.
3. In your template repository root, run the commands below. Share the `*-offline.zip` from `dist` that matches the recipient’s platform. Check it on a second computer using the steps above.

```bash
python -m unittest discover -s tests -v
python tools/package.py --output dist
```

Generic demos run as `standalone`. For device access, load the appropriate [viewer or operator file](../manager/services.md) on the user’s computer. Keep these files out of the distribution.

For online updates, follow the [distribution guide](https://github.com/emoraos/devkit-example-blank/blob/v0.1.1/docs/distribution.md) and share the repository URL. Users can check for updates on the [demo details page](../manager/gui.md).

---

Handbook 1.0 · 2026-12-15 · JBY
