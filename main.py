import time
import shlex
from datetime import date
import random
import secrets
import string
from pathlib import Path
import json
import shutil
from datetime import datetime
from services.task_service import TaskManager
from services.note_service import NoteManager
from services.system_service import SystemService
import psutil

try:
    task_manager = TaskManager()
except (ValueError, OSError, json.JSONDecodeError) as error:
    print(f"Error: {error}")
try:
    note_manager = NoteManager()
except (ValueError, OSError, json.JSONDecodeError) as error:
    print(f"Error: {error}")
try:
    system_service = SystemService()
except (ValueError, OSError, json.JSONDecodeError) as error:
    print(f"Error: {error}")


WORKSPACE = Path("workspace").resolve()
WORKSPACE.mkdir(parents=True, exist_ok=True)
def main():
    global history
    print("Welcome to PyMate!")
    history = loadHistory()

    
def greetUser(username):
    print(f"Hello, {username}")

def showTime():
    print(time.strftime("%H:%M:%S"))
    
def showHelp():
    print("Available commands: ")
    for command in commands:
        print(f" -  {command}")

        
def calc(operation, num1, num2):
    if operation == "add":
        return num1+num2
    elif operation == "sub":
        return num1-num2
    elif operation == "mul":
        return num1*num2
    elif operation == "div":
        if num2 == 0:
            raise ValueError("Cannot divide by zero")
        
        return num1/num2
    else:
        raise ValueError(f"Unknown operation: {operation}")
    
def showDate():
    print(date.today().strftime("%Y-%m-%d"))

def rand(a,b):
    return random.randint(a,b)

def password(length):
    characters = string.ascii_letters + string.punctuation + string.digits
    password = ""
    for i in range(length):
        password += secrets.choice(characters)
    
    return password

def convert(from_unit, to_unit, value):
    if from_unit == "km" and to_unit == "mi":
        return value * 0.6213711922

    elif from_unit == "mi" and to_unit == "km":
        return value * 1.609344

    elif from_unit == "m" and to_unit == "cm":
        return value * 100

    elif from_unit == "cm" and to_unit == "m":
        return value / 100

    elif from_unit == "kg" and to_unit == "lb":
        return value * 2.2046226218

    elif from_unit == "lb" and to_unit == "kg":
        return value / 2.2046226218

    elif from_unit == "c" and to_unit == "f":
        return (value * 9 / 5) + 32

    elif from_unit == "f" and to_unit == "c":
        return (value - 32) * 5 / 9
    
    else:
        raise ValueError(
            f"Unsupported conversion: {from_unit} to {to_unit}"
        )
def textUtilities(operation, text):

    if operation == "upper":
        return text.upper()

    elif operation == "lower":
        return text.lower()

    elif operation == "reverse":
        return text[::-1]

    elif operation == "count":
        return len(text.split())

    elif operation == "length":
        return len(text)

    else:
        raise ValueError(
            f"Unknown text operation: {operation}"
        )

history = []
HISTORY_FILE = Path("data/history.json")
def addHistory(command):
    history.append(command)
    
def showHistory():
    if not history:
        print("No command history found.")
        return

    print("\nCommand History:")

    for index, command in enumerate(history, start=1):
        print(f"{index}. {command}")


def clearHistory():
    history.clear()
    saveHistory(history)
    print("History cleared successfully!")
    
    
def searchHistory(keyword):
    matches = [
        command
        for command in history
        if keyword.lower() in command.lower()
    ]

    if not matches:
        print("No matching commands found.")
        return

    for index, command in enumerate(matches, start=1):
        print(f"{index}. {command}")
            
def saveHistory(history):
    HISTORY_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with HISTORY_FILE.open("w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)
        
def loadHistory():
    if not HISTORY_FILE.exists():
        return []

    with HISTORY_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list) or not all(
        isinstance(item, str) for item in data
    ):
        raise ValueError("Invalid history file format")

    return data

def recentHistory(count):
    recent = history[-count:]

    if not recent:
        print("No command history found.")
        return

    for index, command in enumerate(recent, start=1):
        print(f"{index}. {command}")
        
