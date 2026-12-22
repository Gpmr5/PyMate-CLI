def test_add_note(tmp_path, monkeypatch):
    import services.note_service as note_module

    monkeypatch.setattr(
        note_module,
        "NOTES_FILE",
        tmp_path / "notes.json"
    )

    manager = note_module.NoteManager()

    manager.addNote(
        "Python",
        "Learning OOP"
    )

    assert len(manager.notes) == 1
    assert manager.notes[0].title == "Python"