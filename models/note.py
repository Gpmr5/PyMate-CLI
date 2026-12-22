from datetime import datetime


class Note:
    def __init__(self, note_id, title, content):
        self.id = note_id
        self.title = title
        self.content = content

        self.created_at = datetime.now().isoformat()
        self.updated_at = self.created_at

        self.tags = []

    def updateContent(self, new_content):
        self.content = new_content
        self.updated_at = datetime.now().isoformat()

    def rename(self, new_title):
        self.title = new_title
        self.updated_at = datetime.now().isoformat()

    def toDict(self):
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "tags": self.tags
        }


    @classmethod
    def fromDict(cls, data):
        note = cls(
            data["id"],
            data["title"],
            data["content"],
        )

        note.created_at = data["created_at"]
        note.updated_at = data["updated_at"]
        note.tags = data.get("tags", [])

        return note
    
    def addTag(self, tag):
        if tag not in self.tags:
            self.tags.append(tag)
            self.updated_at = datetime.now().isoformat()
            
    def removeTag(self, tag):
        if tag in self.tags:
            self.tags.remove(tag)
            self.updated_at = datetime.now().isoformat()
            
    