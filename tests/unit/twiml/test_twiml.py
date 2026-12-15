# -*- coding: utf-8 -*-
from tests.unit.twiml import TwilioTest
from twilio.twiml import TwiML


class TestAttributes(TwilioTest):
    def test_list_attribute(self):
        """a list attribute is serialized as a space-separated string"""
        t = TwiML(foo=["bar", "baz"])

        assert (
            self.strip(t)
            == '<?xml version="1.0" encoding="UTF-8"?><TwiML foo="bar baz" />'
        )

    def test_list_attribute_non_string_items(self):
        """non-string list items are converted with str()"""
        t = TwiML(foo=[1, 2, 3])

        assert (
            self.strip(t)
            == '<?xml version="1.0" encoding="UTF-8"?><TwiML foo="1 2 3" />'
        )

    def test_list_attribute_empty(self):
        """an empty list is serialized as an empty attribute"""
        t = TwiML(foo=[])

        assert self.strip(t) == '<?xml version="1.0" encoding="UTF-8"?><TwiML foo="" />'

    def test_list_attribute_escaping(self):
        """list items are still XML-escaped"""
        t = TwiML(foo=["a&b", "c<d"])

        assert (
            self.strip(t)
            == '<?xml version="1.0" encoding="UTF-8"?><TwiML foo="a&amp;b c&lt;d" />'
        )
