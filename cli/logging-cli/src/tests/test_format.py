import unittest

from logging_cli.cmds.format import quote_services
from logging_cli.cmds.format import service_noun


class QuoteServicesTests(unittest.TestCase):
    def test_one_name_is_quoted(self) -> None:
        self.assertEqual(quote_services(['foo']), '\'foo\'')

    def test_two_names_are_joined_with_and(self) -> None:
        self.assertEqual(quote_services(['foo', 'bar']), '\'foo\' and \'bar\'')

    def test_three_names_use_commas_then_and(self) -> None:
        self.assertEqual(
            quote_services(['foo', 'bar', 'baz']),
            '\'foo\', \'bar\' and \'baz\'',
        )

    def test_name_containing_comma_is_kept_whole(self) -> None:
        self.assertEqual(quote_services(['a, b', 'c']), '\'a, b\' and \'c\'')

    def test_empty_sequence_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            quote_services([])


class ServiceNounTests(unittest.TestCase):
    def test_singular_for_one(self) -> None:
        self.assertEqual(service_noun(1), 'service')

    def test_plural_for_many(self) -> None:
        self.assertEqual(service_noun(3), 'services')

    def test_plural_for_zero(self) -> None:
        self.assertEqual(service_noun(0), 'services')
