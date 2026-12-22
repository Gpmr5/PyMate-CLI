import json
from pathlib import Path
from models.note import Note
from collections import Counter
import shutil
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parent.parent

NOTES_FILE = PROJECT_ROOT / "data" / "notes.json"

WORKSPACE = PROJECT_ROOT / "workspace"

EXPORT_DIR = WORKSPACE / "exports"
BACKUP_DIR = WORKSPACE / "backups"


class NoteManager:
    def __init__(self):
        self.notes = []
        self.next_id = 1
        self.loadNotes()

    def addNote(self, title, content):
        if not title.strip():
            raise ValueError("Note title cannot be empty.")

        note = Note(
            self.next_id,
            title.strip(),
            content
        )

        self.notes.append(note)
        self.next_id += 1
        self.saveNotes()

        return f"Note #{note.id} created successfully!"

    def listNotes(self):
        if not self.notes:
            return "No notes found."

        result = "Notes:\n"

        for note in self.notes:
            result += f"{note.id}. {note.title}\n"

        return result
    
    def readNote(self, note_id):
        for note in self.notes:
            if note.id == note_id:

                tags = ", ".join(note.tags) if note.tags else "None"

                return (
                    f"ID: {note.id}\n"
                    f"Title: {note.title}\n"
                    f"Content: {note.content}\n"
                    f"Tags: {tags}\n"
                    f"Created: {note.created_at}\n"
                    f"Updated: {note.updated_at}"
                )

        raise ValueError(f"Note #{note_id} not found.")
    
    def updateNote(self, note_id, new_content):
        for note in self.notes:
            if note.id == note_id:
                note.updateContent(new_content)
                self.saveNotes()

                return f"Note #{note_id} updated successfully!"

        raise ValueError(f"Note #{note_id} not found.")
    
    def renameNote(self, note_id, new_title):
        if not new_title.strip():
            raise ValueError("Note title cannot be empty.")

        for note in self.notes:
            if note.id == note_id:
                note.rename(new_title.strip())
                self.saveNotes()

                return f"Note #{note_id} renamed successfully!"

        raise ValueError(f"Note #{note_id} not found.")
    
    def deleteNote(self, note_id):
        for note in self.notes:
            if note.id == note_id:
                self.notes.remove(note)
                self.saveNotes()

                return f"Note #{note_id} deleted successfully!"

        raise ValueError(f"Note #{note_id} not found.")
    
    def saveNotes(self):
        NOTES_FILE.parent.mkdir(parents=True, exist_ok=True)

        data = [note.toDict() for note in self.notes]

        with NOTES_FILE.open("w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )
    
    def loadNotes(self):
        if not NOTES_FILE.exists():
            return

        with NOTES_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Invalid notes.json format")

        notes = []

        for item in data:
            if not isinstance(item, dict):
                raise ValueError("Invalid note record")

            if (
                type(item.get("id")) is not int
                or item["id"] <= 0
                or not isinstance(item.get("title"), str)
                or not item["title"].strip()
                or not isinstance(item.get("content"), str)
                or not isinstance(item.get("created_at"), str)
                or not isinstance(item.get("updated_at"), str)
                or not isinstance(item.get("tags", []), list)
                or not all(
                    isinstance(tag, str)
                    for tag in item.get("tags", [])
                )
            ):
                raise ValueError("Invalid note data")

            notes.append(Note.fromDict(item))

        ids = [note.id for note in notes]

        if len(ids) != len(set(ids)):
            raise ValueError("Duplicate note IDs found")

        self.notes = notes
        self.next_id = max(ids, default=0) + 1
        
    
    def searchNotes(self, keyword):
        keyword = keyword.strip().casefold()

        if not keyword:
            raise ValueError("Search keyword cannot be empty.")

        matches = [
            note for note in self.notes
            if (
                keyword in note.title.casefold()
                or keyword in note.content.casefold()
            )
        ]

        if not matches:
            return "No matching notes found."

        result = "Search Results:\n"

        for note in matches:
            result += f"{note.id}. {note.title}\n"

        return result
    
    def addTag(self, note_id, tag):
        tag = tag.strip().lower()

        if not tag:
            raise ValueError("Tag cannot be empty.")

        for note in self.notes:
            if note.id == note_id:

                if tag in note.tags:
                    return f"Tag '{tag}' already exists."

                note.addTag(tag)
                self.saveNotes()

                return f"Tag '{tag}' added to note #{note_id}."

        raise ValueError(f"Note #{note_id} not found.")
    
    def removeTag(self, note_id, tag):
        tag = tag.strip().lower()

        if not tag:
            raise ValueError("Tag cannot be empty.")

        for note in self.notes:
            if note.id == note_id:

                if tag not in note.tags:
                    raise ValueError(
                        f"Tag '{tag}' not found on note #{note_id}."
                    )

                note.removeTag(tag)
                self.saveNotes()

                return f"Tag '{tag}' removed from note #{note_id}."

        raise ValueError(f"Note #{note_id} not found.")
    
    def filterByTag(self, tag):
        tag = tag.strip().lower()

        if not tag:
            raise ValueError("Tag cannot be empty.")

        matches = [
            note for note in self.notes
            if tag in note.tags
        ]

        if not matches:
            return f"No notes found with tag '{tag}'."

        result = f"Notes tagged '{tag}':\n"

        for note in matches:
            result += f"{note.id}. {note.title}\n"

        return result
    
    def noteStats(self):
        total_notes = len(self.notes)

        if total_notes == 0:
            return (
                "Notes Statistics:\n"
                "Total Notes: 0\n"
                "Total Tags: 0\n"
                "Most Used Tag: None\n"
                "Total Words: 0\n"
                "Average Words per Note: 0.0"
            )

        all_tags = [
            tag
            for note in self.notes
            for tag in note.tags
        ]

        tag_counts = Counter(all_tags)

        total_tags = len(tag_counts)

        most_used_tag = (
            tag_counts.most_common(1)[0][0]
            if tag_counts
            else "None"
        )

        total_words = sum(
            len(note.content.split())
            for note in self.notes
        )

        average_words = total_words / total_notes

        return (
            "Notes Statistics:\n"
            f"Total Notes: {total_notes}\n"
            f"Total Tags: {total_tags}\n"
            f"Most Used Tag: {most_used_tag}\n"
            f"Total Words: {total_words}\n"
            f"Average Words per Note: {average_words:.1f}"
        )
        
    def exportNote(self, note_id):
        note = next(
            (note for note in self.notes if note.id == note_id),
            None
        )

        if note is None:
            raise ValueError(f"Note #{note_id} not found.")

        EXPORT_DIR.mkdir(parents=True, exist_ok=True)

        file_path = EXPORT_DIR / f"note_{note.id}.md"

        if file_path.exists():
            raise FileExistsError(
                f"Export file already exists: {file_path.name}"
            )

        tags = ", ".join(note.tags) if note.tags else "None"

        content = (
            f"# {note.title}\n\n"
            f"{note.content}\n\n"
            f"---\n"
            f"Tags: {tags}\n"
            f"Created: {note.created_at}\n"
            f"Updated: {note.updated_at}\n"
        )

        with file_path.open("x", encoding="utf-8") as file:
            file.write(content)

        return f"Note #{note_id} exported to {file_path}"
    
    def importNote(self, filename):
        import_dir = WORKSPACE / "imports"

        file_path = (import_dir / filename).resolve()

        if not file_path.is_relative_to(import_dir.resolve()):
            raise ValueError("Access outside import directory is forbidden.")

        if not file_path.is_file():
            raise FileNotFoundError(
                f"Import file not found: {filename}"
            )

        if file_path.suffix.lower() != ".txt":
            raise ValueError("Only .txt files are supported.")

        content = file_path.read_text(encoding="utf-8")

        title = file_path.stem

        return self.addNote(title, content)
    
    def backupNotes(self):
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

        backup_path = BACKUP_DIR / f"notes_backup_{timestamp}.json"

        data = [note.toDict() for note in self.notes]

        with backup_path.open("x", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        return f"Backup created: {backup_path.name}"
    
    def restoreNotes(self, filename):
        backup_path = (BACKUP_DIR / filename).resolve()

        if not backup_path.is_relative_to(BACKUP_DIR.resolve()):
            raise ValueError("Access outside backup directory is forbidden.")

        if not backup_path.is_file():
            raise FileNotFoundError(
                f"Backup file not found: {filename}"
            )

        if backup_path.suffix.lower() != ".json":
            raise ValueError("Only JSON backup files are supported.")

        with backup_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Invalid backup format.")

        restored_notes = []

        for item in data:
            if not isinstance(item, dict):
                raise ValueError("Invalid note record.")

            required_fields = (
                "id", "title", "content",
                "created_at", "updated_at"
            )

            if any(field not in item for field in required_fields):
                raise ValueError("Backup contains missing fields.")

            if (
                type(item["id"]) is not int
                or item["id"] <= 0
                or not isinstance(item["title"], str)
                or not item["title"].strip()
                or not isinstance(item["content"], str)
                or not isinstance(item["created_at"], str)
                or not isinstance(item["updated_at"], str)
                or not isinstance(item.get("tags", []), list)
                or not all(
                    isinstance(tag, str)
                    for tag in item.get("tags", [])
                )
            ):
                raise ValueError("Invalid note data in backup.")

            restored_notes.append(Note.fromDict(item))

        ids = [note.id for note in restored_notes]

        if len(ids) != len(set(ids)):
            raise ValueError("Duplicate note IDs in backup.")

        old_notes = self.notes
        old_next_id = self.next_id

        self.notes = restored_notes
        self.next_id = max(ids, default=0) + 1

        try:
            self.saveNotes()
        except OSError:
            self.notes = old_notes
            self.next_id = old_next_id
            raise

        return f"Restored {len(restored_notes)} notes successfully."
    
    