def fileCommand(operation, *args):

    if operation == "create":
        
        if len(args) != 1:
            raise ValueError("Usage: file create <filename>")

        return createFile(args[0])

    elif operation == "read":
        if len(args) != 1:
            raise ValueError("Usage: file read <filename>")

        return readFile(args[0])

    elif operation == "write":
        if len(args) != 2:
            raise ValueError(
                'Usage: file write <filename> "<content>"'
            )

        return writeFile(args[0], args[1])
    
    elif operation == "append":
            if len(args) != 2:
                raise ValueError(
                    'Usage: file append <filename> "<content>"'
                )
    
            return appendFile(args[0], args[1])
    
    elif operation == "delete":
            if len(args) != 1:
                raise ValueError(
                    'Usage: file delete <filename>'
                )
    
            return deleteFile(args[0])
        
    elif operation == "rename":
                if len(args) != 2:
                    raise ValueError(
                        'Usage: file rename <old_name> <new_name>'
                    )
        
                return renameFile(args[0], args[1])
            
    elif operation == "exists":
        if len(args) != 1:
            raise ValueError('Usage: file exists <filename>')
                
        return fileExists(args[0])

    elif operation == "list":
        if len(args) == 0:
            return listFiles()
        elif len(args) == 1:
            return listDirectory(args[0])
        else:
            raise ValueError(
            "Usage: file list [dirname]"
        )
            
    
    elif operation == "mkdir":
        if len(args) != 1:
            raise ValueError("Usage: file mkdir <dirname>") 

        return createDirectory(args[0])
    
    elif operation == "rmdir":
            if len(args) != 1:
                raise ValueError("Usage: file rmdir <dirname>") 
    
            return createDirectory(args[0])
        
    elif operation == "copy":
                if len(args) != 2:
                    raise ValueError("Usage: file copy <source> <destination>") 
        
                return copyFile(args[0], args[1])
    elif operation == "move":
                    if len(args) != 2:
                        raise ValueError("Usage: file move <source> <destination>") 
            
                    return moveFile(args[0], args[1])
                
    elif operation == "info":
                    if len(args) != 1:
                        raise ValueError("Usage: file info <filename>") 
            
                    return fileInfo(args[0])
                
    elif operation == "search":
                    if len(args) != 1:
                        raise ValueError('Usage: file search <"*.py">') 
            
                    return searchFiles(args[0])

    else:
        raise ValueError(
            f"Unknown file operation: {operation}"
        )
        
