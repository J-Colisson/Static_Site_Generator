import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    def test_plain(self):
        node = TextNode("test", TextType.PLAIN)
        self.assertEqual(node.text_type.value, "plain")
    def test_url(self):
        node = TextNode("This is a text node", TextType.LINK, "www.test.com")
        node2 = TextNode("This is a text node", TextType.LINK, "www.test.com")
        self.assertEqual(node, node2)
    def test_url2(self):
        node = TextNode("This is a text node", TextType.LINK, "www.test.com")
        self.assertEqual(node.url, "www.test.com")

if __name__ == "__main__":
    unittest.main()