from pathlib import Path
import unittest
from update import render, repos

def sample(name):
    return dict(sha='a'*40,commit={'committer':{'date':'2026-12-29T23:00:00Z'}})

class Profile(unittest.TestCase):
    def test_refresh(self):
        source = Path(__file__).with_name('README.md').read_text()
        page = render(source, sample)
        self.assertEqual(page, render(page, sample))
        for repo in repos.values():
            self.assertIn(f'/{repo}/commit/{"a"*40}', page)
        self.assertEqual(page.count('2026 年 12 月 30 日更新'), 3)
        for bad in (source*2,source.replace('<!-- pet -->','')):
            with self.assertRaises(ValueError):
                render(bad, sample)
        with self.assertRaises(ValueError):
            render(source, lambda name: dict(sha='invalid'))
