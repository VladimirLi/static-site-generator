import unittest

from block import BlockType, block_to_block_type


class TestBlockToBlockType(unittest.TestCase):
    def test_heading(self):
        self.assertEqual(block_to_block_type("#### TEST"), BlockType.HEADING)

    def test_code(self):
        self.assertEqual(
            block_to_block_type("""```
                                sdkfsdfkasjdf;lkdsaj
                                asdflksjdaf;lkj
                                asdflkjdsaf;lkj```
"""),
            BlockType.CODE,
        )

    def test_quote(self):
        self.assertEqual(
            block_to_block_type(""">sdfasd
>asdfdsaf
>asdfdsaf
                                """),
            BlockType.QUOTE,
        )

    def test_UL(self):
        self.assertEqual(
            block_to_block_type("""
-sdfsdaf
-sdfasdf
-fsadfsadf"""),
            BlockType.UNORDERED_LIST,
        )

    def test_OL(self):
        self.assertEqual(
            block_to_block_type("""
1. sadfsadf
3. asdfdsafsdaf
                                """),
            BlockType.ORDERED_LIST,
        )

    def test_other(self):
        self.assertEqual(
            block_to_block_type(
                "safsdfasdf,sdfsaokfjepwujasdkfj> asdfsad ```sadfsadf```"
            ),
            BlockType.PARAGRAPH,
        )
