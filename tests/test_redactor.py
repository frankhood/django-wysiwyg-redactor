import html
import uuid

from django.test import SimpleTestCase

from redactor import __version__
from redactor.attribute_parsers import DataAttributeParser
from redactor.fields import RedactorField
from redactor.handlers import DateDirectoryUploader, SimpleUploader, UUIDUploader
from redactor.sanitizer import AllowTokenParser, TextSanitizer
from redactor.utils import is_module_image_installed
from redactor.widgets import RedactorEditor


class TestVersion(SimpleTestCase):
    def test_version_string(self):
        self.assertIsInstance(__version__, str)
        self.assertTrue(__version__)


class TestWidget(SimpleTestCase):
    def test_render_produces_html(self):
        widget = RedactorEditor()
        rendered = widget.render("body", "hello", attrs={"id": "id_body"})
        self.assertIn("redactor-box", rendered)
        self.assertIn("data-redactor-options", rendered)

    def test_render_with_no_attrs(self):
        widget = RedactorEditor(allow_file_upload=False, allow_image_upload=False)
        rendered = widget.render("body", "", attrs=None)
        self.assertIn("data-redactor-options", rendered)


class TestField(SimpleTestCase):
    def test_formfield_returns_widget(self):
        field = RedactorField()
        form_field = field.formfield()
        self.assertIsInstance(form_field.widget, RedactorEditor)


class TestUtils(SimpleTestCase):
    def test_is_module_image_installed_returns_bool(self):
        result = is_module_image_installed()
        self.assertIsInstance(result, bool)


class TestHandlers(SimpleTestCase):
    class _FakeFile:
        name = "test.jpg"

    def test_simple_uploader_filename(self):
        uploader = SimpleUploader(self._FakeFile())
        self.assertEqual(uploader.get_filename(), "test.jpg")

    def test_uuid_uploader_filename(self):
        uploader = UUIDUploader(self._FakeFile())
        filename = uploader.get_filename()
        # filename must be <uuid>.jpg
        name, ext = filename.rsplit(".", 1)
        self.assertEqual(ext, "jpg")
        uuid.UUID(name)  # raises ValueError if not a valid UUID

    def test_uuid_uploader_filename_stable(self):
        uploader = UUIDUploader(self._FakeFile())
        self.assertEqual(uploader.get_filename(), uploader.get_filename())

    def test_date_directory_uploader_path(self):
        uploader = DateDirectoryUploader(self._FakeFile())
        path = uploader.get_upload_path()
        parts = path.split("/")
        self.assertEqual(len(parts), 3)
        year, month, day = parts
        self.assertTrue(year.isdigit())
        self.assertTrue(month.isdigit())
        self.assertTrue(day.isdigit())


class TestAllowTokenParser(SimpleTestCase):
    def test_parse_not_implemented(self):
        with self.assertRaises(NotImplementedError):
            AllowTokenParser().parse("attr", "val")


class TestDataAttributeParser(SimpleTestCase):
    def test_data_attribute_accepted(self):
        parser = DataAttributeParser()
        self.assertTrue(parser.parse("data-foo", "bar"))

    def test_non_data_attribute_rejected(self):
        parser = DataAttributeParser()
        self.assertFalse(parser.parse("class", "foo"))


class TestTextSanitizer(SimpleTestCase):
    def _sanitize(self, html_input, parsers=None):
        import html5lib

        tree = html5lib.parseFragment(html_input)
        walker = html5lib.getTreeWalker("etree")
        stream = walker(tree)
        s = TextSanitizer(stream)
        s.allow_token_parsers = parsers or []
        from html5lib.serializer import HTMLSerializer

        serializer = HTMLSerializer()
        return serializer.render(s)

    def test_data_attribute_preserved_with_parser(self):
        result = self._sanitize(
            '<p data-custom="1">hello</p>',
            parsers=[DataAttributeParser],
        )
        self.assertIn("data-custom", result)

    def test_unknown_attribute_stripped_without_parser(self):
        result = self._sanitize('<p data-custom="1">hello</p>', parsers=[])
        self.assertNotIn("data-custom", result)
