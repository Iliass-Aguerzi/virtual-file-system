class SimpleFileSystem:
    def __init__(self):
        self.folders = {'/': {}}

    def create_folder(self, path):
        parts = [p for p in path.split('/') if p]
        current_path = '/'

        for part in parts:
            new_path = current_path + part + '/'
            if new_path not in self.folders:
                self.folders[new_path] = {}
            current_path = new_path

        print(f"Created folder: {path}")

    def create_file(self, path, content=""):
        folder_path = '/'.join(path.split('/')[:-1]) + '/'
        if folder_path == '//':
            folder_path = '/'

        file_name = path.split('/')[-1]

        if folder_path not in self.folders:
            self.create_folder(folder_path[:-1])

        self.folders[folder_path][file_name] = content
        print(f"Created file: {path}")

    def read_file(self, path):
        folder_path = '/'.join(path.split('/')[:-1]) + '/'
        if folder_path == '//':
            folder_path = '/'

        file_name = path.split('/')[-1]

        if folder_path in self.folders and file_name in self.folders[folder_path]:
            return self.folders[folder_path][file_name]
        return "File not found!"

    def list_folder(self, path="/"):
        if path in self.folders:
            files = list(self.folders[path].keys())
            return f"Folder {path}: {files}"
        return "Folder not found!"


# Demo of the file system
print("Simple File System Demo")
print("=" * 25)

fs = SimpleFileSystem()

fs.create_folder("/docs")
fs.create_folder("/docs/school")

fs.create_file("/docs/notes.txt", "My class notes")
fs.create_file("/docs/school/math.txt", "2 + 2 = 4")

print("\nReading files:")
print("Notes:", fs.read_file("/docs/notes.txt"))
print("Math:", fs.read_file("/docs/school/math.txt"))

print("\nFolder contents:")
print(fs.list_folder("/"))
print(fs.list_folder("/docs/"))
print(fs.list_folder("/docs/school/"))