def taskCommand(operation, *args):

    if operation == "add":
        if len(args) != 1:
            raise ValueError('Usage: task add "title"')

        return task_manager.addTask(args[0])

    elif operation == "list":
        if len(args) != 0:
            raise ValueError("Usage: task list")

        return task_manager.listTasks()

    elif operation == "show":
        if len(args) != 1:
            raise ValueError("Usage: task show <id>")

        task_id = int(args[0])
        return task_manager.showTask(task_id)

    elif operation == "update":
        if len(args) != 2:
            raise ValueError('Usage: task update <id> "new title"')

        task_id = int(args[0])
        return task_manager.updateTask(task_id, args[1])

    elif operation == "done":
        if len(args) != 1:
            raise ValueError("Usage: task done <id>")

        task_id = int(args[0])
        return task_manager.completeTask(task_id)

    elif operation == "delete":
        if len(args) != 1:
            raise ValueError("Usage: task delete <id>")

        task_id = int(args[0])
        return task_manager.deleteTask(task_id)
    
    elif operation == "pending":
        if len(args) != 0:
            raise ValueError("Usage: task pending")
        
        return task_manager.pendingTasks()
    
    elif operation == "completed":
            if len(args) != 0:
                raise ValueError("Usage: task completed")
            
            return task_manager.completedTasks()
        
    elif operation == "search":
                if len(args) != 1:
                    raise ValueError('Usage: task search "keyword"')
                
                return task_manager.searchTasks(args[0])
    elif operation == "stats":
        if len(args) != 0:
            raise ValueError('Usage: task stats ')
        return task_manager.taskStats()
    
    elif operation == "priority":
            if len(args) != 2:
                raise ValueError('Usage: task priority <id> <low|medium|high>')
            return task_manager.setPriority(int(args[0]), args[1].lower())
    
    elif operation == "deadline":
        if len(args) != 2:
            raise ValueError(
                "Usage: task deadline <id> <YYYY-MM-DD>"
            )

        task_id = int(args[0])
        deadline = args[1]

        return task_manager.setDeadline(task_id, deadline)
    
    elif operation == "reopen":
                    if len(args) != 1:
                        raise ValueError('Usage: task reopen <id>')
                    
                    return task_manager.reopenTask(int(args[0]))
    elif operation == "clear-completed":

        if len(args) != 0:
            raise ValueError("Usage: task clear-completed")

        confirmation = input(
            "Delete all completed tasks? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            return "Operation cancelled."

        return task_manager.clearCompleted()
    
    else:
        raise ValueError(f"Unknown task operation: {operation}")
    
def noteCommand(operation, *args):

    if operation == "add":
        if len(args) != 2:
            raise ValueError(
                'Usage: note add "title" "content"'
            )

        return note_manager.addNote(args[0], args[1])

    elif operation == "list":
        if len(args) != 0:
            raise ValueError("Usage: note list")

        return note_manager.listNotes()

    elif operation == "read":
        if len(args) != 1:
            raise ValueError("Usage: note read <id>")

        note_id = int(args[0])
        return note_manager.readNote(note_id)

    elif operation == "update":
        if len(args) != 2:
            raise ValueError(
                'Usage: note update <id> "new content"'
            )

        note_id = int(args[0])
        return note_manager.updateNote(note_id, args[1])

    elif operation == "rename":
        if len(args) != 2:
            raise ValueError(
                'Usage: note rename <id> "new title"'
            )

        note_id = int(args[0])
        return note_manager.renameNote(note_id, args[1])

    elif operation == "delete":
        if len(args) != 1:
            raise ValueError("Usage: note delete <id>")

        note_id = int(args[0])
        return note_manager.deleteNote(note_id)
    
    elif operation == "search":
        if len(args) != 1:
            raise ValueError(
                'Usage: note search "keyword"'
            )

        return note_manager.searchNotes(args[0])
    elif operation == "tag":
        if len(args) != 2:
            raise ValueError("Usage: note tag <id> <tag>")

        note_id = int(args[0])
        return note_manager.addTag(note_id, args[1])

    elif operation == "untag":
        if len(args) != 2:
            raise ValueError("Usage: note untag <id> <tag>")

        note_id = int(args[0])
        return note_manager.removeTag(note_id, args[1])

    elif operation == "filter":
        if len(args) != 1:
            raise ValueError("Usage: note filter <tag>")

        return note_manager.filterByTag(args[0])
    elif operation == "stats":
        if len(args) != 0:
            raise ValueError("Usage: note stats")

        return note_manager.noteStats()
    
    elif operation == "export":
        if len(args) != 1:
            raise ValueError("Usage: note export <id>")

        return note_manager.exportNote(int(args[0]))


    elif operation == "import":
        if len(args) != 1:
            raise ValueError("Usage: note import <filename>")

        return note_manager.importNote(args[0])


    elif operation == "backup":
        if args:
            raise ValueError("Usage: note backup")

        return note_manager.backupNotes()


    elif operation == "restore":
        if len(args) != 1:
            raise ValueError("Usage: note restore <backup_filename>")

        confirmation = input(
            "Replace all current notes with backup? (y/n): "
        ).strip().lower()

        if confirmation != "y":
            return "Restore cancelled."

        return note_manager.restoreNotes(args[0])
    
    else:
        raise ValueError(
            f"Unknown note operation: {operation}"
        )

def systemCommand(operation, *args):
    if args:
        raise ValueError(f"Usage: system {operation}")

    operations = {
        "info": system_service.systemInfo,
        "cpu": system_service.cpuInfo,
        "memory": system_service.memoryInfo,
        "disk": system_service.diskInfo,
        "uptime": system_service.systemUptime,
        "python": system_service.pythonInfo,
        "cwd": system_service.currentDirectory,
        "network": system_service.networkInfo,
        "processes": system_service.processInfo
    }

    if operation not in operations:
        raise ValueError(f"Unknown system operation: {operation}")

    return operations[operation]()



def safePath(filename):
    path = (WORKSPACE / filename).resolve()

    if not path.is_relative_to(WORKSPACE):
        raise ValueError("Access outside workspace is forbidden")

    return path
    
def createFile(filename):
    path = safePath(filename)
    if fileExists(filename):
        raise FileExistsError("This file already created in this directory ")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch(exist_ok=False)

    return f"File created successfully: {filename}"

def readFile(filename):
    path = safePath(filename)
    content = path.read_text(encoding="utf-8")
    print(content)
    
def writeFile(filename, content):
    path = safePath(filename)

    if not path.is_file():
        raise FileNotFoundError(f"File not found: {filename}")

    with path.open("r+", encoding="utf-8") as file:
        file.seek(0)
        file.write(content)
        file.truncate()

    return f"Content written successfully: {filename}"
    

def listFiles():
    items = sorted(WORKSPACE.iterdir())
    if not items:
        return "Workspace is empty."
    result = "Files and folders:\n"
    for item in items:
        if item.is_dir():
            result += f"[DIR]  {item.name}\n"
        else:
            result += f"[FILE] {item.name}\n"
    return result
    
def appendFile(filename, content):
    path = safePath(filename)
    if not path.is_file():
            raise FileNotFoundError(f"File not found: {filename}")
    with path.open("a", encoding="utf-8") as file:
        file.write('\n' + content)
        print("Content appended successfully: hello.txt")

def deleteFile(filename):
    path = safePath(filename)
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {filename}")
    print("Are you sure you want to delete hello.txt? (y/n):")
    answer = input("Confirm deletion (y/n): ").strip().lower()
    if answer == "y":
        path.unlink()
        print("File deleted successfully: hello.txt")
    elif answer == "n":
        print("Deletion cancelled.")
    
def fileExists(filename):
    path = safePath(filename)
    if not path.is_file():
        return False
    return True
    
def renameFile(old_name, new_name):
    path = safePath(old_name)
    new_path = safePath(new_name)
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {old_name}")
    if fileExists(new_path):
        raise FileExistsError(f"Same named file exists on: {new_name}")
    
    return path.rename(new_path)

def createDirectory(dirname):
    path = safePath(dirname)
    if path.exists():
        raise FileExistsError(
            f"Directory already exists: {dirname}"
        )
    path.mkdir(parents = True, exist_ok = False)
    return f"Directory created: {dirname}"

def listDirectory(dirname):
    path = safePath(dirname)
    if not path.is_dir():
        raise NotADirectoryError("Directory not found")
    items = sorted(path.iterdir())
    if not items:
        return "Directory is empty."
    result = f"Contents of {dirname}:\n"
    for item in items:
        if item.is_dir():
            result += f"[DIR]  {item.name}\n"
        else:
            result += f"[FILE] {item.name}\n"

    return result
    
def removeDirectory(dirname):
    path = safePath(dirname)
    if path == WORKSPACE:
        raise ValueError(
            "Cannot remove the workspace directory"
        )
    if not path.is_dir():
        raise NotADirectoryError("Directory not found")
    path.rmdir()
    return f"Directory removed: {dirname}"

def copyFile(source, destination):
    path = safePath(source)
    dest_path = safePath(destination)
    if not path.is_file():
        raise FileNotFoundError(f"Source file not found: {source}")
    if dest_path.exists():
        raise FileExistsError(
            f"Destination already exists: {destination}"
        )
    if not dest_path.parent.is_dir():
        raise FileNotFoundError(
            f"Destination directory not found: {dest_path.parent}"
        )
    shutil.copy2(path, dest_path)
    return f"Copied {source} to : {destination}"

def moveFile(source, destination):
    path = safePath(source)
    dest_path = safePath(destination)
    if not path.is_file():
        raise FileNotFoundError(
            f"Source file not found: {source}"
        )

    if dest_path.exists():
        raise FileExistsError(
            f"Destination already exists: {destination}"
        )

    if not dest_path.parent.is_dir():
        raise FileNotFoundError(
            f"Destination directory not found: {dest_path.parent}"
        )
    shutil.move(path, dest_path)
    return f"Moved {path} to : {dest_path}"

def fileInfo(filename):
    path = safePath(filename)
    if not path.is_file():
        raise FileNotFoundError(
            f"File not found: {filename}"
        )
    info = path.stat()
    modified = datetime.fromtimestamp(
        info.st_mtime
    ).strftime("%Y-%m-%d %H:%M:%S")
    return (
        f"Name: {path.name}\n"
        f"Size: {info.st_size} bytes\n"
        f"Modified: {modified}"
    )

def searchFiles(pattern):
    results = sorted(
        path for path in WORKSPACE.rglob(pattern)
        if path.is_file()
    )
    if not results:
        return "No matching files found."
    output = "Found files:\n"
    for path in results:
        output += f"{path.relative_to(WORKSPACE)}\n"
        return output
    
    


commands = {
    "greet" :
        greetUser,
    "time" : 
        showTime,
    "help":
        showHelp,
    "calc":
        calc,
    "date" : 
        showDate,
    "random":
        rand,
    "password":
        password,
    "convert":
        convert,
    "utility":
        textUtilities,
    "history":
        showHistory,
    "file":
        fileCommand,
    "task":
        taskCommand,
    "note":
        noteCommand,
    "system":
        systemCommand
}


history = loadHistory()
while True:
    
    try:
        user_input = input("pymate> ").strip()
        parts = shlex.split(user_input)
    except ValueError as error:
        print(f"Invalid input: {error}")
        continue
    
    if not parts:
        continue
    
    command = parts[0]
    args = parts[1:]
    if command not in ("history", "password", "exit"):
        addHistory(user_input)
        saveHistory(history)
    
    if command == "exit":
        print("Goodbye! ")
        break
    
    if command not in commands:
        print(f"Unknown command: {command}")
        continue
        
    
    if command == "greet":
        if(len(args)) != 1:
            print('Usage: greet "username"')
            continue
        
        commands[command](args[0])
    elif command == "calc":
        if len(args)!=3:
            print("Usage: calc <operation> <num1> <num2>")
            continue
        
        try:
            operation = args[0]
            num1 = float(args[1])
            num2 = float(args[2])
            
            result = calc(operation, num1, num2)
            
            print(f"Result: {result}")
        except ValueError as error:
            print(f"Error: {error}") 
            
    elif command == "random":
        if len(args) != 2:
            print("Usage: random <a> <b>")
            continue
        
        try:
            a = int(args[0])
            b = int(args[1])
                    
            result = rand(a,b)
                    
            print(f"Result: {result}")
        except ValueError as error:
            print(f"Error: {error}") 
            
    elif command == "password":
        if len(args)!=1:
            print("Usage: password <length>")
            continue
        
        
        try:
            if int(args[0]) < 8 or int(args[0])>128:
                print("Length must between 8 and 128 ")
                continue
            length = int(args[0])
            result = password(length)
            
            print(f"Result: {result}")
        except ValueError as error:
            print(f"Error: {error}") 
            
    elif command == "convert":
        if len(args)!=3:
            print("Usage: convert <from_unit> <to_unit> <value>")
            continue
        
        try:
            from_unit = args[0]
            to_unit = args[1]
            value = float(args[2])
            result = convert(from_unit, to_unit, value)
            print(f"Result: {result}")
        except ValueError as error:
            print(f"Error: {error}") 
            
    elif command == "utility":
        if len(args)!=2:
            print('Usage: utility <operation> "<content>"')
            continue
        
        try:
            operation = args[0]
            text = args[1]
            result = commands[command](operation, text)
            print(f"Result: {result}")
            
        except ValueError as error:
            print(f"Error: {error}") 
    
    elif command == "history":

        if len(args) == 0:
            showHistory()

        elif len(args) == 1 and args[0] == "clear":
            clearHistory()

        elif len(args) == 2 and args[0] == "search":
            searchHistory(args[1])

        elif len(args) == 1:
            try:
                count = int(args[0])

                if count <= 0:
                    print("Error: Count must be positive.")
                    continue
                
                recentHistory(count)

            except ValueError:
                print("Error: Count must be an integer.")

        else:
            print("Usage: history [count|clear|search <keyword>]")        
            
    elif command == "file":

        if not args:
            print("Usage: file <operation> [arguments]")
            continue

        try:
            result = commands[command](*args)

            if result is not None:
                print(result)

        except (ValueError, OSError, UnicodeError) as error:
            print(f"Error: {error}")
            
    elif command == "task":

        if not args:
            print("Usage: task <operation> [arguments]")
            continue

        try:
            result = commands[command](*args)

            if result is not None:
                print(result)

        except ValueError as error:
            print(f"Error: {error}")
            
    elif command == "note":
    
            if not args:
                print("Usage: note <operation> [arguments]")
                continue
    
            try:
                result = commands[command](*args)
    
                if result is not None:
                    print(result)
    
            except ValueError as error:
                print(f"Error: {error}")
                
    elif command == "system":
        if not args:
            print("Usage: system <operation>")
            continue

        try:
            result = commands[command](*args)

            if result is not None:
                print(result)

        except (ValueError, OSError, psutil.Error) as error:
            print(f"Error: {error}")
    elif args:
        print(f"Usage: {command}")
    else:
        commands[command]()
    print(f"You entered: {command}")
    


if __name__ == "__main__":
    main()