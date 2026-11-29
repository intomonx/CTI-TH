import unittest
from report_paths import report_path_ok, draft_banner_ok, DRAFT_BANNERS


class ReportPathTests(unittest.TestCase):
    def test_valid(self):
        for p in ('reports/Example 01.md', 'drafts/reports/Example 01.md'):
            self.assertTrue(report_path_ok(p))

    def test_invalid(self):
        for p in ('Example.md', '/reports/Example.md', 'reports/../Example.md',
                  'reports//Example.md', 'reports/./Example.md', 'reports/nested/Example.md',
                  'drafts/Example.md', 'drafts/reports/index.md', 'reports/README.md',
                  'reports/Example.json', 'reports\\Example.md', None):
            self.assertFalse(report_path_ok(p), p)

    def test_banners(self):
        p = 'drafts/reports/Example.md'
        for banner in DRAFT_BANNERS:
            self.assertTrue(draft_banner_ok(p, '# Example\n\n> ' + banner))
        self.assertFalse(draft_banner_ok(p, '# Example'))
        self.assertFalse(draft_banner_ok(p, '\n'.join(['line'] * 8 + [DRAFT_BANNERS[0]])))
        self.assertTrue(draft_banner_ok('reports/Example.md', '# Example'))


if __name__ == '__main__':
    unittest.main()
