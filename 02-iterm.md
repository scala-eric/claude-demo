# iTerm2 Setup

## Install

```bash
brew install --cask iterm2
```

## Shell Integration

Install the [iTerm2 shell integration](https://iterm2.com/documentation-shell-integration.html) utilities:

```bash
curl -L https://iterm2.com/shell_integration/install_shell_integration.sh | bash
```

This gives you `it2copy`, `it2dl`, `it2ul`, `imgcat`, and other useful commands.

## Python API

The `it2api` tool provides programmatic control over iTerm2 (windows, sessions, profiles, etc.). It requires the `iterm2` Python package:

```bash
python3 -m pip install iterm2
```

You also need to enable the Python API in iTerm2:

1. Open iTerm2 Preferences (`Cmd + ,`)
2. Go to **General > Magic**
3. Check **Enable Python API**

## Retain Working Directory for New Tabs and Splits

By default, new tabs and split panes open in your home directory. You can change this so they inherit the current session's working directory instead.

1. Open iTerm2 Preferences (`Cmd + ,`)
2. Go to **Profiles > General > Working Directory**
3. Select **Reuse previous session's directory**

This requires shell integration (see above) so that iTerm2 knows your current directory.
