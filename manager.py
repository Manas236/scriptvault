import json
import os
import shutil
import subprocess

class ScriptManager:
    def __init__(self, storage_path="~/.scriptvault.json"):
        self.storage_path = os.path.expanduser(storage_path)
        self._ensure_storage()

    def _ensure_storage(self):
        if not os.path.exists(self.storage_path):
            with open(self.storage_path, 'w') as f:
                json.dump({}, f)

    def _load(self):
        with open(self.storage_path, 'r') as f:
            return json.load(f)

    def _save(self, data):
        with open(self.storage_path, 'w') as f:
            json.dump(data, f, indent=4)

    def add_snippet(self, alias, command, tags):
        data = self._load()
        data[alias] = {
            "command": command,
            "tags": [t.strip() for t in tags]
        }
        self._save(data)

    def delete_snippet(self, alias):
        data = self._load()
        if alias in data:
            del data[alias]
            self._save(data)
            return True
        return False

    def list_snippets(self, tag_filter=None):
        data = self._load()
        if not tag_filter:
            return data
        return {k: v for k, v in data.items() if tag_filter in v.get('tags', [])}

    def copy_to_clipboard(self, command):
        try:
            if shutil.which('pbcopy'):
                process = subprocess.Popen(['pbcopy'], stdin=subprocess.PIPE)
                process.communicate(input=command.encode('utf-8'))
            elif shutil.which('xclip'):
                process = subprocess.Popen(['xclip', '-selection', 'clipboard'], stdin=subprocess.PIPE)
                process.communicate(input=command.encode('utf-8'))
            elif shutil.which('clip'):
                process = subprocess.Popen(['clip'], stdin=subprocess.PIPE)
                process.communicate(input=command.encode('utf-8'))
            else:
                print("Error: No clipboard utility (pbcopy, xclip, or clip) found.")
        except Exception as e:
            print(f"Failed to copy to clipboard: {e}")

    def execute_snippet(self, alias):
        data = self._load()
        if alias in data:
            command = data[alias]['command']
            print(f"Executing: {command}")
            subprocess.run(command, shell=True)
        else:
            print(f"Snippet '{alias}' not found.")