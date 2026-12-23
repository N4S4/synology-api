"""Unit tests for the docs parser markdown generator."""

import unittest

from docstring_parser import numpydoc

from scripts.docs_parser.markdown_generator import (
    gen_doc_header,
    gen_doc_method,
)


DOCS_STATUS = {'Demo': {'status': 'finished', 'display_order': 1}}

METHOD_WITH_NOTES = '''Summary line.

Parameters
----------
value : int
    A value.

Returns
-------
dict
    A dictionary.

Notes
-----
Uses version 1: version 2 drops the method.

Examples
--------
```json
{"success": true}
```
'''

METHOD_WITHOUT_NOTES = '''Summary line.

Returns
-------
dict
    A dictionary.
'''

CLASS_WITH_NOTES = '''A demo class.

Notes
-----
Requires administrator permission.
'''


def generate_method(docstring_text):
    """Render one method page section from a numpydoc docstring."""
    docstring = numpydoc.parse(docstring_text)
    return gen_doc_method('demo', docstring, 'SYNO.Demo')


def generate_class(docstring_text):
    """Render one class header section from a numpydoc docstring."""
    docstring = numpydoc.parse(docstring_text)
    return gen_doc_header('Demo', docstring, 0, (), DOCS_STATUS)


class TestDocsParserNotes(unittest.TestCase):
    """Tests for the Notes section in the generated markdown."""

    def test_method_notes_are_rendered(self):
        """Test that a method Notes section reaches the markdown."""
        content = generate_method(METHOD_WITH_NOTES)
        self.assertIn('#### Notes', content)
        self.assertIn('Uses version 1: version 2 drops the method.', content)

    def test_method_notes_come_before_examples(self):
        """Test that Notes is placed after Returns and before Examples."""
        content = generate_method(METHOD_WITH_NOTES)
        notes = content.index('#### Notes')
        self.assertGreater(notes, content.index('#### Returns'))
        self.assertLess(notes, content.index('#### Example return'))

    def test_method_without_notes_has_no_notes_header(self):
        """Test that a method without Notes gets no Notes header."""
        content = generate_method(METHOD_WITHOUT_NOTES)
        self.assertNotIn('Notes', content)

    def test_class_notes_are_rendered(self):
        """Test that a class Notes section reaches the markdown."""
        content = generate_class(CLASS_WITH_NOTES)
        self.assertIn('### Notes', content)
        self.assertIn('Requires administrator permission.', content)
