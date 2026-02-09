# Bash Setup

macOS ships with an old Bash (3.2) due to licensing. Install a current version:

```bash
brew install bash
```

Add it as a login shell:

```bash
sudo sh -c 'echo /opt/homebrew/bin/bash >> /etc/shells'
chsh -s /opt/homebrew/bin/bash
```

Restart your terminal. Confirm:

```bash
echo $BASH_VERSION
```
