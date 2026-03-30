# ScriptVault

ScriptVault is a command-line snippet manager designed for developers who constantly lose track of useful one-liners, regex patterns, or terminal commands. Instead of searching through bash history or cluttered text files, users can save commands with custom tags and descriptive aliases. The tool uses a local JSON flat file to store the snippets, allowing users to quickly search, copy to their clipboard, or execute saved scripts directly from the terminal. It includes features to list all stored commands, filter them by specific tags, and delete obsolete entries, making it an essential utility for maintaining a personal library of productivity-boosting commands.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Modules](#modules)
- [Future Work](#future-work)
- [License](#license)

## Installation

```bash
git clone <repo-url>
cd scriptvault
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Run the main entry point to start ScriptVault.

## Project Structure

```
├── cli.py
├── storage.py
├── manager.py
├── utils.py
├── models.py
├── requirements.txt
└── README.md
```

## Modules

- **entry_point**: Core module for entry_point functionality.
- **persistence**: Core module for persistence functionality.
- **core**: Core module for core functionality.
- **utilities**: Core module for utilities functionality.

## Future Work

- [ ] Add comprehensive test suite
- [ ] Implement CI/CD pipeline
- [ ] Add Docker support
- [ ] Improve error handling and edge cases
- [ ] Add configuration documentation
- [ ] Performance optimization

## License

This project is licensed under the MIT License.
