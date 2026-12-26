"""自建图库地址规范化和令牌来源边界。"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from official_gallery import gallery_origin, normalize_gallery_base_url  # noqa: E402


class GalleryUrlSecurityTests(unittest.TestCase):
    def test_custom_root_and_v1_are_accepted(self):
        self.assertEqual(normalize_gallery_base_url('https://gallery.example', custom=True), 'https://gallery.example/v1')
        self.assertEqual(normalize_gallery_base_url('https://gallery.example/v1/', custom=True), 'https://gallery.example/v1')

    def test_custom_mode_does_not_fall_back_or_accept_official_hosts(self):
        self.assertEqual(normalize_gallery_base_url('', custom=True), '')
        self.assertEqual(normalize_gallery_base_url('https://twf.xlinxc.cn/v1', custom=True), '')
        self.assertEqual(normalize_gallery_base_url('https://gallery.example/v1/api', custom=True), '')

    def test_public_http_and_malformed_origins_are_rejected(self):
        self.assertEqual(normalize_gallery_base_url('http://gallery.example/v1', custom=True), '')
        self.assertIsNone(gallery_origin('https://gallery.example:bad/v1'))
        self.assertIsNone(gallery_origin(r'https://gallery.example\@evil.example/v1'))

    def test_origin_includes_scheme_and_effective_port(self):
        self.assertEqual(gallery_origin('https://gallery.example/v1'), ('https', 'gallery.example', 443))
        self.assertNotEqual(gallery_origin('https://gallery.example/v1'), gallery_origin('http://gallery.example/v1'))


if __name__ == '__main__':
    unittest.main()
