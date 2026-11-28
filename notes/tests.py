from django.test import TestCase
from django.urls import reverse, resolve

from .models import Note
from .forms import NoteForm
from .views import (
    NoteListView,
    NoteDetailView,
    NoteCreateView,
    NoteUpdateView,
    NoteDeleteView,
)


class NoteModelTests(TestCase):
    """Tests for the Note database model."""

    def setUp(self):
        self.note = Note.objects.create(
            title="Test Note",
            content="Example note content.",
            colour="blue",
        )

    def test_note_title(self):
        self.assertEqual(self.note.title, "Test Note")

    def test_note_content(self):
        self.assertEqual(self.note.content, "Example note content.")

    def test_note_colour(self):
        self.assertEqual(self.note.colour, "blue")

    def test_note_timestamps(self):
        self.assertIsNotNone(self.note.created_at)
        self.assertIsNotNone(self.note.updated_at)

    def test_string_representation(self):
        self.assertEqual(str(self.note), "Test Note")


class NoteFormTests(TestCase):
    """Tests for note form validation."""

    def setUp(self):
        self.data = {
            "title": "Test Note",
            "content": "Example content.",
            "colour": "yellow",
        }

    def test_valid_form(self):
        form = NoteForm(data=self.data)
        self.assertTrue(form.is_valid())

    def test_missing_title(self):
        self.data["title"] = ""
        form = NoteForm(data=self.data)
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_missing_content(self):
        self.data["content"] = ""
        form = NoteForm(data=self.data)
        self.assertFalse(form.is_valid())
        self.assertIn("content", form.errors)

    def test_invalid_colour(self):
        self.data["colour"] = "invalid"
        form = NoteForm(data=self.data)
        self.assertFalse(form.is_valid())
        self.assertIn("colour", form.errors)

    def test_title_maximum_length(self):
        self.data["title"] = "a" * 101
        form = NoteForm(data=self.data)
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)


class NoteViewTests(TestCase):
    """Tests for note CRUD operations."""

    def setUp(self):
        self.note = Note.objects.create(
            title="Original Note",
            content="Original content.",
            colour="yellow",
        )

    def test_note_list(self):
        response = self.client.get(reverse("notes:note_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.note.title)

    def test_note_detail(self):
        response = self.client.get(
            reverse("notes:note_detail", args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.note.content)

    def test_nonexistent_note(self):
        response = self.client.get(
            reverse("notes:note_detail", args=[99999])
        )
        self.assertEqual(response.status_code, 404)

    def test_create_view(self):
        response = self.client.get(reverse("notes:note_create"))
        self.assertEqual(response.status_code, 200)

    def test_create_note(self):
        response = self.client.post(
            reverse("notes:note_create"),
            {
                "title": "New Note",
                "content": "New content.",
                "colour": "green",
            },
        )
        self.assertRedirects(response, reverse("notes:note_list"))
        self.assertTrue(Note.objects.filter(title="New Note").exists())

    def test_update_view(self):
        response = self.client.get(
            reverse("notes:note_update", args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)

    def test_update_note(self):
        response = self.client.post(
            reverse("notes:note_update", args=[self.note.pk]),
            {
                "title": "Updated Note",
                "content": "Updated content.",
                "colour": "pink",
            },
        )
        self.note.refresh_from_db()

        self.assertRedirects(response, reverse("notes:note_list"))
        self.assertEqual(self.note.title, "Updated Note")

    def test_delete_confirmation(self):
        response = self.client.get(
            reverse("notes:note_delete", args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Note.objects.filter(pk=self.note.pk).exists())

    def test_delete_note(self):
        response = self.client.post(
            reverse("notes:note_delete", args=[self.note.pk])
        )
        self.assertRedirects(response, reverse("notes:note_list"))
        self.assertFalse(Note.objects.filter(pk=self.note.pk).exists())


class NoteURLTests(TestCase):
    """Tests for application URL routing."""

    def test_list_url(self):
        match = resolve(reverse("notes:note_list"))
        self.assertEqual(match.func.view_class, NoteListView)

    def test_detail_url(self):
        match = resolve(reverse("notes:note_detail", args=[1]))
        self.assertEqual(match.func.view_class, NoteDetailView)

    def test_create_url(self):
        match = resolve(reverse("notes:note_create"))
        self.assertEqual(match.func.view_class, NoteCreateView)

    def test_update_url(self):
        match = resolve(reverse("notes:note_update", args=[1]))
        self.assertEqual(match.func.view_class, NoteUpdateView)

    def test_delete_url(self):
        match = resolve(reverse("notes:note_delete", args=[1]))
        self.assertEqual(match.func.view_class, NoteDeleteView)
