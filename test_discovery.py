from unittest import TestCase
from scripts.fetch_openai_docs import CONFIG_PATH, load_sources, parse_markdown_urls


class DiscoveryTest(TestCase):
    def test_migrated_codex_index(self):
        prefix = load_sources(CONFIG_PATH)[0].allowed_prefix
        url = 'https://learn.chatgpt.com/docs/codex-manual.md'
        text = f'[manual]({url}) [duplicate]({url}) [other](https://learn.chatgpt.com/other.md)'
        self.assertEqual(parse_markdown_urls(text, prefix), [url])
